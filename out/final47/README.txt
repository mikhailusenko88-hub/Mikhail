Ролик 47 (H83) — «What's inside?»: стеклянный подарок бьётся по нотам «We Wish You a Merry Christmas», из осколков всплывает Merry Christmas (24.12.2026)
===========================================================================================================================================
Коробка 30 шаров (снизу вверх 5, 6, 5, 6, 5 + узел из 3 золотых): красная, золотая лента крестом; бант — две золотые «капли» без физики (face=gift).
После последней ноты — золотая надпись (шрифт Lobster, OFL, с GitHub Google Fonts) с отскоком и конфетти. Фон голубой зимний со снегом.
Параметры: tools/h83_gift_params.txt. Пробы gf1 (мозаика, не читалась как подарок), gf2 (7-8-7-8, вытянутая), gfb1 (бант-капли).
Физика out/gfp3, касания ±0,5 кадра от нот. Чистовые gff01–gff34 (1–340); gff25 упала после кадра 247 — кадры 248–250 временно дорисованы
интерполяцией (out/gff25x), чистая докадровка — gff25b.
Сборка: python3 seq_orn.py raw.mp4 out/gfp3/pos.npz 1 gff01,…,gff25x,…,gff34 1 340 <касания> beats=<30 долей> mel=<30 нот> music=music_wewish.py speed=3.8 th=0.35 db=-3 hold=14 ease=fast
        python3 finish_short.py raw.mp4 gift_merry_christmas.mp4 "text=WHAT'S INSIDE?" tend=2.4 fs=78 ty=230
14,8 с, −14 LUFS. Название: What's Inside This Glass Gift? 🎁 Wait for the Last Note… #merrychristmas #shorts
