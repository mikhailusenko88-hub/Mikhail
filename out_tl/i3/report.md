# Язык id — проба i3 (сборка 44b, 16 реплик)

Понято — слова, которые распознаватель (faster-whisper large-v3-turbo, язык id) услышал как в тексте. «Это id» — его уверенность в языке без подсказки (0–1) и сколько реплик он сам назвал этим языком (и сколько — малайским). UTMOS — естественность (живой диктор ≈ 4–4,5). kontrol_edge — голос Microsoft, только мерка.

| вариант | понято, % | это id | назвал id / ms | UTMOS |
|---|---|---|---|---|
| cbx_id3 | 96.3 | 0.996 | 16 / 0 из 16 | 3.96 |
| es_ipa | 83.3 | 0.251 | 6 / 2 из 16 | 3.83 |
| kontrol_edge | 99.0 | 0.998 | 16 / 0 из 16 | 3.59 |
| cbx_id3 → герои | 87.3 | 0.887 | 14 / 2 из 16 | 2.55 |
| es_ipa → герои | 80.8 | 0.349 | 6 / 2 из 16 | 3.02 |

## Источник: cbx_id3

- 1 Топа — 100.0 % · id 0.996 (ms 0.002) · 3.86  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei, kalian dengar saljunya berderit.
- 4 Рон — 100.0 % · id 0.987 (ms 0.01) · 3.7  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek-krek, saljunya bernyanyi.
- 8 Филя — 100.0 % · id 0.997 (ms 0.001) · 4.24  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat kepingan salju. Kecil sekali. Apa dia juga berderit?
- 9 Барсик — 100.0 % · id 0.998 (ms 0.001) · 3.92  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kenapa salju berderit? Itu teka-tekinya.
- 10 Пик — 100.0 % · id 0.998 (ms 0.001) · 3.94  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita cari tahu siapa punya tebakan.
- 11 Пик — 100.0 % · id 0.997 (ms 0.001) · 3.74  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak, kenapa salju berderit?
- 12 Рон — 100.0 % · id 0.998 (ms 0.001) · 4.18  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu ada yang duduk di bawah salju dan mencicit.
- 13 Топа — 100.0 % · id 0.995 (ms 0.003) · 3.9  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: Atau kakiku yang berderit, kakiku besar.
- 14 Филя — 100.0 % · id 0.998 (ms 0.001) · 3.89  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: Atau kepingan saljunya patah, tik, lalu berderit.
- 15 Пик — 70.0 % · id 0.994 (ms 0.004) · 4.18  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: Tiga tebakan. Kita coba satu persatu. Pertama, tebakan grom.
- 16 Рон — 77.8 % · id 0.997 (ms 0.002) · 4.07  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Gali-gali, hey, siapa yang menciti di situ? Keluar.
- 18 Пик — 92.3 % · id 0.996 (ms 0.003) · 4.02  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Ron, cuma aku yang mencetit di sini dan aku tidak di bawah salju.
- 24 Рон — 100.0 % · id 0.994 (ms 0.004) · 4.23  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa-siapa, cuma salju dan salju.
- 25 Барсик — 100.0 % · id 0.998 (ms 0.001) · 3.72  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakan gagal, sekarang kaki topa.
- 26 Топа — 100.0 % · id 0.997 (ms 0.002) · 4.34  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita coba di rumah, di sana tidak ada salju.
- 28 Топа — 100.0 % · id 0.996 (ms 0.003) · 3.35  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap-tap dengar kakiku tidak berderit.

## Источник: es_ipa

- 1 Топа — 100.0 % · id 0.252 (ms 0.063) · 3.56  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei, kalian dengar Saljunya Berderit.
- 4 Рон — 75.0 % · ms 0.063 (ms 0.348) · 3.56  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek Krek Saljunya Berniani
- 8 Филя — 100.0 % · id 0.766 (ms 0.224) · 4.14  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat kepingan salju, kecil sekali, apa dia juga berderit.
- 9 Барсик — 50.0 % · sq 0.001 (ms 0.0) · 4.07  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kenapa salgju berderit i tu teka tekinja.
- 10 Пик — 57.1 % · sw 0.012 (ms 0.001) · 3.86  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita charitahu siapa punya tabakan.
- 11 Пик — 100.0 % · sq 0.266 (ms 0.013) · 3.7  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak kenapa salju berderit?
- 12 Рон — 90.0 % · sw 0.031 (ms 0.008) · 3.86  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu ada yang duduk di bawah salju dan menchichit.
- 13 Топа — 100.0 % · sq 0.016 (ms 0.005) · 3.85  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: atau kakiku yang berderit kakiku besar.
- 14 Филя — 71.4 % · ca 0.005 (ms 0.003) · 3.97  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: atau kepingan s'aljunya patah, tic lalu berderit.
- 15 Пик — 100.0 % · ms 0.074 (ms 0.924) · 4.04  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: Tiga tebakan, kita coba satu per satu. Pertama, tebakan RON.
- 16 Рон — 88.9 % · id 0.988 (ms 0.009) · 3.94  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Gali-gali, hey, siapa yang mencicit di situ, keluar.
- 18 Пик — 100.0 % · id 0.924 (ms 0.071) · 3.89  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Ron, cuma aku yang mencicit di sini dan aku tidak di bawah salju.
- 24 Рон — 100.0 % · id 0.253 (ms 0.037) · 3.82  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa-siapa, cuma salju dan salju.
- 25 Барсик — 66.7 % · id 0.357 (ms 0.215) · 3.86  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakan gagal sekarang kekitopa.
- 26 Топа — 66.7 % · en 0.011 (ms 0.001) · 3.81  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita choba di rumah di sana ti da cada salju.
- 28 Топа — 66.7 % · sq 0.001 (ms 0.0) · 3.33  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap-tap dengar kakikutidak berderit.

## Источник: kontrol_edge

- 1 Топа — 100.0 % · id 0.998 (ms 0.001) · 3.5  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei, kalian dengar? Saljunya berderit.
- 4 Рон — 100.0 % · id 0.998 (ms 0.001) · 3.12  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek-krek, saljunya bernyanyi.
- 8 Филя — 100.0 % · id 0.998 (ms 0.001) · 3.58  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat, kepingan salju. Kecil sekali. Apa dia juga berderit?
- 9 Барсик — 100.0 % · id 0.998 (ms 0.001) · 3.89  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kenapa salju berderit? Itu teka-tekinya.
- 10 Пик — 100.0 % · id 0.998 (ms 0.001) · 3.94  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita cari tahu, siapa punya tebakan?
- 11 Пик — 100.0 % · id 0.998 (ms 0.001) · 3.68  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak, kenapa salju berderit?
- 12 Рон — 100.0 % · id 0.998 (ms 0.001) · 3.75  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu ada yang duduk di bawah salju dan mencicit.
- 13 Топа — 100.0 % · id 0.998 (ms 0.001) · 3.51  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: Atau kakiku yang berderit? Kakiku besar.
- 14 Филя — 100.0 % · id 0.998 (ms 0.001) · 2.92  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: Atau kepingan saljunya patah, tik, lalu berderit.
- 15 Пик — 100.0 % · id 0.998 (ms 0.001) · 3.13  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: Tiga tebakan. Kita coba satu per satu. Pertama, tebakan Ron.
- 16 Рон — 100.0 % · id 0.997 (ms 0.001) · 3.99  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Gali, gali. Hei, siapa yang mencicit di situ? Keluar.
- 18 Пик — 100.0 % · id 0.998 (ms 0.001) · 3.44  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Ron, cuma aku yang mencicit di sini. Dan aku tidak di bawah salju.
- 24 Рон — 100.0 % · id 0.998 (ms 0.001) · 4.3  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa-siapa. Cuma salju dan salju.
- 25 Барсик — 83.3 % · id 0.998 (ms 0.001) · 3.95  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakan gagal. Sekarang, kaki topah.
- 26 Топа — 100.0 % · id 0.998 (ms 0.001) · 3.93  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita coba di rumah. Di sana tidak ada salju.
- 28 Топа — 100.0 % · id 0.998 (ms 0.001) · 2.82  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap, tap. Dengar? Kakiku tidak berderit.

## Герои: cbx_id3

- 1 Топа — 80.0 % · id 0.995 (ms 0.003) · 3.47  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei, kalian dengar sajunya berderit.
- 4 Рон — 100.0 % · ms 0.066 (ms 0.926) · 2.23  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek-krek, saljunya bernyanyi.
- 8 Филя — 88.9 % · id 0.997 (ms 0.002) · 1.84  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat kepingan salju, kecil sekali, apa dia juga berdarit?
- 9 Барсик — 66.7 % · id 0.998 (ms 0.001) · 3.7  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kenapa saja berderet? Itu teka-tekinya.
- 10 Пик — 100.0 % · id 0.996 (ms 0.002) · 2.29  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita cari tahu siapa punya tebakan.
- 11 Пик — 85.7 % · id 0.997 (ms 0.002) · 1.76  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak kenapa salju berderet?
- 12 Рон — 100.0 % · id 0.998 (ms 0.001) · 2.45  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu ada yang duduk di bawah salju dan mencicit.
- 13 Топа — 83.3 % · id 0.998 (ms 0.001) · 3.39  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: Atau kakiku yang benderet, kakiku besar.
- 14 Филя — 85.7 % · id 0.998 (ms 0.001) · 1.84  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: Atau kepingan saljunya patah, tik, lalu berderet.
- 15 Пик — 70.0 % · ms 0.216 (ms 0.779) · 2.25  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: Tiga tebakan. Kita coba satu persatu. Pertama, tebakan gerom.
- 16 Рон — 44.4 % · id 0.996 (ms 0.003) · 1.56  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Kali-kali, hey, siapa yang menciti di situ? Keluarlah.
- 18 Пик — 92.3 % · id 0.995 (ms 0.002) · 2.06  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Ron, cuma aku yang menditit di sini dan aku tidak di bawah salju.
- 24 Рон — 100.0 % · id 0.997 (ms 0.002) · 2.57  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa-siapa, cuma salju dan salju.
- 25 Барсик — 100.0 % · id 0.998 (ms 0.001) · 2.58  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakan gagal, sekarang kaki topa.
- 26 Топа — 100.0 % · id 0.992 (ms 0.007) · 4.13  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita coba di rumah, di sana tidak ada salju.
- 28 Топа — 100.0 % · id 0.953 (ms 0.043) · 2.64  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap tap dengar kakiku tidak berderit.

## Герои: es_ipa

- 1 Топа — 100.0 % · id 0.982 (ms 0.005) · 3.41  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei, kalian dengar Saljunya Berderit.
- 4 Рон — 75.0 % · sq 0.011 (ms 0.001) · 2.38  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek, krek, saljunya berniani.
- 8 Филя — 100.0 % · id 0.914 (ms 0.083) · 2.87  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat kepingan salju, kecil sekali, apa dia juga berderit.
- 9 Барсик — 16.7 % · sq 0.0 (ms 0.0) · 3.87  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kena pasal ju berderit i tukat të kinja.
- 10 Пик — 85.7 % · id 0.507 (ms 0.024) · 2.51  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita cari tahu siapa punya tobakan.
- 11 Пик — 85.7 % · id 0.915 (ms 0.053) · 2.68  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak kenapa salju berdarit?
- 12 Рон — 90.0 % · sw 0.01 (ms 0.001) · 2.81  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu ada yang duduk di bawah salju dan Menchichis.
- 13 Топа — 100.0 % · sq 0.012 (ms 0.004) · 3.8  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: atau kakiku yang berderit kakiku besar.
- 14 Филя — 71.4 % · ca 0.003 (ms 0.0) · 2.78  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: atau kepingan seljunya patah, tic lalu berderit.
- 15 Пик — 90.0 % · ms 0.047 (ms 0.951) · 2.16  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: 3 tebakan kita coba satu per satu. Pertama tebakan Ron.
- 16 Рон — 77.8 % · id 0.984 (ms 0.01) · 2.84  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Gali-gali, hey, siapa yang mencicet di situ keluar?
- 18 Пик — 100.0 % · id 0.992 (ms 0.007) · 2.47  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Ron cuma aku yang mencicit di sini dan aku tidak di bawah salju.
- 24 Рон — 100.0 % · eu 0.034 (ms 0.001) · 2.62  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa siapa, cuma salju dan salju.
- 25 Барсик — 66.7 % · ms 0.161 (ms 0.178) · 3.84  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakan gagal sekarang kekitopa.
- 26 Топа — 66.7 % · en 0.01 (ms 0.001) · 4.12  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita choba di rumah di sana tidakada salju.
- 28 Топа — 66.7 % · eu 0.009 (ms 0.001) · 3.22  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap-tap dengar kaki kutidak berderit.

Время: 30.8 мин.
