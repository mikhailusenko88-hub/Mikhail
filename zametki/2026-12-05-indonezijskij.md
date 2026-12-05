# Индонезийский — 10-й язык дубляжа, с 05.12.2026

**Индонезийский добавили мы (Claude) по решению Михаила, это не сбой.** Михаил: «делай индонезийский», «дорабатывай», «может, сразу на 45-ю или 46-ю ставить»; 05.12 16:55 на вопрос «делать менеджеру индонезийский к каждой новой серии?» — «Конечно, делайте и ускоряйтесь».

## Голос
Голос-основа — **grandhigh/Chatterbox-TTS-Indonesian** (Hugging Face).
- Лицензия Apache-2.0. Обучен на SuaraGabungan-ID: Espeak-ID-5K (MIT), FLEURS (Google, CC BY 4.0), ind_famal (Apache-2.0). Коммерция разрешена.
- Нужна строка указания в описании. Её сам ставит `studio_js/lang_lib.js` (TR_CFG Indonesian, поле `credit`): «Suara bahasa Indonesia: Chatterbox-TTS-Indonesian (Apache-2.0); data suara termasuk FLEURS (Google, CC BY 4.0).»
- Подключено в `dubcore.py → cbx_id()` и в `geroi.json`:
  - `src.id` — движок `cbx_id`, `plain: true` (знаки «é» снимаются);
  - попытки `alts`: 3 раза он, 4-я — запасной испанский Kokoro по нашим правилам чтения (`tl_g2p.g2p_id`);
  - `natref.id` — у всех пяти героев;
  - `takes.id` 3, `good_mos.id` 3,2 (ранний выход: разборчивый дубль с UTMOS ≥ 3,2 берётся сразу);
  - `len_k_lang.id` 1,15, `qrise.id` 3.
- Ставить ничего не надо: модель скачивается сама (chatterbox-tts уже есть в dub-parts).
- Не брать: SWARAI (права на данные спорные), facebook/mms-tts-ind, F5-TTS-INDO, Malaysian-F5-TTS (некоммерческие).

## Что уже стоит (05.12)
| Серия | Сборка | id ролика | Понято | «Это индонезийский» | Звучание |
|---|---|---|---|---|---|
| 44 | 44c (перевод 44b) | -SxEYxI4XyM | 87,9 % | 0,83 | 2,99 |
| 45 | 45 | UrV5bt9F7wI | 89,9 % | 0,87 | 3,05 |
| 46 | 46b | G7YItNr4L7M | 93,0 % | 0,90 | 2,99 |

Везде: за окно 0, сведение 0,999, −15,3 LUFS. В Studio у всех трёх — дорожка Indonesian, название, описание и обложка v6 по-индонезийски. Задания — `studio_js/jobs/id44.json`, `id45.json`, `id46.json`.

**Не повторять 44–48:** 47 (сборка 47b) и 48 (48b) по-индонезийски делает Claude 05.12 — перевод в `perevod/47b.json`, `48b.json`, озвучка запущена 05.12 вечером, дорожки, названия и обложки в Studio ставит тоже Claude.

**С 49-й индонезийский делаешь ты вместе с остальными — всего 10 языков.**

## Как делать к каждой новой серии
1. **Перевод.** В `perevod/<сборка>.json` нужны ключи `id` и `yt.id`. Образцы — `45.json`, `46b.json`.
   - Простой детский индонезийский. Имена не переводить: Barsik, Ron, Pik, Topa, Filya.
   - «é» — открытое e: bonéka, bésok, kué, téh, boléh, anéh, hébat, téko. Без знака e читается как ə. Знак нужен только запасному испанскому голосу.
   - По слогам перевод выходит примерно на 15 % длиннее русского, это допустимо (`len_k_lang.id` 1,15). Но длинную фразу лучше сократить.
   - Без реплик из одного слова и без звукоподражаний отдельной репликой. Слова, которые распознаватель путал: «Benar!» → «Betul!», «genangan» → «kolam».
   - Слова серии: ёлка — cemara, берёза — pohon birch, иней — bunga es, пар — uap, чайник — téko, снеговик — bonéka salju, санки — kereta luncur.
2. **Название и описание** — их сам приводит к виду `lang_lib.js`. Писать в `yt.id`:
   - название: «<эмодзи> <ВОПРОС?!> | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode N». Не больше 100 знаков: если не влезает, вопрос короче, как на обложке;
   - в описании — перевод сюжета и в конце «Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.».
   - Первую строку («Kartun anak bahasa Indonesia: … untuk anak 3, 4, 5 tahun. Kartun kucing lucu bahasa Indonesia!»), строку о голосе и хэштеги #kartunanak #kartunanakbahasaindonesia #kartunedukasi #kartunlucu #kartunkucing #ceritaanak #barsik добавит `trDesc`.
   - Так ищут в Индонезии: подсказки и выдача YouTube 05.12 — «kartun anak bahasa indonesia», «kartun edukasi anak 3/4/5 tahun», «kartun kucing lucu», «cerita anak».
3. **Озвучка — отдельно, долями** (Chatterbox на процессоре медленный, в `dub-request.txt` id НЕ добавлять):
   - `dubp-request.txt` «<сборка> id 8» — 8 долей. Без раннего выхода было ~2–3 ч, с ним должно быть быстрее;
   - запускать сразу после сборки, вместе с остальными языками.
4. **Планка** (`report_id.md`): понято ≥ 88 %, «вылезли за окно» пусто, «это id» ≥ 0,75.
   - По словам индонезийский всегда ниже, чем по буквам: распознаватель пишет «kaki ku» вместо «kakiku», «teka teki» вместо «teka-teki». По буквам у 44–46 было 97 %.
   - Не прошло — переписать реплики из «плохо понятых», второй проход `dubp-request.txt` «<сборка> id 8 tag=_p2», затем `dubb-request.txt` «<сборка> id <запуск1> <запуск2>».
5. **Обложка на индонезийском:**
   - логотип «Kucing / Barsik», «EPISODE N», вопрос по-индонезийски в 2 строки (`oblozhka_lang.py` умеет `id` с 05.12);
   - v6 — `V6_MW=.54 python3 oblozhka_lang.py v6.py <выход.jpg> "EPISODE N" "<строка 1>|<строка 2>" id <N> <элементы> <выход.jpg>`;
   - k30 — строка `id;EPISODE N;<ВОПРОС>|<2-я строка?!>` в `cover-request.txt`;
   - готовое класть в `dub-files/v6/<N>/cover_id.jpg` или `dub-files/<сборка>/cover_id.jpg`.
6. **Studio** — язык **Indonesian**: `mkjob.py … "en es pt hi de fr ar ja tr id"` (`id` уже есть в `mkjob.py`).
7. **Обход** — дорожка Indonesian в `AUDIO_TRACK_LANGUAGE`, страна — Indonesia. Первые цифры — с суток 05.12.

## Заодно 05.12 — названия на других языках (сверка с поиском YouTube в странах)
- Немецкий: в `lang_lib.js` теперь «**Zeichentrickfilme** für Kinder» (так в подсказках; «Zeichentrick für Kinder» в подсказках нет).
- Турецкий: в первую строку описания добавлено «çocuk çizgi filmleri».
- Новые серии получают это сами через `lang_lib.js`. Вышедшие не переделывать.
