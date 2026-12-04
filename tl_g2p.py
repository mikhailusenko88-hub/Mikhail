# Тагальский (филиппинский) текст → звуки (МФА) для Kokoro (04.12.2026, проба «Барсик по-филиппински»).
# Свободного тагальского голоса нет (Meta MMS — CC BY-NC), поэтому тагальский читает чужой свободный голос Kokoro
# (испанский/итальянский, Apache-2.0) по нашим правилам: тагальское письмо почти фонетическое.
#   «ng» → ŋ, отдельное слово «ng» → naŋ, «mga» → maŋa, r → ɾ, y → j, гласные a e i o u.
#   Ударение: где стоит знак (á é í ó ú — ударный слог; â ê î ô û — ударный + гортанная смычка в конце; à è ì ò ù —
#   смычка в конце без ударения на нём), иначе на предпоследний слог. Служебные слова — без ударения.
import re
import unicodedata

UNSTRESSED = {"ang", "ng", "sa", "si", "ni", "na", "ay", "at", "ka", "ko", "mo", "ba", "pa", "din", "rin", "lang",
              "po", "kay", "mga", "nang", "daw", "raw", "nga", "kung", "o", "ha"}
VOW = "aeiou"
ACUTE, CIRC, GRAVE = "́", "̂", "̀"

# буквы → звуки (длинные сочетания первыми)
MAP = [("ng", "ŋ"), ("ch", "ʧ"), ("ts", "ʧ"), ("sh", "ʃ"), ("ll", "lj"), ("ñ", "ɲ"),
       ("a", "a"), ("e", "e"), ("i", "i"), ("o", "o"), ("u", "u"),
       ("b", "b"), ("c", "k"), ("d", "d"), ("f", "f"), ("g", "ɡ"), ("h", "h"), ("j", "ʤ"), ("k", "k"), ("l", "l"),
       ("m", "m"), ("n", "n"), ("p", "p"), ("q", "k"), ("r", "ɾ"), ("s", "s"), ("t", "t"), ("v", "b"), ("w", "w"),
       ("x", "ks"), ("y", "j"), ("z", "s")]


def plain(text):
    """Текст без знаков ударения — для распознавателя и других голосов."""
    t = unicodedata.normalize("NFD", text)
    return unicodedata.normalize("NFC", "".join(c for c in t if c not in (ACUTE, CIRC, GRAVE)))


def word(w):
    """Одно слово (без знаков препинания) → строка звуков."""
    lw = w.lower()
    if lw == "ng":
        return "naŋ"
    if lw == "mga":
        return "maŋa"
    d = unicodedata.normalize("NFD", lw)
    # снять знаки, запомнить, у какой гласной какой знак
    letters, mark = [], {}
    for ch in d:
        if ch in (ACUTE, CIRC, GRAVE):
            if letters:
                mark[len(letters) - 1] = ch
            continue
        if unicodedata.combining(ch):
            continue
        letters.append(ch)
    s = "".join(letters)
    ph, kinds, src_i = [], [], []      # звук, гласная ли, номер буквы
    i = 0
    while i < len(s):
        for g, p in MAP:
            if s.startswith(g, i):
                for k, sym in enumerate(re.findall(r"[ʧʤ]|.", p)):
                    ph.append(sym)
                    kinds.append(sym in VOW)
                    src_i.append(i + min(k, len(g) - 1))
                i += len(g)
                break
        else:
            i += 1                     # неизвестный знак — пропуск
    vi = [k for k, v in enumerate(kinds) if v]
    if not vi:
        return "".join(ph)
    # гортанная смычка в конце: «batà», «walâ»
    glottal_end = any(m in (CIRC, GRAVE) for li, m in mark.items() if li >= len(s) - 1)
    stressed = None
    for li, m in mark.items():
        if m in (ACUTE, CIRC):
            cand = [k for k in vi if src_i[k] == li]
            if cand:
                stressed = cand[0]
    if stressed is None and lw not in UNSTRESSED:
        stressed = vi[-2] if len(vi) >= 2 else vi[0]
    if stressed is not None:
        # знак ударения — прямо перед ударной гласной, как у Kokoro («kˈOkəɹO», испанский espeak «tˈapa»);
        # проба t1 (знак перед согласной) — голос вставлял лишнее «е»: «Etap», «hulat», «su bukane»
        ph.insert(stressed, "ˈ")
    out = "".join(ph)
    if glottal_end and out[-1:] in VOW:
        out += "ʔ"
    return out


def g2p(text):
    """Фраза → звуки для Kokoro. Слова через пробел, знаки препинания сохраняются; дефис — граница слов."""
    out = []
    for tok in re.findall(r"[^\W\d_]+|[.,!?;:…]", unicodedata.normalize("NFC", text.replace("’", "'"))):
        if re.match(r"[.,!?;:…]", tok):
            if out:
                out[-1] += tok
            continue
        out.append(word(tok))
    return " ".join(out)


if __name__ == "__main__":
    import sys
    for t in sys.argv[1:] or ["Uy! Naririníg ba ninyó? Lumalangitngít ang niyébe!", "Ron, akó lang ang sumisiyáp dito! At walâ akó sa ilalim ng niyébe!",
                              "Ano sa tingín ninyó, mga batà? Bakít ito lumalangitngít?", "Barsik, Topa, Filya, Pik, trabaho, tingnán, palaisipan"]:
        print(t, "\n  →", g2p(t), "\n  ", plain(t))


# ---------------- Индонезийский (04.12.2026, проба «Барсик по-индонезийски») ----------------
# Свободного индонезийского голоса нет (Wikidepia/indonesian-tts — «DO NOT USE FOR COMMERCIAL PURPOSES»).
# Письмо почти фонетическое: ng → ŋ, ny → ɲ, sy → ʃ, kh → x, c → ʧ, j → ʤ, y → j, r → ɾ;
# «e» по умолчанию — краткое ə (pepet), «é» — открытое e; ai/au/oi в конце слова — дифтонги.
# Ударение — на предпоследний слог; если там ə — на последний. Служебные слова — без ударения.
ID_UNSTRESSED = {"di", "ke", "dari", "yang", "dan", "itu", "ya", "kan", "si", "sang", "pun", "lah", "kah", "per", "tak"}
ID_MAP = [("ng", "ŋ"), ("ny", "ɲ"), ("sy", "ʃ"), ("kh", "x"),
          ("a", "a"), ("é", "e"), ("è", "e"), ("e", "ə"), ("i", "i"), ("o", "o"), ("u", "u"),
          ("b", "b"), ("c", "ʧ"), ("d", "d"), ("f", "f"), ("g", "ɡ"), ("h", "h"), ("j", "ʤ"), ("k", "k"), ("l", "l"),
          ("m", "m"), ("n", "n"), ("p", "p"), ("q", "k"), ("r", "ɾ"), ("s", "s"), ("t", "t"), ("v", "f"), ("w", "w"),
          ("x", "ks"), ("y", "j"), ("z", "z")]
ID_VOW = "aeəiou"


def word_id(w):
    s = unicodedata.normalize("NFC", w.lower())
    ph = []
    i = 0
    while i < len(s):
        for g, p in ID_MAP:
            if s.startswith(g, i):
                ph += re.findall(r"[ʧʤ]|.", p)
                i += len(g)
                break
        else:
            i += 1
    # дифтонги в конце слова: «pakai», «pulau», «amboi»
    if len(ph) >= 2 and ph[-1] in ("i", "u") and ph[-2] in ("a", "o", "e"):
        ph[-1] = "j" if ph[-1] == "i" else "w"
    vi = [k for k, c in enumerate(ph) if c in ID_VOW]
    if vi and s not in ID_UNSTRESSED:
        st = vi[-2] if len(vi) >= 2 else vi[0]
        if len(vi) >= 2 and ph[st] == "ə":
            st = vi[-1]
        ph.insert(st, "ˈ")
    return "".join(ph)


def g2p_id(text):
    out = []
    for tok in re.findall(r"[^\W\d_]+|[.,!?;:…]", unicodedata.normalize("NFC", text.replace("’", "'"))):
        if re.match(r"[.,!?;:…]", tok):
            if out:
                out[-1] += tok
            continue
        out.append(word_id(tok))
    return " ".join(out)
