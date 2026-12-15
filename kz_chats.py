"""«Чат с продавцом» (с 16.12.2026; бывш. «Отбасы чаты», «Білесің бе?») — переписки; до 16.12 — на казахском (H61, 06.12.2026, Михаил: «давай, так и сделаем… может и все 3 сразу поменяем»).

На «Kim yutadi?» (теперь «Oila chati») первая узбекская переписка стала лучшим роликом канала; на казахском YouTube
коротких текстовых переписок почти нет (сканы @KZ 06.12). С 07.12 все три слота «Білесің бе?» — переписки.

Тексты — kz_chat_bank.py (в ветке) → kz_chats.json. Бот перед каждым роликом подтягивает свежий kz_chats.json из ветки
kz-bot (только данные, не код), так банк можно пополнять без команды на сервере. Ролик рисует рендер переписок
Living Lines (ветка quotes, render_fun.render_chat) — его копия лежит в папке quotes-lite (ставит deploy_kz_chat.sh).
Рендер идёт отдельным процессом, чтобы модули quotes не смешались с модулями бота.

    python3 kz_chats.py render <ключ> <out.mp4>   — собрать один ролик
    python3 kz_chats.py next                      — какой ролик следующий (по state.json)
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent
BANK = BASE / "kz_chats.json"
# 16.12.2026: канал стал «Чат с продавцом» — русские переписки покупателей (ru_shop_bank.py → kz_chats_ru.json).
# Название, подписи, описание, теги — из банка («ui», «meta»), так их можно менять без команды на сервере.
RAW = "https://raw.githubusercontent.com/mikhailusenko88-hub/Mikhail/kz-bot/kz_chats_ru.json"
QUOTES = BASE / "quotes-lite"
UI = {"mark": "ОТБАСЫ ЧАТЫ  ·  ЖАЗЫСУЛАР", "online": "желіде", "typing": "жазып жатыр…",
      "ask": "Өзіңді таныдың ба? Пікірге жаз",
      "labels": {"call": "Қабылданбаған қоңырау", "deleted": "Бұл хабарлама жойылды"}}
MUSIC = ["cozy_clarinet", "orch_lullaby", "dream_maj7"]
TAGS = "#жазысу #әзіл #отбасы #қазақша #қазақстан #казахстан #переписка #shorts"
EMO = {":smile:": "🙂", ":eyes:": "👀", ":love:": "😍", ":sweat:": "😅", ":heart:": "❤️", ":rofl:": "🤣",
       ":photo:": "📷", ":angry:": "😠", ":think:": "🤔", ":pray:": "🙏", ":cake:": "🎂", ":tree:": "🌲",
       ":money:": "💰", ":ok:": "👌", ":laugh:": "😂"}


def refresh(log=print):
    """Свежий банк из ветки (только JSON). Нет сети или ответ битый — остаётся прежний."""
    try:
        with urllib.request.urlopen(RAW, timeout=20) as r:
            data = r.read()
        b = json.loads(data.decode("utf-8"))
        assert b.get("order") and b.get("chats") and all(k in b["chats"] for k in b["order"] + b.get("order2", []))
        if not BANK.exists() or BANK.read_bytes() != data:
            BANK.write_bytes(data)
            log(f"переписки: банк обновлён из ветки — {len(b['order'])} шт.")
    except Exception as e:  # noqa: BLE001
        log(f"переписки: свежий банк не скачался ({type(e).__name__}) — беру прежний")


def load():
    return json.loads(BANK.read_text(encoding="utf-8"))


def photos_ok():
    """Рендер на сервере умеет картинки «[photo:…]» (08.12.2026): в quotes-lite есть brand/photos и новый render_fun."""
    try:
        return (QUOTES / "brand" / "photos").is_dir() and "PHOTOS" in (QUOTES / "render_fun.py").read_text("utf-8")
    except OSError:
        return False


def order_of(bank):
    """order2 — очередь с картинками (с 09.12 средний слот дня); если рендер их не умеет — прежняя order."""
    return bank.get("order2") if bank.get("order2") and photos_ok() else bank["order"]


def next_key(state, bank=None):
    bank = bank or load()
    done = set(state.get("chat_done", []))
    return next((k for k in order_of(bank) if k not in done), None)


def mix_key(state, bank=None, hour=None):
    """Смешанная переписка (казахский + русский, 13.12.2026): в слот bank["mix_hour_utc"], пока order_mix не кончится."""
    import datetime as _dt
    bank = bank or load()
    hour = _dt.datetime.now(_dt.timezone.utc).hour if hour is None else hour
    if bank.get("mix_hour_utc") is None or hour != int(bank["mix_hour_utc"]):
        return None
    done = set(state.get("chat_done", []))
    return next((k for k in bank.get("order_mix", []) if k in bank["chats"] and k not in done), None)


SPEC = re.compile(r"^\[(voice|call|deleted|sticker|photo)(?:[: ]\s*([^\]]*))?\]$")
SPEC_TXT = {"voice": "🎤 Дауыстық хабарлама {}", "call": "📞 Қабылданбаған қоңырау",
            "deleted": "🚫 Бұл хабарлама жойылды", "photo": "📷 Сурет", "sticker": "{}"}
STICK = {"laugh": "😂", "think": "🤔", "love": "😍", "cry": "😢", "angry": "😠", "ok": "👌", "heart": "❤️"}


def _plain(t):
    m = SPEC.match(t.strip())
    if m:                     # картинка, стикер, голосовое — в описании словами, не «[photo:kz_chek]»
        a = (m.group(2) or "").strip()
        return SPEC_TXT[m.group(1)].format(STICK.get(a, "😂") if m.group(1) == "sticker" else a).strip()
    for k, e in EMO.items():
        t = t.replace(k, e)
    return t


def _plain_m(t, spec):
    m = SPEC.match(t.strip())
    if m:
        a = (m.group(2) or "").strip()
        return spec.get(m.group(1), "{}").format(STICK.get(a, "😂") if m.group(1) == "sticker" else a).strip()
    for k, e in EMO.items():
        t = t.replace(k, e)
    return t


def meta(key, bank=None):
    bank = bank or load()
    c = bank["chats"][key]
    M = bank.get("meta")
    if M:                     # 16.12.2026: описание и теги — из банка (русский канал «Чат с продавцом»)
        import zlib
        h = zlib.crc32(key.encode())
        spec = {**SPEC_TXT, **M.get("spec", {})}
        if c.get("names"):
            body = "\n".join((f"{m[2]}: " if len(m) > 2 else f"{M.get('me', 'Я')}: ") + _plain_m(m[1], spec)
                             for m in c["msgs"])
            head = M.get("head_group", "{who}").format(who=c["who"])
        else:
            body = "\n".join("— " + _plain_m(m[1], spec) for m in c["msgs"])
            head = M.get("head", "{who}").format(who=c["who"])
        asks, subs = M.get("asks") or [""], M.get("subs") or [""]
        desc = (f"{head}\n\n{body}\n\n{asks[h % len(asks)]}\n{subs[(h // 7) % len(subs)]}\n\n"
                + M.get("hashtags", ""))
        return {"title": c["title"], "description": desc.strip(), "tags": list(M.get("tags", []))}
    if c.get("names"):
        kk = "\n".join((f"{m[2]}: " if len(m) > 2 else "Мен: ") + _plain(m[1]) for m in c["msgs"])
        head = f"{c['who']} 🙂"
    else:
        kk = "\n".join("— " + _plain(m[1]) for m in c["msgs"])
        head = f"{c['who']} — жазысу 🙂"
    desc = (f"{head}\n\n{kk}\n\nПереписка (перевод):\n" + "\n".join(c["ru"]) + "\n\n"
            "Өзіңді таныдың ба? Пікірге жаз 👇 · Узнал себя? Пиши в комментариях 👇\n"
            "Жазыл — күн сайын жаңа жазысу · Подпишись — новые переписки каждый день\n\n" + TAGS)
    tags = ["жазысу", "қазақша әзіл", "әзіл", "отбасы", "қазақша", "переписка", "смешная переписка",
            "казахстан", "қазақстан"]
    return {"title": c["title"], "description": desc, "tags": tags}


def render(key, out, log=print):
    bank = load()
    c = bank["chats"][key]
    o = order_of(bank) + bank.get("order_mix", [])
    k = o.index(key) if key in o else 0
    q = QUOTES.resolve()
    out = Path(out).resolve()
    sys.path.insert(0, str(q))
    os.chdir(q)
    import render_fun
    c = dict(c)
    c["msgs"] = [tuple(m) for m in c["msgs"]]
    ui = {**UI, **bank.get("ui", {}), **c.pop("ui", {})}     # 13.12: название и подписи — из банка, без команды на сервере
    v = dict(chat=key, chat_data=c, seed=7100 + k, music=MUSIC[k % len(MUSIC)], **ui)
    return render_fun.render_chat(v, str(out), log)


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "render":
        render(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 2 and sys.argv[1] == "next":
        st = json.loads((BASE / "state.json").read_text(encoding="utf-8")) if (BASE / "state.json").exists() else {}
        b = load()
        k = next_key(st, b)
        left = len([x for x in order_of(b) if x not in set(st.get("chat_done", []))])
        print(f"следующая: {k} — {b['chats'][k]['title'] if k else 'переписки кончились'}; осталось {left}"
              f" (картинки: {'да' if photos_ok() and b.get('order2') else 'нет'})")
    else:
        print(__doc__)
