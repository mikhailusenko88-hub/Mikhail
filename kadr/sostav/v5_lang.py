# Обложка v5 на другом языке: та же картинка (v4.py), но логотип, «серия N» и вопрос на свитке — на языке. 02.12.2026
#   python3 v5_lang.py <серия> <элементы> <выход.jpg> ja "第42話" "どうして早く|暗くなるの？！"
import sys, os, runpy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'covers'))
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import compose as C
N, el, out, lang, series, text = sys.argv[1:7]
S = C.S
CFG = {'ja': dict(font=('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc', 0), small='ねこの', big='バルシク'),
       'tr': dict(font=('/usr/share/fonts/opentype/inter/Inter-Black.otf', 0), small='Kedi', big='Barsik')}   # 02.12: турецкий
cf = CFG[lang]
fp, fi = cf['font']
C.font = lambda px: ImageFont.truetype(fp, int(px), index=fi)

def logo(img, k=1.0):   # как русский «Кот / Барсик»: мелкое слово сверху, крупное — под ним, лапка после мелкого
    L = Image.new('RGBA', (680 * S, 300 * S), (0, 0, 0, 0))
    f1, f2 = C.font(60 * S), C.font(92 * S)
    rows = (((24 * S, 10 * S), cf['small'], f1), ((20 * S, 96 * S), cf['big'], f2))
    for (xy, t, f) in rows:
        ImageDraw.Draw(L).text(xy, t, font=f, fill='white', stroke_width=17 * S, stroke_fill='white')
    sh = L.split()[3].filter(ImageFilter.GaussianBlur(8 * S))
    base = Image.new('RGBA', L.size, (0, 0, 0, 0)); base.paste((60, 30, 10, 140), (6 * S, 10 * S), sh)
    L = Image.alpha_composite(base, L)
    for (xy, t, f) in rows:
        C.outlined_text(L, xy, t, f, (255, 190, 40, 255), (110, 52, 14, 255), 7 * S, shadow=False, grad=((255, 226, 92), (246, 128, 22)))
    d = ImageDraw.Draw(L)
    px, py, r = 24 * S + d.textlength(cf['small'], font=f1) + 34 * S, 52 * S, 15 * S
    col, oc = (246, 128, 22, 255), (110, 52, 14, 255)
    for grow, fl in ((4 * S, 'white'), (0, None)):
        for (dx, dy, rr) in ((0, 14, 1.05), (-17, -6, .5), (-6, -17, .5), (8, -17, .5), (19, -6, .5)):
            cx, cy, R = px + dx * S, py + dy * S, r * rr + grow
            d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=fl or col, outline=None if fl else oc, width=0 if fl else 3 * S)
    L = L.rotate(5, resample=Image.BICUBIC, expand=True)
    L = L.resize((int(L.width * k), int(L.height * k)), Image.LANCZOS)
    img.alpha_composite(L, (int(10 * S), int(2 * S)))

C.logo = logo
_pill, _banner = C.pill, C.banner
C.pill = lambda img, t: _pill(img, series)
C.banner = lambda img, lines, where, maxw=.52, base=None: _banner(img, text.split('|'), where, maxw, base)
sys.argv = ['v4.py', N, el, out]
runpy.run_path(os.path.join(HERE, 'v4.py'), run_name='__main__')
