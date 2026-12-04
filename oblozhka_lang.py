# Обложка серии на другом языке (для YouTube Studio → Языки → Thumbnail): та же картинка, что у русской, но логотип, «серия N» и вопрос на свитке — на этом языке.
# Рядом нужны afisha.py и compose.py из ветки studio, элементы — elementy.zip из релиза studio-<сборка> (+ свои вещи серии: covers/<N>/*.py).
#   python3 oblozhka_lang.py <covers/N/plan.json | covers/N/vN.py> выход.jpg "EPISODE 31" "DID THE SUN DRINK THE PUDDLE?" en [аргументы скрипта: папка_элементов выход.jpg]
#   (в плане .json поле "el" — путь к папке элементов; скрипту vN.py поправить sys.path на папку с afisha.py)
import sys, json, os, runpy
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import afisha as A
import compose as C
S = C.S
LOGO = {"hi": ("बारसिक", "बिल्ला"), "en": ("Barsik", "the Cat"), "es": ("Barsik", "el Gato"), "pt": ("Barsik", "o Gato"), "de": ("Barsik", "der Kater"),
        "fr": ("Barsik", "le Chat"), "ar": ("بارسيك", "القط"), "ja": ("バルシク", "ねこの"), "tr": ("Barsik", "Kedi"),
        "id": ("Barsik", "Kucing")}   # 04.12: индонезийский «Kucing / Barsik» — как турецкий, мелкое слово сверху


def make_logo(big, small, rtl=False, small_first=False):
    def logo(img, k=1.0):
        L = Image.new('RGBA', (680 * S, 300 * S), (0, 0, 0, 0))
        f1, f2 = C.font(64 * S), C.font(96 * S)
        rows = (((20 * S, 14 * S), big, f2), ((78 * S, 120 * S), small, f1))
        if small_first:   # японский «ねこの / バルシク»: мелкое слово сверху (как русское «Кот / Барсик»), лапка после него
            f1, f2 = C.font(60 * S), C.font(92 * S)
            rows = (((24 * S, 10 * S), small, f1), ((20 * S, 96 * S), big, f2))
        for (xy, t, f) in rows:
            ImageDraw.Draw(L).text(xy, t, font=f, fill='white', stroke_width=17 * S, stroke_fill='white')
        sh = L.split()[3].filter(ImageFilter.GaussianBlur(8 * S))
        base = Image.new('RGBA', L.size, (0, 0, 0, 0)); base.paste((60, 30, 10, 140), (6 * S, 10 * S), sh)
        L = Image.alpha_composite(base, L)
        for (xy, t, f) in rows:
            C.outlined_text(L, xy, t, f, (255, 190, 40, 255), (110, 52, 14, 255), 7 * S, shadow=False, grad=((255, 226, 92), (246, 128, 22)))
        d = ImageDraw.Draw(L)   # лапка после мелкой строки, как у «Кот»
        px, py, r = 78 * S + d.textlength(small, font=f1) + 30 * S, 150 * S, 15 * S
        if small_first:
            px, py = 24 * S + d.textlength(small, font=f1) + 34 * S, 52 * S
        if rtl:   # справа налево: слово кончается слева — лапка там же (справа она закрывала букву «ر» в «بارسيك»)
            px, py = 78 * S - 34 * S, 168 * S
        col, oc = (246, 128, 22, 255), (110, 52, 14, 255)
        for grow, fl in ((4 * S, 'white'), (0, None)):
            for (dx, dy, rr) in ((0, 14, 1.05), (-17, -6, .5), (-6, -17, .5), (8, -17, .5), (19, -6, .5)):
                cx, cy, R = px + dx * S, py + dy * S, r * rr + grow
                d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=fl or col, outline=None if fl else oc, width=0 if fl else 3 * S)
        L = L.rotate(5, resample=Image.BICUBIC, expand=True)
        L = L.resize((int(L.width * k), int(L.height * k)), Image.LANCZOS)
        img.alpha_composite(L, (int(10 * S), int(2 * S)))
    return logo


src, out, series, text = sys.argv[1:5]
lang = sys.argv[5] if len(sys.argv) > 5 else 'en'
if lang == 'hi':   # у Inter нет деванагари: FreeSans Bold (свободный шрифт GNU), буквы собирает raqm
    from PIL import ImageFont
    HI = '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'
    C.font = lambda px: ImageFont.truetype(HI, int(px), layout_engine=ImageFont.Layout.RAQM)
if lang == 'ar':   # арабский: справа налево, буквы соединяет raqm; у Inter арабских букв нет — Noto Kufi Arabic (OFL), запасные — Noto Sans Arabic, DejaVu
    import glob
    from PIL import ImageFont
    pats = os.environ.get('AR_FONT', 'NotoSansArabic-Black.ttf,NotoSansArabic-ExtraBold.ttf,NotoSansArabic-Bold.ttf,NotoKufiArabic-Bold.ttf,DejaVuSans-Bold.ttf').split(',')
    AR = [f for pat in pats for f in glob.glob('/usr/share/fonts/**/' + pat, recursive=True)][0]
    print('арабский шрифт:', AR)
    C.font = lambda px: ImageFont.truetype(AR, int(px * float(os.environ.get('AR_K', '0.9'))), layout_engine=ImageFont.Layout.RAQM)
    _place = A.place          # знак вопроса в кадре — арабский «؟» (латинского «?» в арабском шрифте нет)
    A.place = lambda cv, it, el: _place(cv, dict(it, mark='؟') if it.get('mark') == '?' else it, el)
if lang == 'ja':   # японский: у Inter нет каны и иероглифов — Noto Sans CJK Black (OFL, пакет fonts-noto-cjk-extra), в .ttc японский — номер 0
    import glob
    from PIL import ImageFont
    JA = [f for pat in ('NotoSansCJK-Black.ttc', 'NotoSansCJK-Bold.ttc', 'NotoSansCJKjp-Black.otf') for f in glob.glob('/usr/share/fonts/**/' + pat, recursive=True)][0]
    print('японский шрифт:', JA)
    C.font = lambda px: ImageFont.truetype(JA, int(px), index=0) if JA.endswith('.ttc') else ImageFont.truetype(JA, int(px))
C.logo = make_logo(*LOGO[lang], rtl=(lang == 'ar'), small_first=(lang in ('ja', 'tr', 'id')))   # «ねこの / バルシク», «Kedi / Barsik» — мелкое слово сверху
_pill, _banner = C.pill, C.banner
C.pill = lambda img, t: _pill(img, series)
K = 1.3 if lang == 'hi' else 1.0   # буквы деванагари ниже латиницы — свиток крупнее
C.banner = lambda img, lines, where, maxw=.52, base=None: _banner(img, text.split('|'), where, maxw, base and base * K)
if src.endswith('.json'):
    plan = json.load(open(src, encoding='utf-8'))
    if not os.path.isdir(plan.get('el', '.')):   # в плане путь из прошлого сеанса (/home/claude/…) — взять элементы сборки рядом
        plan['el'] = 'el'
    A.make(plan, out)
else:   # скрипт обложки серии (covers/<N>/vN.py): ему — свои аргументы
    sys.argv = [src] + sys.argv[6:]
    runpy.run_path(src, run_name='__main__')
