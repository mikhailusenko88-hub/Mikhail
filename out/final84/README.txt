Ролик 84 — бездна из металлических плиток 2×2 «серебро + синий»: петля 6,8 с (2.01.2027)
=======================================================================================
Та же петля, что final76/78/82 (void.py, 80 мелких плиток кольцами 4 → 1, нырок в 9 раз), плитки 2×2 с четырьмя шипами (stud=4),
металлик (bmat=metal), шахматка серебро + синий металлик (pal=sb, sbc=0.02,0.07,0.42). Цвет зависит только от клетки — стык бесшовный.
Почему: металлические бездны — наш самый быстрый формат (золотая final76 — 46 тыс., чёрно-красная final78 — около 39 тыс. за 19 ч,
вкладка Shorts 2.01); у Loop Verse «Metallic Silver & Gold Bricks Around the Void» — 751 тыс. Серебро с синим — четвёртая палитра,
первая холодная (после золота, красного и чёрного с золотом).
Проба psb1 (взята). Чистовые fsb01–11: void.py res=900x1600 samples=12 noise=0.05 tilt=38 fw=2.6 az=45 bmat=metal pal=sb stud=4
hb=0.3 sh=0.1 gap=0.05 ev=-0.7 sky=1.0 range=…
Звук: python3 void_snd.py out/fsb01/events.json a.wav glass
Стык: кадр 204 против кадра 1 — средняя разница 2,1 из 255 (шум по краям шипов). Чистовые ~40 мин на 8 машинах вместе с ffz, без падений.
Сборка: python3 asm_simple.py raw.mp4 a.wav fsb01,…,fsb11 nf=204; python3 finish_short.py raw.mp4 fin.mp4;
ffmpeg -i fin.mp4 -c:v copy -af atrim=0:6.8 -c:a aac -b:a 192k silver_blue_metal_bricks_void_loop.mp4 (звук ровно по видео), −14 LUFS.
Название: 80 Silver & Blue Metal Bricks Fill the Void… Can You Spot the Loop? 🩶💙 #satisfying #shorts
Описание: 80 tiny silver and blue metal bricks drop in ring by ring and fill the void… then we dive into the last hole and it starts all
over again. Can you spot where it loops? 👀🔁🩶💙 #satisfying #oddlysatisfying #asmr #toybricks #silver #infiniteloop #3danimation #loop #shorts
Закреп: Did you spot where it loops? 👀 Silver or blue — which brick is yours? 🩶💙👇
