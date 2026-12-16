"""Сторож открытого репозитория: раз в час проверяет новые коммиты ВСЕХ веток теми же шаблонами, что check_private.py.
Нашёл — заводит issue: ветка, коммит, файл, строка и вид шаблона. Сам текст нигде не пишет (ни в issue, ни в лог Actions —
он тоже открытый), чтобы не разносить утечку дальше. Чинит тот чат, чей коммит (CLAUDE.md, «Каждый за собой»).
Запуск — .github/workflows/private-guard.yml; что уже проверено — в кэше Actions (.guard/).
Вручную: python3 .claude/guard.py [--hours N] [--dry]"""
import json
import os
import re
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_private as cp  # noqa: E402

STATE = ".guard"
HOURS = float(sys.argv[sys.argv.index("--hours") + 1]) if "--hours" in sys.argv else 48.0
DRY = "--dry" in sys.argv
BIN = ["mp4", "mov", "webm", "jpg", "jpeg", "png", "gif", "webp", "npz", "npy", "wav", "m4a", "mp3", "aac", "ogg", "flac", "zip",
       "gz", "tgz", "7z", "pdf", "blend", "glb", "gltf", "bin", "exr", "hdr", "ttf", "otf", "woff", "woff2", "ipa", "apk", "onnx",
       "pt", "pth", "safetensors", "b3d", "ico", "car", "xcf", "psd", "heic"]
EXCL = ["."] + [f":(exclude,icase)*.{e}" for e in BIN]


def git(*a, check=False):
    r = subprocess.run(["git", *a], capture_output=True, text=True, errors="replace")
    if check and r.returncode:
        raise RuntimeError(r.stderr[-300:])
    return r


def load(name, default):
    try:
        with open(os.path.join(STATE, name)) as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def save(name, obj):
    os.makedirs(STATE, exist_ok=True)
    with open(os.path.join(STATE, name), "w") as f:
        json.dump(obj, f)


B64 = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=_-")


def in_blob(line, a, b):
    """Совпадение внутри длинной строки base64 (звук, картинка, шрифт в js/json) — не ключ."""
    while a > 0 and line[a - 1] in B64:
        a -= 1
    while b < len(line) and line[b] in B64:
        b += 1
    return b - a > 160


def kinds_in(line):
    out = []
    for kind, p in cp.PATTERNS:
        for m in p.finditer(line):
            if kind != "секрет" and cp.ALLOW.search(line[max(0, m.start() - 25):m.end() + 2]):
                continue
            if kind == "секрет" and in_blob(line, m.start(), m.end()):
                continue
            out.append(kind)
    return out


def scan_commit(sha):
    """[(файл, строка, вид)] по добавленным строкам и сообщению коммита."""
    hits = [("сообщение коммита", 0, k) for k in kinds_in(git("show", "-s", "--format=%B", sha).stdout)]
    diff = git("show", "--format=", "-U0", "--no-renames", sha, "--", *EXCL).stdout
    path, skip, ln = None, False, 0
    for l in diff.splitlines():
        if l.startswith("+++ "):
            path = l[6:] if l.startswith("+++ b/") else l[4:]
            skip = path == "/dev/null" or bool(cp.SKIP.search(path))
        elif l.startswith("@@"):
            m = re.search(r"\+(\d+)", l)
            ln = int(m.group(1)) if m else 0
        elif l.startswith("+") and not skip:
            for k in kinds_in(l[1:]):
                hits.append((path, ln, k))
            ln += 1
    return hits


def main():
    seen = set(load("seen.json", []))
    tips = load("tips.json", {})
    heads = {}
    for l in git("ls-remote", "--heads", "origin", check=True).stdout.splitlines():
        sha, ref = l.split("\t")
        heads[ref[len("refs/heads/"):]] = sha
    since = int(time.time() - HOURS * 3600)
    found, scanned = [], 0
    for br, tip in sorted(heads.items()):
        if tips.get(br) == tip or tip in seen:
            tips[br] = tip
            continue
        r = git("fetch", "-q", "--no-tags", f"--shallow-since={since - 86400}", "--filter=blob:limit=1m", "origin",
                f"+refs/heads/{br}:refs/guard/{br}")
        if r.returncode:                          # в окне нет коммитов — ветка давно не менялась
            tips[br] = tip
            continue
        for sha in git("rev-list", f"--since={since}", f"refs/guard/{br}").stdout.split():
            if sha in seen:
                continue
            seen.add(sha)
            scanned += 1
            for f, n, k in scan_commit(sha):
                found.append({"branch": br, "sha": sha, "file": f, "line": n, "kind": k})
        tips[br] = tip
        git("update-ref", "-d", f"refs/guard/{br}")
    print(f"веток {len(heads)}, новых коммитов проверено {scanned}, находок {len(found)}")
    if found:
        rows, done = [], set()
        for x in found:
            key = (x["branch"], x["sha"], x["file"], x["line"])
            if key in done:
                continue
            done.add(key)
            where = x["file"] if not x["line"] else f'{x["file"]}:{x["line"]}'
            rows.append(f'| `{x["branch"]}` | `{x["sha"][:7]}` | `{where}` | {x["kind"]} |')
            print(f'{x["branch"]} {x["sha"][:7]} {where} [{x["kind"]}]')
        body = ("Сторож нашёл в новых коммитах строки, похожие на закрытые данные (цифры Studio и кабинетов, ключи). "
                "Сам текст здесь не приводится, чтобы не разносить его дальше.\n\n"
                "| Ветка | Коммит | Файл:строка | Шаблон |\n|---|---|---|---|\n" + "\n".join(rows[:200]) +
                "\n\nЧто делать: тот чат, чей коммит, переписывает строку словами и чистит историю ветки — "
                "CLAUDE.md в main, раздел «Каждый за собой», п. 3. Ложное срабатывание — закрыть issue с пояснением.")
        title = f"Сторож: похоже на закрытые данные — {len(rows)} стр. в {len({x['branch'] for x in found})} ветк."
        if DRY:
            print(title)
        else:
            r = subprocess.run(["gh", "api", f"repos/{os.environ['REPO']}/issues", "-f", f"title={title}", "-f", f"body={body}",
                                "-q", ".html_url"], capture_output=True, text=True)   # REST, не GraphQL
            print(r.stdout.strip() or r.stderr.strip()[-300:])
    save("seen.json", sorted(seen)[-50000:])
    save("tips.json", tips)


if __name__ == "__main__":
    main()
