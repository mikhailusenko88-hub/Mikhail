Ролик 71 (H94) — кирпичики-сердце: 46 игрушечных кирпичиков 1×1 с шипом падают сверху, отскакивают дважды и щёлкают в дыру-сердце (29.12.2026)
=====================================================================================================================================
fit2.py mode=bricks, новый параметр shape=heart (shape=star — звезда): дыра — пиксельная картинка 9×8 вместо надписи. Радуга по рядам сверху вниз,
глянцевый пластик, бесшовный камень per=1 (кадр 241 = кадр 1). Шаг 0,125 с (46 кирпичиков успевают до переезда камеры), шаг дыр pitch=0.39
(= глубина сердца + 0.15: на переезде нет пустого камня, внизу кадра видно прошлое сердце). Повод: тренд кирпичиков «Spot the loop?» после 2027 (final70).
Пробы: php1 (dist 0.66) — взята, сердце во всю ширину; php2 (dist 0.76) — мельче.
fit2.py mode=bricks shape=heart step=0.125 pitch=0.39 per=1 bmat=plastic temit=0.3 rpow=6 res=900x1600 samples=12 noise=0.05 vt=Standard look=None
ev=-1.0 kpow=50 bpow=20 fbase=0.012,0.012,0.016 fvein=0.05,0.05,0.06 dist=0.66 ty0=-0.06; чистовые fhr01–12 (12 частей ≈ 30 мин на 8 машинах).
Звук: fit_snd.py (mode=bricks) — «ток» о дно, тихий отскок, щелчок + нота шкатулки, в конце аккорд и искорки.
Сборка: python3 fit_snd.py out/fhr01/events.json a.wav; python3 asm_simple.py raw.mp4 a.wav fhr01,…,fhr12 nf=240; python3 finish_short.py raw.mp4 perfect_fit_toy_bricks_heart.mp4
8,0 с, −14 LUFS, без надписи.
Название: 46 Rainbow Toy Bricks Click Into a Heart… Can You Spot the Loop? 💖 #satisfying #shorts
