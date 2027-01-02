Ролик 83 — бездна из 80 флагов «Can you find your flag?»: петля 6,8 с (2.01.2027)
==================================================================================
Та же петля, что final74/76/78/82 (void.py: 80 мелких плиток кольцами 4 → 1 заполняют чёрную дыру, камера ныряет в оставшуюся дыру
в 9 раз), но на каждой плитке — флаг страны (pal=flags): атлас tex/flags80.png (tools/flags_atlas.py, флаги из ветки flagball).
Кольцо 1 вокруг дыры — главные страны канала: Индия (верх), Таиланд, Бразилия, Вьетнам, Индонезия (низ, ближе всех к камере), США,
Филиппины, Мексика; кольцо 2 — Япония, Корея, Великобритания, Германия, Франция, Италия, Испания, Канада, Турция, Пакистан,
Бангладеш, Малайзия, Аргентина, Колумбия, Египет, Нигерия; кольца 3–4 — ещё 56 стран. Флаг зависит только от клетки — на всех
уровнях тот же, стык бесшовный. Камера az=0 (клетки квадратами, флаги стоят прямо, верх флага — к дальнему краю). Плитки плоские
(stud=0), глянцевая эмаль: флаг по координатам самой плитки, на боках — цвет края флага.
Почему: металлические бездны — наш самый быстрый формат (чёрно-красная final78 — около 39 тыс. за 19 ч, вкладка Shorts 2.01), а у
For Some Reason Satisfying «120 Flag Puzzle Cubes Perfect Loop 🌏 Can you find your flag?» — 43 тыс. за сутки при 0,3–1,7 тыс. у их
остальных новых роликов. Вопрос «найди свой флаг» зовёт в комментарии.
Пробы: pfz1 (tilt 38, fw 2.6 — взята по кадру), pfz2 (tilt 32, fw 3.0 — мельче, но свет лучше: ev −0.5, fval 0.9), pfz3 (плитки с
четырьмя шипами — шипы ломают рисунок флагов, отказ).
Чистовые ffz01–11: void.py res=900x1600 samples=12 noise=0.05 tilt=38 fw=2.6 az=0 pal=flags stud=0 hb=0.25 gap=0.06 ev=-0.55
sky=1.0 fval=0.9 range=…
Звук: python3 void_snd.py out/ffz01/events.json a.wav  (шкатулка)
Стык: кадр 204 против кадра 1 — средняя разница 1,4 из 255 (шум).
Сборка: python3 asm_simple.py raw.mp4 a.wav ffz01,…,ffz11 nf=204; python3 finish_short.py raw.mp4 fin.mp4;
ffmpeg -i fin.mp4 -c:v copy -af atrim=0:6.8 -c:a aac -b:a 192k flags_void_loop.mp4 (звук ровно по видео), −14 LUFS.
Название: 80 Flags Fill the Void… Can You Find Your Flag? 🌏 #satisfying #shorts
Описание: 80 flag tiles from all over the world drop in ring by ring and fill the void… then we dive into the last hole and it starts
all over again. Can you find your flag? 🌏👀🔁 #satisfying #oddlysatisfying #flags #countries #asmr #infiniteloop #3danimation #loop #shorts
Закреп: Found your flag? 🌏 Tell me where you're watching from! 👇
