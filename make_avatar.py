"""Фото канала Ghar Ki Chat (800×800, YouTube обрезает в круг): дом-пузырёк переписки на фоне баннера.
python3 make_avatar.py -> brand/avatar.png (+ brand/avatar_preview.png — как в круге, крупно и мелко)"""
from PIL import Image, ImageDraw, ImageFilter

S = 1600                       # рисуем вдвое крупнее и уменьшаем — ровные края
img = Image.new("RGB", (S, S))
px = img.load()
for y in range(S):             # тот же тёплый вечер, что на баннере: шафран → терракота
    t = y / (S - 1)
    c = tuple(int(a + (b - a) * t) for a, b in zip((255, 176, 59), (214, 92, 62)))
    for x in range(S):
        px[x, y] = c

lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(lay)
cx = S // 2
# дом-пузырёк: крыша + тело-пузырь с хвостиком
roof = [(cx, 300), (cx + 470, 690), (cx - 470, 690)]
body = (cx - 400, 640, cx + 400, 1180)
tail = [(cx - 300, 1140), (cx - 380, 1320), (cx - 140, 1170)]
chim = (cx + 210, 380, cx + 320, 560)
shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
ds = ImageDraw.Draw(shadow)
for dx, dy in ((18, 26),):
    ds.polygon([(x + dx, y + dy) for x, y in roof], fill=(120, 40, 20, 110))
    ds.rounded_rectangle(tuple(v + o for v, o in zip(body, (dx, dy, dx, dy))), 110, fill=(120, 40, 20, 110))
    ds.polygon([(x + dx, y + dy) for x, y in tail], fill=(120, 40, 20, 110))
shadow = shadow.filter(ImageFilter.GaussianBlur(22))
d.rectangle(chim, fill=(255, 255, 255, 255))
d.polygon(roof, fill=(255, 255, 255, 255))
d.rounded_rectangle(body, 110, fill=(255, 255, 255, 255))
d.polygon(tail, fill=(255, 255, 255, 255))
# крыша — цветная полоса, как черепица
d.polygon([(cx, 360), (cx + 380, 660), (cx - 380, 660)], fill=(214, 92, 62, 255))
d.polygon([(cx, 440), (cx + 280, 660), (cx - 280, 660)], fill=(255, 176, 59, 255))
# «печатает…» — три точки в пузыре: зелёная, шафран, терракота
for i, col in enumerate([(37, 164, 120), (255, 160, 40), (214, 92, 62)]):
    x = cx - 230 + i * 230
    d.ellipse((x - 85, 910 - 85, x + 85, 910 + 85), fill=col + (255,))
img = Image.alpha_composite(img.convert("RGBA"), shadow)
img = Image.alpha_composite(img, lay).convert("RGB").resize((800, 800), Image.LANCZOS)
img.save("brand/avatar.png")

# просмотр: как в круге 800 и 98 px (так его видно в ленте)
m = Image.new("L", (800, 800), 0)
ImageDraw.Draw(m).ellipse((0, 0, 799, 799), fill=255)
circ = Image.new("RGB", (800, 800), (255, 255, 255))
circ.paste(img, mask=m)
prev = Image.new("RGB", (1000, 820), (245, 245, 245))
prev.paste(circ, (10, 10))
small = circ.resize((98, 98), Image.LANCZOS)
prev.paste(small, (860, 30))
prev.paste(circ.resize((48, 48), Image.LANCZOS), (885, 160))
prev.save("brand/avatar_preview.png")
print("brand/avatar.png")
