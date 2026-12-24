Ролик 55 (H92) — marble music: 7 стеклянных шариков играют «К Элизе» (25.12.2026)
================================================================================
Чёрный стеклянный диск, 7 неоновых рукавов-спиралей. У каждого шарика свой класс высоты ноты (E, D#, B, D, C, A, G#) и свой цвет;
шарик перекатывается через клавишу ровно в момент своей ноты — клавиша вспыхивает. Раздел A дважды (70 нот), в конце шарики по очереди
падают в лунку, финальный аккорд. marble.py mel=tools/mm_elise.json, 900×1600, 12 сэмплов; чистовые mme01–33 (641 кадр).
Сборка: python3 marble_snd.py out/mme01/events.json a.wav
        python3 asm_simple.py raw.mp4 a.wav mme01,…,mme33 nf=641   (масштаб до 1080×1920)
        python3 finish_short.py raw.mp4 marble_music_fur_elise.mp4 "text=CAN YOU NAME THIS SONG?" tend=2.6 fs=62 ty=240
21,4 с, −14 LUFS. Мелодия — Л. ван Бетховен, «К Элизе» (1810), общественное достояние; звук свой.
Название: These 7 Glass Marbles Play Für Elise 🎹 Each Marble Is One Note #satisfying #shorts
