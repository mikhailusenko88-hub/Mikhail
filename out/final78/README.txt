Ролик 78 — бездна из чёрно-красных металлических плиток 2×2: петля 6,8 с (31.12.2026)
====================================================================================
Та же петля, что final74/76/77 (void.py: 80 мелких плиток кольцами 4 → 1 заполняют чёрную дыру, камера ныряет в оставшуюся дыру в 9 раз),
плитки 2×2 с четырьмя шипами (stud=4), металлик (bmat=metal), шахматка тёмный металл (gunmetal) + малиновый — pal=gc (новая палитра,
цвета gunc=0.16,0.17,0.19 и crimc=0.55,0.015,0.035, линейные). Цвет зависит только от клетки — стык бесшовный.
Почему: золотая бездна final76 (вышла 31.12 в 19:46 МСК) — 1 154 просмотра за 1,5 ч (RSS), лучший старт канала; у соседа Loop Verse
металлические бездны — самые быстрые ролики ниши («Mini Bricks Drop Near the Void» 2,0 млн, «Metallic Silver & Gold» 602 тыс.,
«Gunmetal & Crimson Bricks Around the Void» 50,6 тыс. за 16 ч — открытые цифры RSS 31.12 18:14 UTC). Чёрный с красным — контрастнее золота.
Пробы pgc1 (gunmetal + малиновый, взята) и pgg1 (золото + gunmetal — красиво, но похоже на final76); 540×960, кадры 1, 122, 185.
Чистовые fgc01–11: void.py res=900x1600 samples=12 noise=0.05 tilt=38 fw=2.6 az=45 bmat=metal pal=gc stud=4 hb=0.3 sh=0.1
gap=0.05 ev=-0.7 sky=1.0 range=… (204 кадра, 11 частей × 20 кадров, ~22 мин на 8 машинах, без падений).
Звук: python3 void_snd.py out/fgc01/events.json a.wav glass
Сборка: python3 asm_simple.py raw.mp4 a.wav fgc01,…,fgc11 nf=204; python3 finish_short.py raw.mp4 fin.mp4;
ffmpeg -i fin.mp4 -c:v copy -af atrim=0:6.8 -c:a aac -b:a 192k black_red_metal_bricks_void_loop.mp4 (звук ровно по видео), −14 LUFS.
Стык: кадр 204 против кадра 1 — средняя разница 1,8 из 255 (шум по краям шипов).
Название: 80 Black & Red Metal Bricks Fill the Void… Can You Spot the Loop? 🖤❤️ #satisfying #shorts
