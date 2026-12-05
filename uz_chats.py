"""«Kim yutadi?» — переписки на узбекском (05.12.2026, Михаил: «туда какую-нибудь переписку на узбекском добавить»).
На Living Lines переписки — лучшие ролики канала; здесь пробуем тот же вид для узбекской аудитории.
Слот 3 (20:00 Ташкента ≈ 18:00 МСК) с 05 по 10.12 вместо «1000 ta shar» с машинами (самый слабый вид канала);
кончились готовые ролики — слот снова машины (uz_run.run_chat).

Ролики собираются заранее рендером переписок Living Lines (ветка quotes, render_fun.render_chat с chat_data)
и лежат в chat/<ключ>.mp4. Сборка всех: python3 uz_chats.py <путь к ветке quotes>
"""
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
UI = {"mark": "KIM YUTADI?  ·  YOZISHMALAR", "online": "onlayn", "typing": "yozmoqda…",
      "ask": "Oʻzingni tanidingmi? Izohlarda yoz"}
TAGS = "#yozishma #ozbekiston #uzbekistan #kulgili #prikol #переписка #shorts"

CHATS = {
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
ORDER = ["uz_oyi", "uz_xotin", "uz_qaynona", "uz_dada", "uz_toy"]
MUSIC = ["cozy_clarinet", "orch_lullaby", "dream_maj7", "cozy_clarinet", "orch_lullaby"]


def _plain(t):
    for k, e in {":smile:": "🙂", ":eyes:": "👀", ":love:": "😍", ":sweat:": "😅", ":heart:": "❤️",
                 ":rofl:": "🤣", ":photo:": "📷"}.items():
        t = t.replace(k, e)
    return t


def meta(key):
    c = CHATS[key]
    uz = "\n".join(("— " if side == "them" else "— ") + _plain(t) for side, t in c["msgs"])
    desc = (f"{c['who']} bilan yozishma 🙂\n\n{uz}\n\n"
            f"Переписка (перевод):\n" + "\n".join(c["ru"]) + "\n\n"
            "Oʻzingni tanidingmi? Izohlarda yoz 👇 · Узнал себя? Пиши в комментариях 👇\n\n" + TAGS)
    tags = ["yozishma", "ozbekcha", "kulgili", "prikol", "переписка", "uzbekistan", "shorts"]
    return {"title": (c["title"] + " #shorts")[:100], "description": desc, "tags": tags}


def build(quotes_dir):
    sys.path.insert(0, str(quotes_dir))
    import os
    os.chdir(quotes_dir)
    import render_fun
    out = BASE / "chat"
    out.mkdir(exist_ok=True)
    for k, key in enumerate(ORDER):
        v = dict(chat=key, chat_data=CHATS[key], seed=9100 + k, music=MUSIC[k], **UI)
        dest = out / f"{key}.mp4"
        render_fun.render_chat(v, str(dest))
        print(key, dest.stat().st_size // 1000, "КБ")
    (BASE / "chat" / "queue.json").write_text(json.dumps([{"key": k, "file": f"chat/{k}.mp4", **meta(k)}
                                                         for k in ORDER], ensure_ascii=False, indent=1),
                                              encoding="utf-8")


if __name__ == "__main__":
    build(Path(sys.argv[1]).resolve())
