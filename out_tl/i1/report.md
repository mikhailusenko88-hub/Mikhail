# Язык id — проба i1 (сборка 44b, 16 реплик)

Понято — слова, которые распознаватель (faster-whisper large-v3-turbo, язык id) услышал как в тексте. «Это id» — его уверенность в языке без подсказки (0–1) и сколько реплик он сам назвал этим языком (и сколько — малайским). UTMOS — естественность (живой диктор ≈ 4–4,5). kontrol_edge — голос Microsoft, только мерка.

| вариант | понято, % | это id | назвал id / ms | UTMOS |
|---|---|---|---|---|
| ms_mtl3 | 84.2 | 0.335 | 4 / 11 из 16 | 3.46 |
| es_ipa | 83.3 | 0.261 | 6 / 2 из 16 | 3.82 |
| kontrol_edge | 99.0 | 0.998 | 16 / 0 из 16 | 3.58 |
| ms_mtl3 → герои | 72.7 | 0.265 | 5 / 11 из 16 | 2.64 |
| es_ipa → герои | 81.2 | 0.386 | 7 / 1 из 16 | 2.89 |

## Источник: ms_mtl3

- 1 Топа — 100.0 % · ms 0.008 (ms 0.743) · 4.02  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei, kalian dengar? Saljunya berderit.
- 4 Рон — 50.0 % · en 0.005 (ms 0.007) · 2.31  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek, krek, feldin ya berniangi.
- 8 Филя — 88.9 % · ms 0.474 (ms 0.511) · 3.43  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat, kepingan salju, kecil sekali. Apa dia juga berdiri?
- 9 Барсик — 83.3 % · id 0.885 (ms 0.067) · 3.55  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kenapa salju berderet? Itu teka-tekinya.
- 10 Пик — 100.0 % · id 0.701 (ms 0.296) · 3.83  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita cari tahu siapa punya tebakan.
- 11 Пик — 71.4 % · ms 0.26 (ms 0.683) · 3.01  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak, kenapa sahju berderik?
- 12 Рон — 100.0 % · ms 0.018 (ms 0.98) · 3.31  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu, ada yang duduk di bawah salju dan mencicit.
- 13 Топа — 83.3 % · ms 0.308 (ms 0.666) · 3.87  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: Atau kakiku yang berderek, kakiku besar.
- 14 Филя — 57.1 % · ms 0.009 (ms 0.986) · 3.48  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: Atau kepingan sawdangnya patah, pik, lalu berderet.
- 15 Пик — 80.0 % · ms 0.005 (ms 0.991) · 3.96  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: Tiga tebakan, kita coba satu persatu. Pertama tebakan Ron. Hasil tak berhendia, si cokak adalah pangtu menyihata biharu.
- 16 Рон — 66.7 % · id 0.933 (ms 0.064) · 3.51  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Gari-gari. Hey, siapa yang mencicit di situ? Keluar!
- 18 Пик — 100.0 % · ms 0.211 (ms 0.785) · 4.2  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Ron, cuma aku yang mencicit di sini dan aku tidak di bawah salju.
- 24 Рон — 100.0 % · ms 0.286 (ms 0.706) · 3.36  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa-siapa, cuma salju dan salju.
- 25 Барсик — 100.0 % · ms 0.186 (ms 0.806) · 3.5  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakan gagal. Sekarang, kaki topa.
- 26 Топа — 100.0 % · id 0.993 (ms 0.004) · 3.92  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita coba di rumah, di sana tidak ada salju.
- 28 Топа — 66.7 % · ms 0.079 (ms 0.916) · 2.11  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap-tap, dengar. Kaki ku tidak berderet.

## Источник: es_ipa

- 1 Топа — 100.0 % · id 0.301 (ms 0.081) · 3.58  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei, kalian dengar Saljunya Berderit.
- 4 Рон — 75.0 % · ms 0.039 (ms 0.195) · 3.55  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek-Krek Saljunya Berniani
- 8 Филя — 100.0 % · id 0.769 (ms 0.223) · 4.13  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat kepingan salju, kecil sekali, apa dia juga berderit.
- 9 Барсик — 50.0 % · sq 0.001 (ms 0.0) · 4.06  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kenapa salgju berderit i tu teka tekinja.
- 10 Пик — 57.1 % · sw 0.01 (ms 0.002) · 3.97  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita charitahu siapa punya tabakan.
- 11 Пик — 100.0 % · id 0.431 (ms 0.017) · 3.72  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak kenapa salju berderit?
- 12 Рон — 90.0 % · sw 0.028 (ms 0.007) · 3.86  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu ada yang duduk di bawah salju dan mencichit.
- 13 Топа — 100.0 % · sq 0.012 (ms 0.003) · 3.86  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: atau kakiku yang berderit kakiku besar.
- 14 Филя — 71.4 % · ca 0.005 (ms 0.002) · 3.95  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: atau kepingan s'aljunya patah, tic lalu berderit.
- 15 Пик — 100.0 % · ms 0.077 (ms 0.92) · 4.03  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: Tiga tebakan kita coba satu per satu. Pertama, tebakan RON.
- 16 Рон — 88.9 % · id 0.987 (ms 0.009) · 3.82  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Gali-gali, hey, siapa yang mencicit di situ, keluar.
- 18 Пик — 100.0 % · id 0.935 (ms 0.061) · 3.88  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Ron, cuma aku yang mencicit di sini dan aku tidak di bawah salju.
- 24 Рон — 100.0 % · eu 0.171 (ms 0.025) · 3.78  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa-siapa, cuma salju dan salju.
- 25 Барсик — 66.7 % · id 0.405 (ms 0.217) · 3.85  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakan gagal sekarang kekitopa.
- 26 Топа — 66.7 % · en 0.011 (ms 0.001) · 3.81  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita choba di rumah di sana ti da cada salju.
- 28 Топа — 66.7 % · sq 0.001 (ms 0.0) · 3.3  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap-tap dengar kakikutidak berderit.

## Источник: kontrol_edge

- 1 Топа — 100.0 % · id 0.998 (ms 0.001) · 3.5  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei, kalian dengar? Saljunya berderit.
- 4 Рон — 100.0 % · id 0.998 (ms 0.001) · 3.13  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek-krek, saljunya bernyanyi.
- 8 Филя — 100.0 % · id 0.998 (ms 0.001) · 3.57  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat, kepingan salju. Kecil sekali. Apa dia juga berderit?
- 9 Барсик — 100.0 % · id 0.997 (ms 0.001) · 3.83  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kenapa salju berderit? Itu teka-tekinya.
- 10 Пик — 100.0 % · id 0.998 (ms 0.001) · 3.93  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita cari tahu, siapa punya tebakan?
- 11 Пик — 100.0 % · id 0.998 (ms 0.001) · 3.67  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak, kenapa salju berderit?
- 12 Рон — 100.0 % · id 0.998 (ms 0.001) · 3.72  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu ada yang duduk di bawah salju dan mencicit.
- 13 Топа — 100.0 % · id 0.998 (ms 0.001) · 3.49  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: Atau kakiku yang berderit? Kakiku besar.
- 14 Филя — 100.0 % · id 0.998 (ms 0.001) · 2.92  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: Atau kepingan saljunya patah, tik, lalu berderit.
- 15 Пик — 100.0 % · id 0.998 (ms 0.001) · 3.09  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: Tiga tebakan. Kita coba satu per satu. Pertama, tebakan Ron.
- 16 Рон — 100.0 % · id 0.996 (ms 0.001) · 3.96  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Gali, gali. Hei, siapa yang mencicit di situ? Keluar.
- 18 Пик — 100.0 % · id 0.998 (ms 0.001) · 3.45  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Ron, cuma aku yang mencicit di sini. Dan aku tidak di bawah salju.
- 24 Рон — 100.0 % · id 0.997 (ms 0.001) · 4.32  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa-siapa. Cuma salju dan salju.
- 25 Барсик — 83.3 % · id 0.997 (ms 0.001) · 3.99  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakan gagal. Sekarang, kaki topah.
- 26 Топа — 100.0 % · id 0.998 (ms 0.001) · 3.94  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita coba di rumah. Di sana tidak ada salju.
- 28 Топа — 100.0 % · id 0.998 (ms 0.001) · 2.82  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap, tap. Dengar? Kakiku tidak berderit.

## Герои: ms_mtl3

- 1 Топа — 60.0 % · ms 0.02 (ms 0.731) · 3.92  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei, kalian benar, saljunya berdidit.
- 4 Рон — 75.0 % · ms 0.007 (ms 0.811) · 2.23  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek-krek, saljungnya bernyanyi.
- 8 Филя — 77.8 % · id 0.617 (ms 0.37) · 2.26  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat, kepingan selju, kecil sekali. Apa dia juga berderet?
- 9 Барсик — 50.0 % · id 0.846 (ms 0.056) · 3.27  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kenapa saja berderet? Itu teka-teki nga.
- 10 Пик — 100.0 % · id 0.727 (ms 0.269) · 1.95  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita cari tahu siapa punya tebakan.
- 11 Пик — 71.4 % · ms 0.07 (ms 0.926) · 1.76  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak, kenapa saja berderik?
- 12 Рон — 90.0 % · ms 0.012 (ms 0.984) · 2.23  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu, ada yang duduk di bawah salju dan mencicik.
- 13 Топа — 83.3 % · ms 0.039 (ms 0.949) · 3.9  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: Atau kakiku yang berderek, kakiku besar.
- 14 Филя — 57.1 % · ms 0.01 (ms 0.987) · 2.3  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: Atau kepingan saldanya patah? Lalu gendalik.
- 15 Пик — 40.0 % · ms 0.006 (ms 0.991) · 1.78  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: Sehingga tebakkan, kita cuba satu persatu. Pertama, tebakkan Ron. Hasil tak berhentia. Si juga adalah pangtu menyihatan biharu.
- 16 Рон — 55.6 % · ms 0.016 (ms 0.98) · 3.03  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Eh, siapa yang mencucut di situ? Keluar!
- 18 Пик — 92.3 % · ms 0.037 (ms 0.961) · 2.11  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Perun, cuma aku yang mencicit di sini dan aku tidak di bawah salju.
- 24 Рон — 100.0 % · id 0.599 (ms 0.392) · 2.06  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa-siapa. Cuma salju dan salju.
- 25 Барсик — 100.0 % · ms 0.197 (ms 0.795) · 2.95  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakan gagal, sekarang kaki topa.
- 26 Топа — 44.4 % · id 0.932 (ms 0.053) · 3.72  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita coba di rumah, disana kita harus tahu juga.
- 28 Топа — 66.7 % · ms 0.11 (ms 0.878) · 2.77  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap-tap, dengar. Kau ceku tidak berderet.

## Герои: es_ipa

- 1 Топа — 60.0 % · sq 0.001 (ms 0.0) · 3.35  
  текст: Hei! Kalian dengar? Saljunya berderit!  
  услышал: Hei kalian dengar saljunja parderit.
- 4 Рон — 75.0 % · en 0.075 (ms 0.011) · 2.24  
  текст: Krek-krek! Saljunya bernyanyi!  
  услышал: Krek Krek Saljunya Barnyani
- 8 Филя — 100.0 % · id 0.698 (ms 0.142) · 2.8  
  текст: Lihat, kepingan salju! Kecil sekali! Apa dia juga berderit?  
  услышал: Lihat kepingan salju, kecil sekali, apa dia juga berderit.
- 9 Барсик — 50.0 % · sq 0.001 (ms 0.0) · 3.83  
  текст: Kenapa salju berderit? Itu teka-tekinya!  
  услышал: Kenapa salgju berderit i tu teka tekinja.
- 10 Пик — 100.0 % · id 0.984 (ms 0.013) · 2.45  
  текст: Ayo kita cari tahu! Siapa punya tebakan?  
  услышал: Ayo kita cari tahu siapa punya tebakan.
- 11 Пик — 100.0 % · id 0.903 (ms 0.093) · 2.24  
  текст: Menurut kalian, anak-anak, kenapa salju berderit?  
  услышал: Menurut kalian, anak-anak kenapa salju berderit?
- 12 Рон — 100.0 % · id 0.457 (ms 0.022) · 2.51  
  текст: Aku tahu! Ada yang duduk di bawah salju! Dan mencicit!  
  услышал: Aku tahu ada yang duduk di bawah salju dan mencicit.
- 13 Топа — 100.0 % · sq 0.062 (ms 0.016) · 3.94  
  текст: Atau kakiku yang berderit? Kakiku besar.  
  услышал: atau kakiku yang berderit kakiku besar.
- 14 Филя — 57.1 % · sq 0.004 (ms 0.0) · 2.49  
  текст: Atau kepingan saljunya patah? Tik, lalu berderit!  
  услышал: Atau kepingan saljunya pata, tic lalu berdarit.
- 15 Пик — 80.0 % · ms 0.047 (ms 0.95) · 2.33  
  текст: Tiga tebakan! Kita coba satu per satu. Pertama, tebakan Ron!  
  услышал: Tiga tebakan, kita coba satu persatu. Pertama, tebakan Ron.
- 16 Рон — 77.8 % · id 0.975 (ms 0.02) · 1.96  
  текст: Gali, gali! Hei, siapa yang mencicit di situ? Keluar!  
  услышал: Gali-gali, hey, siapa yang mencic di situ keluar?
- 18 Пик — 100.0 % · id 0.992 (ms 0.007) · 2.55  
  текст: Ron, cuma aku yang mencicit di sini! Dan aku tidak di bawah salju!  
  услышал: Ron cuma aku yang mencicit di sini dan aku tidak di bawah salju.
- 24 Рон — 87.5 % · en 0.014 (ms 0.001) · 2.44  
  текст: Tidak ada siapa-siapa. Cuma salju dan salju.  
  услышал: Tidak ada siapa siapa, ciuma salju dan salju.
- 25 Барсик — 66.7 % · sw 0.018 (ms 0.01) · 3.83  
  текст: Satu tebakan gagal. Sekarang, kaki Topa!  
  услышал: Satu tebakang gagal sekarang keki topa.
- 26 Топа — 44.4 % · en 0.015 (ms 0.002) · 4.05  
  текст: Kita coba di rumah! Di sana tidak ada salju.  
  услышал: Kita choba di rumah disanatida cada salju.
- 28 Топа — 100.0 % · id 0.923 (ms 0.043) · 3.22  
  текст: Tap, tap! Dengar? Kakiku tidak berderit!  
  услышал: Tap-tap dengar kakiku tidak berderit.

Время: 47.6 мин.
