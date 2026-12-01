Ролик 12 (H52) — «Sapphire & Ruby Christmas Ornaments Shatter… Then Rebuild», 01.12.2026
=====================================================================================
Один крупный ёлочный шар на всю ширину кадра, с рисунком: сапфир с серебряной спиралью ↔ рубин в белый горошек.
Без шариков внутри; осколки разбрасывает короткий толчок силового поля в момент удара (burst=25).
Фон bg=bokeh — тёмный глянцевый пол, сзади размытые огоньки (объектив 85 мм, f/5.6).
Петля 11,5 с (344 кадра): A вперёд (60) → волна цвета (16) → B назад (60) → поворот B (36) → B вперёд → волна назад → A назад → поворот A.

Физика (проба pe25):
  py=ornament.py skin=sapphire:swirl,ruby:dots cols=red balls=0 nsh=80 bg=bokeh lp=0.8 rim=1.0 ev=-0.6 thr=1000 spread=4
  brest=0.5 h0=0.08 ts=0.3 seed=11 end=90 burst=25 ... frames=…   → out/pe25/pos.npz, anim.npz
Рендер (22 машины, 1080×1920, 32 сэмпла, ~80 с на кадр):
  общие: … tz=0.13 tz1=0.03 tf0=16 tf1=40 cy0=cy1=-0.84 cz0=cz1=0.24 lens=85 fstop=5.6 anim=out/pe25/anim.npz samples=32 res=1080x1920
  ha01–ha06 state=A range=1-10…51-60;  hb01–hb06 state=B (то же)
  hs01, hs02 sweep=16:60 sw0=-0.13 sw1=0.13 swr=1-8 / 9-16      (волна A → B на кадре 60; кадры jpg, без seg.mp4)
  hpa1–4, hpb1–4 state=A|B spin=36:360:1-9 … 28-36              (поворот целого шара на 360°)
Сборка:
  python3 loop_orn.py h52_sfx.mp4 out/pe25/pos.npz 60 A=ha01,…,ha06 B=hb01,…,hb06 SW=hs01,hs02 PA=hpa1,…,hpa4 PB=hpb1,…,hpb4
Музыка (вариант music): шкатулка «Jingle Bells» на каждую половину петли — первая нота в момент удара (0,40 с), «way» — когда шар собрался (4,53 с):
  python3 music_xmas.py xh.wav 5.733 4.53 0.40 → два раза подряд → mix_music.py a.wav xmas_loop.wav mix.wav 11 → enc.py → mux.
Новая пара цветов = та же физика (pe25), другой skin= в рендере (LOOKS в ornament.py), сборка той же командой.
