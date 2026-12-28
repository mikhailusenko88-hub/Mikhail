"""«Oila chati» (бывший «Kim yutadi?») — переписки на узбекском.
H58 (05.12.2026): первая переписка в слоте 3. H60 (06.12.2026, Михаил: «Oila chati», «3 переписки в день»,
«на месяц хотя бы»): канал переименован, все три слота — переписки; банк — uz_chat_bank.py (по 3 в день).

Ролики рендерятся прямо при выкладке (render_one): рендер переписок Living Lines (ветка quotes, render_fun.render_chat
с chat_data) — ветка quotes берётся частично (только .py, fonts/, brand/emoji/) в /tmp/quotes. Готовые ролики в ветке не
храним (5–8 МБ каждый). Собрать все локально: python3 uz_chats.py <путь к ветке quotes> [ключ…]
"""
import json
import re
import subprocess
import zlib
import sys
from pathlib import Path

import uz_chat_bank as bank

BASE = Path(__file__).resolve().parent
THEMES = ["paper", "night", "light", "mint", "ornament"]   # render_fun.THEMES; Михаил 08.12: «все, кроме картинок»
UI = {"labels": {"call": "Javobsiz qoʻngʻiroq", "deleted": "Bu xabar oʻchirildi"}, "mark": "OILA CHATI  ·  YOZISHMALAR", "online": "onlayn", "typing": "yozmoqda…",
      "ask": "Oʻzingizni tanidingizmi? Izohlarda yozing",
      # H67 (15.12.2026, Михаил: «для узбекского тоже быстрее первое сообщение»): первое сообщение с первого кадра,
      # без пустого чата и «yozmoqda…» в начале (render_fun, ветка quotes). Откат — убрать "fast".
      "fast": True}
TAGS = "#yozishmalar #yozishma #kulgu #hazil #oila #ozbekiston #uzbekistan #переписка #shorts"
REPO = "https://github.com/mikhailusenko88-hub/mikhail"

# 13.12.2026 (Михаил: «подготовь, чтобы потом проверку монетизации прошли»): названия, призыв в конце ролика и в описании —
# по-разному от ролика к ролику (у большинства было одно и то же), чтобы канал не выглядел сделанным по одному шаблону.
ASKS = [("Oʻzingizni tanidingizmi? Izohlarda yozing", "Узнали себя? Пишите в комментариях"),
        ("Sizda ham shunday boʻlganmi? Izohlarda yozing", "У вас тоже так было? Пишите в комментариях"),
        ("Kimni eslatdi? Izohlarda yozing", "Кого вам это напомнило? Пишите в комментариях"),
        ("Oilangizda kim shunaqa? Izohlarda yozing", "Кто у вас в семье такой? Пишите в комментариях"),
        ("Qaysi joyi koʻproq kuldirdi? Izohlarda yozing", "Какой момент рассмешил больше? Пишите в комментариях")]
SUBS = ["Obuna boʻling — har kuni yangi yozishmalar · Подпишитесь — новые переписки каждый день",
        "Har kuni yangi oilaviy yozishmalar — obuna boʻling · Каждый день новые семейные переписки — подписывайтесь"]
EMO2 = ["🤣", "😅", "😁", "🙈", "😆"]
TITLE_RX = re.compile(r"^(?P<who>[^:«»]+): «(?P<q>[^»]+)»(?P<part> \d+-qism)? (?P<emo>\S+) Yozishma · (?P<ru>.+)$")


def _h(key, salt):
    return zlib.crc32((salt + key).encode())


def ask_for(key):
    """Призыв в конце ролика и в описании: (узб., рус.); в банке можно задать свой — ask=(…, …)."""
    return tuple(CHATS[key].get("ask") or ASKS[_h(key, "ask") % len(ASKS)])


def title_for(key):
    """Название по одному из 5 видов (по ключу — у одного ролика всегда одно и то же)."""
    t = CHATS[key]["title"]
    m = TITLE_RX.match(t)
    if not m or CHATS[key].get("title_fixed"):
        return t
    who, q, part, emo, ru = m["who"], m["q"], m["part"] or "", m["emo"], m["ru"]
    e2 = EMO2[_h(key, "emo") % len(EMO2)]
    grp = "guruh" in who.lower()
    v = [f"{who}: «{q}»{part} {emo} Yozishma · {ru}",
         f"«{q}»{part} — {who} {e2} {ru}",
         f"{who}da: «{q}»{part} {e2}" if grp else f"{who} yozdi: «{q}»{part} {e2}",
         f"«{q}»{part} {e2} · {who}" if grp else f"«{q}»{part} {e2} · {who} bilan yozishma",
         f"{who}: «{q}»{part} {e2} {ru}"]
    out = v[_h(key, "title") % len(v)]
    return out if len(out) + 8 <= 100 else t


# 13.12.2026 (Михаил: старшие — бабушки, дедушки, пожилые дяди — часто пишут только кириллицей): их сообщения в ролике —
# узбекской кириллицей, остальные — латиницей. Бабушки, дедушки, дяди и тёти — всегда; родители и свекровь — в каждой
# третьей переписке (по ключу). Название и описание — латиницей (по ним ищут).
_KM = {"a": "а", "b": "б", "d": "д", "e": "е", "f": "ф", "g": "г", "h": "ҳ", "i": "и", "j": "ж", "k": "к", "l": "л",
       "m": "м", "n": "н", "o": "о", "p": "п", "q": "қ", "r": "р", "s": "с", "t": "т", "u": "у", "v": "в", "x": "х",
       "y": "й", "z": "з", "ʼ": "ъ"}
_KD = [("yoʻ", "йў"), ("oʻ", "ў"), ("gʻ", "ғ"), ("sh", "ш"), ("ch", "ч"), ("yo", "ё"), ("yu", "ю"), ("ya", "я"), ("ye", "е")]
OLD_ALWAYS = {"Buvim", "Bobom", "Amakim", "Xolam"}           # подписи в семейных группах
OLD_SOMETIMES = {"Dadam", "Oyim"}
OLD_WHO = {"buvi": "always", "bobo": "always", "oyi": "sometimes", "dada": "sometimes", "qaynona": "sometimes"}


def _kword(w):
    lw, out, i = w.lower(), [], 0
    while i < len(w):
        for a, b in _KD:
            if lw.startswith(a, i):
                ch, n = b, len(a)
                break
        else:
            c, n = lw[i], 1
            ch = "э" if c == "e" and i == 0 else _KM.get(c, w[i])
        out.append(ch[0].upper() + ch[1:] if w[i].isupper() else ch)
        i += n
    return "".join(out)


def kiril(t):
    """Узбекская латиница → кириллица; :смайлы:, [голосовые/звонки], слова с w/c/цифрами (Wi-Fi, iPhone) — как есть."""
    if t.strip().startswith("["):
        return t

    def tok(m):
        w = m.group(0)
        if re.search(r"[wW]|[cC](?![hH])|\d", w) or (len(w) > 1 and w.replace("-", "").isupper()):
            return w
        return "-".join(_kword(x) for x in w.split("-"))
    return "".join(x if re.fullmatch(r":[a-z_]+:", x) else re.sub(r"[A-Za-zʻʼ]+(?:-[A-Za-zʻʼ]+)*", tok, x)
                   for x in re.split(r"(:[a-z_]+:)", t))


def _old(rule, key, salt):
    return rule == "always" or (rule == "sometimes" and _h(key, "kir" + salt) % 3 == 0)


# 13.12.2026 (Михаил: «давай будем имена им присваивать потихоньку»): постоянные герои — одна семья. Jasur (женат на Madina,
# работает), Madina (его жена, невестка в переписках со свекровью), Sardor (младший брат Jasur, студент, не женат).
# В банке у переписки hero="jasur" и т. п.: имя — вверху ролика вместо «YOZISHMALAR» и строкой в описании.
CAST = {"jasur": ("Jasur", "Жасур"), "madina": ("Madina", "Мадина"), "sardor": ("Sardor", "Сардор")}


def mark_for(key):
    h = CHATS[key].get("hero")
    return f"OILA CHATI  ·  {CAST[h][0].upper()}" if h in CAST else UI["mark"]


SERIES_LABEL_ON = False   # 28.12.2026: надпись части в кадре выключена (см. render_one)


def series_label(key):
    """26.12.2026 (Михаил: зритель не понял 2-ю часть — «нужно в ролике обозначить часть 1, 2»): у сериала вверху
    ролика название сериала (как плейлист) и крупно номер части; у частей 2+ — что прошлые части есть на канале."""
    for i, s in enumerate(getattr(bank, "SERIES", [])):
        if key in s:
            n, k = len(s), s.index(key) + 1
            names = getattr(bank, "SERIES_NAMES", [])
            name = (names[i] if i < len(names) else "Serial").upper()
            if k == 1:
                hook = "1-qism · davomi ertaga"
            else:
                hook = f"{k}-qism" + (" (oxirgi)" if k == n else "") + \
                       (" · avvalgi qism kanalda" if k == 2 else " · avvalgi qismlar kanalda")
            return {"mark": name, "hook": hook}
    return {}


def with_kiril(key):
    """chat_data для рендера: сообщения старших — кириллицей."""
    c = CHATS[key]
    col = {v: k for k, v in bank.COL.items()}.get(tuple(c.get("color") or ()), "")
    them_old = _old(OLD_WHO.get(col), key, "who") and not c.get("names")
    msgs = []
    for m in c["msgs"]:
        lbl = m[2] if len(m) > 2 else None
        old = (_old("always" if lbl in OLD_ALWAYS else "sometimes" if lbl in OLD_SOMETIMES else None, key, lbl or "")
               if lbl else (m[0] == "them" and them_old))
        msgs.append((m[0], kiril(m[1]), *m[2:]) if old and not c.get("latin") else m)
    return {**c, "msgs": msgs}



OLD = {
    "uz_oyi": dict(
        who="Oyijon", avatar="O", color=(214, 120, 120),
        msgs=[("them", "Bolam, yaxshimisan?"), ("me", "Yaxshi, oyi. Oʻzingiz-chi?"),
              ("them", "Men ham yaxshi. Qoʻshnining oʻgʻli uylandi"), ("me", "Tabriklayman :smile:"),
              ("them", "Sen qachon?"), ("me", "Oyi, men hali 25 yoshdaman"),
              ("them", "Dadang 25 yoshida ikki farzandli edi :eyes:")],
        title="Oyijon: «Sen qachon uylanasan?» 😂 Yozishma · Переписка с мамой",
        ru=["— Сынок, как ты?", "— Хорошо, мам. А вы?", "— Тоже хорошо. Соседский сын женился", "— Поздравляю",
            "— А ты когда?", "— Мам, мне всего 25", "— Твой папа в 25 уже двоих детей имел 👀"]),
    "uz_xotin": dict(
        who="Xotinim", avatar="X", color=(196, 110, 160),
        msgs=[("them", "Uyga kelayotganda non olib kel"), ("me", "Xoʻp"),
              ("them", "Yana pomidor, kartoshka, piyoz"), ("me", "Xoʻp"),
              ("them", "Goʻsht, guruch, sabzi ham"), ("me", "Bugun osh qilamizmi? :love:"),
              ("them", "Yoʻq, mehmonlar keladi"), ("me", "Qanaqa mehmonlar?"),
              ("them", "Onam, opam va ularning bolalari :smile:"), ("me", "Unda nonni koʻproq olaman :sweat:")],
        title="Xotinim: «Non olib kel» 😂 Yozishma · Переписка с женой",
        ru=["— По дороге домой купи хлеба", "— Хорошо", "— И помидоры, картошку, лук", "— Хорошо",
            "— Мясо, рис и морковь тоже", "— Сегодня плов делаем?", "— Нет, гости придут", "— Какие гости?",
            "— Мама, сестра и их дети", "— Тогда хлеба возьму побольше 😅"]),
    "uz_qaynona": dict(
        who="Qaynonam", avatar="Q", color=(170, 110, 180),
        msgs=[("them", "Kelinjon, ertaga mehmonlar keladi"), ("me", "Xoʻp, oyijon. Necha kishi?"),
              ("them", "Ozgina, 30 kishi"), ("me", "30?! :eyes:"), ("them", "Faqat yaqinlar :heart:"),
              ("me", "Uzoqlari-chi?"), ("them", "Ular toʻyga keladi :smile:")],
        title="Qaynonam: «Ertaga ozgina mehmon» 😂 Yozishma · Переписка со свекровью",
        ru=["— Невестушка, завтра гости придут", "— Хорошо, мама. Сколько человек?", "— Немного, 30 человек",
            "— 30?!", "— Только самые близкие ❤️", "— А дальние?", "— Те придут на свадьбу 🙂"]),
    "uz_dada": dict(
        who="Dadam", avatar="D", color=(96, 140, 190),
        msgs=[("them", "Bolam, rasmni qanday yuboraman?"), ("me", "Galereyani oching, rasmni bosing"),
              ("them", "Bosdim"), ("me", "Endi «Yuborish»ni bosing"), ("them", ":photo:"), ("them", "Keldimi?"),
              ("me", "Dada, bu sizning yuzingiz-ku :rofl:"), ("them", "Kamerani qanday oʻchiraman? :sweat:")],
        title="Dadam telefonni oʻrganmoqda 😂 Yozishma · Папа и телефон",
        ru=["— Сынок, как отправить фото?", "— Откройте галерею и нажмите на фото", "— Нажал",
            "— Теперь «Отправить»", "📷", "— Дошло?", "— Пап, это же ваше лицо 😂", "— А как камеру выключить? 😅"]),
    "uz_toy": dict(
        who="Doʻstim", avatar="D", color=(110, 150, 110),
        msgs=[("them", "Shanba kuni toʻyim! Albatta kel"), ("me", "Tabriklayman! Albatta boraman"),
              ("them", "Kichkina toʻy, 800 kishi"), ("me", "800 kishi — kichkinami? :eyes:"),
              ("them", "Akamning toʻyida 1500 kishi boʻlgan :rofl:"),
              ("me", "Unda ikki kun oldin borib, joy olaman :sweat:")],
        title="«Kichkina toʻy, atigi 800 kishi» 😂 Yozishma · Переписка с другом",
        ru=["— В субботу моя свадьба! Обязательно приходи", "— Поздравляю! Конечно приду",
            "— Маленькая свадьба, 800 человек", "— 800 — это маленькая?", "— На свадьбе брата было 1500 😂",
            "— Тогда приду за два дня и займу место 😅"]),
}
CHATS = dict(OLD)
CHATS.update(bank.CHATS)
ORDER = ["uz_oyi", "uz_xotin"] + bank.ORDER          # первые две вышли 05–06.12 под «Kim yutadi?»
MUSIC = ["cozy_clarinet", "orch_lullaby", "dream_maj7"]


SPEC_TXT = {"voice": "🎤 Ovozli xabar {}", "call": "📞 Javobsiz qoʻngʻiroq", "deleted": "🚫 Bu xabar oʻchirildi",
            "photo": "📷 Rasm", "sticker": "{}"}
STICK = {"laugh": "😂", "think": "🤔", "love": "😍", "cry": "😢", "angry": "😠", "ok": "👌", "heart": "❤️"}


def _plain(t):
    m = re.match(r"^\[(voice|call|deleted|sticker|photo)(?:[: ]\s*([^\]]*))?\]$", t.strip())
    if m:                                    # 08.12: голосовое/звонок/удалённое — в описании словами, не «[voice 0:42]»
        a = (m.group(2) or "").strip()
        return SPEC_TXT[m.group(1)].format(STICK.get(a, "😂") if m.group(1) == "sticker" else a).strip()
    for k, e in {":smile:": "🙂", ":eyes:": "👀", ":love:": "😍", ":sweat:": "😅", ":heart:": "❤️",
                 ":rofl:": "🤣", ":photo:": "📷", ":angry:": "😠", ":think:": "🤔", ":pray:": "🙏",
                 ":cake:": "🎂", ":tree:": "🌲", ":money:": "💰", ":ok:": "👌", ":laugh:": "😂"}.items():
        t = t.replace(k, e)
    return t


def meta(key):
    c = CHATS[key]
    if c.get("names"):
        uz = "\n".join((f"{m[2]}: " if len(m) > 2 else "Men: ") + _plain(m[1]) for m in c["msgs"])
        head = f"{c['who']} 🙂"
    else:
        uz = "\n".join("— " + _plain(m[1]) for m in c["msgs"])
        head = f"{c['who']} bilan yozishma 🙂"
    hero = CAST.get(c.get("hero"))
    pre = (c["pre"] + "\n\n") if c.get("pre") else ""
    if hero:
        pre += f"Qahramon: {hero[0]} · Герой: {hero[1]}\n\n"
    desc = pre + (f"{head}\n\n{uz}\n\n"
            f"Переписка (перевод):\n" + "\n".join(c["ru"]) + "\n\n"
            f"{ask_for(key)[0]} 👇 · {ask_for(key)[1]} 👇\n"
            f"{SUBS[_h(key, 'sub') % len(SUBS)]}\n\n" + TAGS
            + ((" " + c["hash"]) if c.get("hash") else ""))
    tags = ["yozishmalar", "yozishma", "kulgu", "hazil", "oila", "ozbekcha", "kulgili", "prikol", "переписка",
            "uzbekistan", "shorts"] + list(c.get("tags_x", []))
    return {"title": (title_for(key) + " #shorts")[:100], "description": desc, "tags": tags}


def ensure_quotes(dest="/tmp/quotes"):
    """Ветка quotes частично: рендер переписок, шрифты, эмодзи."""
    d = Path(dest)
    if not (d / "render_fun.py").exists():
        subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", "-b", "quotes",
                        "--single-branch", REPO, str(d)], check=True)
        subprocess.run(["git", "-C", str(d), "sparse-checkout", "set", "--no-cone", "/*.py", "/fonts/",
                        "/brand/emoji/", "/brand/photos/"], check=True)
    return d


def render_one(key, dest, quotes_dir=None, log=print):
    import os
    q = Path(quotes_dir or ensure_quotes()).resolve()
    dest = Path(dest).resolve()
    dest.parent.mkdir(parents=True, exist_ok=True)
    if str(q) not in sys.path:
        sys.path.insert(0, str(q))
    cwd = os.getcwd()
    os.chdir(q)
    try:
        import render_fun
        k = ORDER.index(key) if key in ORDER else (1000 + SERIES_KEYS.index(key) if key in SERIES_KEYS else 0)
        # 08.12.2026: оформление по кругу (5 видов, подряд не повторяется), чтобы канал не выглядел шаблонным
        th = CHATS[key].get("theme") or THEMES[k % len(THEMES)]
        v = dict(chat=key, chat_data=with_kiril(key), seed=9100 + k, music=MUSIC[k % len(MUSIC)], theme=th, **{**UI, "ask": ask_for(key)[0], "mark": mark_for(key)})
        # 28.12.2026 (Михаил «делай»): надпись части вверху кадра («1-qism · davomi ertaga» и т. п.) убрана —
        # обе части «Wi-Fi» с ней YouTube почти не показывал, а обычные ролики тех же дней шли как всегда.
        # Номер части остаётся в названии, ссылка на прошлую — в описании, «Davomi ertaga» — в конце ролика.
        # Откат — вернуть строку: v.update(series_label(key))
        if SERIES_LABEL_ON:
            v.update(series_label(key))
        return render_fun.render_chat(v, str(dest), log)
    finally:
        os.chdir(cwd)


def in_window(key, d):
    """Окно дат переписки (uz_chat_bank.WIN): d — дата выхода; без окна — всегда можно."""
    w = getattr(bank, "WIN", {}).get(key)
    if not w or d is None:
        return True
    md = d.strftime("%m-%d")
    a, b = w
    return a <= md <= b if a <= b else (md >= a or md <= b)


def queue(d=None):
    """Очередь в порядке ORDER; с датой — только переписки, чьё окно (WIN) включает этот день."""
    return [{"key": k, "file": f"chat/{k}.mp4", **meta(k)} for k in ORDER if in_window(k, d)]


# 23.12.2026: сериалы (uz_chat_bank.SERIES) — только в слот uz_run.SERIES_SLOT, по части в день; в ORDER их нет.
SERIES_KEYS = list(getattr(bank, "SERIES_KEYS", []))


def series_queue():
    return [{"key": k, "file": f"chat/{k}.mp4", **meta(k)} for k in SERIES_KEYS]


if __name__ == "__main__":
    qd = Path(sys.argv[1]).resolve()
    keys = sys.argv[2:] or ORDER
    for key in keys:
        render_one(key, BASE / "chat" / f"{key}.mp4", qd)
