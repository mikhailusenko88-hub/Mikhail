Ролик 16 (H56) — «Gold & Ruby Christmas Ornaments Shatter… Then Rebuild», 04.12.2026
Повтор рецепта ролика 14 (Ruby & Emerald): светлая студия, классические рождественские цвета; меняются только цвета.
skin=gold:swirl,ruby:dots — золото с красной спиралью ↔ рубин в белый горошек.
Осколки: расчёт qe (seed=12; у пробы gr seed=15 куча разлетелась из кадра — 26 из 81 в кадре).
Рендер qa01–qa06, qb01–qb06, qs01–02, qpa1–4, qpb1–4 (qb03 падал: Segmentation fault Blender — перезапуск gh run rerun --failed).
Сборка: python3 loop_orn.py h56_sfx.mp4 out/qe/pos.npz 60 A=qa01,…,qa06 B=qb01,…,qb06 SW=qs01,qs02 PA=qpa1,…,qpa4 PB=qpb1,…,qpb4
Музыка — та же шкатулка, mix_music.py … 11.
