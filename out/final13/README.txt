Ролик 13 (H53) — «Emerald & Gold Christmas Ornaments Shatter… Then Rebuild», 01.12.2026
Тот же формат, что ролик 12 (out/final12/README.txt), отличия:
  skin=emerald:swirl,gold:dots (золото: Base 0.80/0.42/0.05, Metallic 0.7, Roughness 0.2, Coat 0.7; горошек красный)
  новый расчёт осколков: seed=12 (проба qe, out/qe/anim.npz)
  рендер ia01–ia06, ib01–ib06, is01–is02, ipa1–4, ipb1–4 (22 машины, ~40 мин)
Сборка:
  python3 loop_orn.py h53_sfx.mp4 out/qe/pos.npz 60 A=ia01,…,ia06 B=ib01,…,ib06 SW=is01,is02 PA=ipa1,…,ipa4 PB=ipb1,…,ipb4
  музыка — та же шкатулка (две половины петли), mix_music.py … 11

v2 (02.12): свет light=soft lp=0.68 — круглые мягкие софтбоксы (DISK, ×1.8), за камерой тёплая гирлянда (140 огоньков, в шаре — блёстки) и тёплый свет комнаты. Михаил: квадратные блики «кубиками» некрасивы. Рендер u* (ролик 12) и w* (ролик 13).
