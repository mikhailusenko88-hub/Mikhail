# Тагальский — проба t2 (сборка 44b, 16 реплик)

Понято — слова, которые распознаватель (faster-whisper large-v3-turbo, тагальский) услышал как в тексте. «Это тагальский» — его уверенность в языке без подсказки (0–1) и сколько реплик он сам назвал тагальскими. UTMOS — естественность (живой диктор ≈ 4–4,5). kontrol_edge — голос Microsoft, только мерка.

| вариант | понято, % | это тагальский | назвал тагальским | UTMOS |
|---|---|---|---|---|
| es_ipa | 49.2 | 0.03 | 0 из 16 | 3.56 |
| it_ipa | 41.3 | 0.068 | 1 из 16 | 4.11 |
| es_ipa → герои | 41.2 | 0.091 | 1 из 16 | 2.83 |
| it_ipa → герои | 31.4 | 0.07 | 1 из 16 | 3.16 |

## Источник: es_ipa

- 1 Топа — 14.3 % · sw 0.003 · 3.01  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Uwiz nariri negba ninyo, luma langitngi tang ni yebe.
- 4 Рон — 60.0 % · en 0.006 · 3.69  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Krik-krik kumakanta nyebe.
- 8 Филя — 66.7 % · sw 0.044 · 3.53  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tingnan ninyo isang butil nang niyebe ang liit liit luma langit nget baito.
- 9 Барсик — 0.0 % · sw 0.01 · 3.85  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Pakit luma langitngi tangniebe iyanampalaisipan.
- 10 Пик — 66.7 % · en 0.014 · 4.01  
  текст: Alamin natin! Sino ang may hula?  
  услышал: A la min natin, sino ang mai hula.
- 11 Пик — 33.3 % · sw 0.006 · 3.69  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Anosa tingin ninyo mangabata bakit itolu malangitsingit.
- 12 Рон — 60.0 % · he 0.015 · 3.83  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko maina kaupot sa ilalim na niyebe at sumisiap.
- 13 Топа — 30.0 % · ms 0.035 · 2.97  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: O bakang manga paha kong luma langit nit, malalaki sila.
- 14 Филя — 27.3 % · sw 0.008 · 3.69  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: Obakana babali za mga butil na niebe, tik atluma langit ngito.
- 15 Пик — 81.8 % · cy 0.1 · 3.77  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong hulat subukan natin isa-isa, una ang hulat ni Ron.
- 16 Рон — 55.6 % · sw 0.036 · 3.96  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Hukay hukay, hoi sino ang sumisiap diyan luma baska.
- 18 Пик — 76.9 % · sw 0.103 · 3.58  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Ron ako lang ang sumisiap dito at walat ako sa ilalim ng niebe.
- 24 Рон — 100.0 % · sk 0.023 · 3.27  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Walang tao, niyebe lang at niyebe pa.
- 25 Барсик — 40.0 % · es 0.024 · 3.48  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Isang hulat talot na ngayon ang Mangapahanitopa.
- 26 Топа — 28.6 % · sw 0.006 · 3.51  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Tsubuka natin sabahai walangni yebe doon.
- 28 Топа — 45.5 % · sw 0.048 · 3.11  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Tap, tap, naririnigba ninyo, hindi tlumalangitsingita mga pahako.

## Источник: it_ipa

- 1 Топа — 42.9 % · eu 0.001 · 3.55  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Uy naririnig baninio lumalangit ngitan niyebe.
- 4 Рон — 60.0 % · la 0.0 · 3.75  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Krik-krik kumakanta niebe!
- 8 Филя — 58.3 % · la 0.002 · 3.97  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tingnan ni nyo isang butil nang ni jebe, an liit liit, lumalang it ngit ba ito.
- 9 Барсик — 28.6 % · sw 0.003 · 4.25  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Bakit lumalangit ngitan niebe, yanan palaisipan.
- 10 Пик — 50.0 % · sw 0.008 · 4.4  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Ala min natin sino ang mai hulat.
- 11 Пик — 22.2 % · sw 0.002 · 4.32  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Anosa tingin ninyo mangabata, bakiti itolu malangitnit.
- 12 Рон — 50.0 % · eu 0.005 · 4.25  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko maina kaupot sa ilalim nangniebe at sumisiap.
- 13 Топа — 10.0 % · he 0.009 · 4.12  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: O bakang manapa akong luma langitnit malala kisila.
- 14 Филя — 45.5 % · sw 0.004 · 4.12  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: Obakana babalit ang mga butil nangniebe, tik at lumalangitnit.
- 15 Пик — 36.4 % · sw 0.002 · 4.31  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong hulat subukan natini saisa, una ang hulat niroon.
- 16 Рон — 11.1 % · sw 0.004 · 4.37  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Hukai hukai hoi sinu ansumisiap diyan luma baska.
- 18 Пик — 23.1 % · sw 0.004 · 4.16  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Ro na kolangan sumisiap dito, at walata kosa ilalim nang niebe.
- 24 Рон — 42.9 % · sw 0.003 · 4.12  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Walang tao nyebe langat nyebe pa.
- 25 Барсик — 50.0 % · sw 0.039 · 3.78  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Isang hula talot na ngayon ang Mangapaanitopa.
- 26 Топа — 57.1 % · sw 0.004 · 4.28  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Subukan natin sabaha i walang ni yebe doon.
- 28 Топа — 72.7 % · tl 0.993 · 4.07  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Tap-tap naririnig ba ninyo, hindi tlumalangit ngit ang mga paako.

## Герои: es_ipa

- 1 Топа — 0.0 % · eu 0.003 · 3.25  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Bu iznari di nekban inyo, luma langi tngi tang ni yebe.
- 4 Рон — 40.0 % · en 0.007 · 3.05  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Krik, krik, kumakantan yebe.
- 8 Филя — 50.0 % · en 0.003 · 2.03  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tingnan ninyo isang butil nang ni jebe an liit liit lumalang it's nget baito
- 9 Барсик — 14.3 % · sw 0.006 · 3.16  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Pakit lumalangit mitang niebe i yanan palaisipan.
- 10 Пик — 33.3 % · en 0.002 · 2.39  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Ala min natin sino a mai hulad.
- 11 Пик — 77.8 % · sw 0.033 · 2.37  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Ano sa tingin ninyo mga bata pakit ito lumalangit zingit.
- 12 Рон — 50.0 % · sk 0.002 · 2.56  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko may nakau pocailalim na niyebe at sumisiab.
- 13 Топа — 60.0 % · ms 0.048 · 3.3  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: O baka ang mga paha kon luma langit nit, malalaki sila.
- 14 Филя — 18.2 % · eu 0.006 · 2.05  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: O bakana babalis amangabuti lang nyebe tig at lumalangit ngit.
- 15 Пик — 63.6 % · id 0.101 · 2.13  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong hulag, subukan natin isaysa, una ang hulat ni Ron.
- 16 Рон — 11.1 % · es 0.028 · 3.13  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Hukai hukai, hoi si no asumi siyap diyan luma baska.
- 18 Пик — 69.2 % · tl 0.899 · 2.22  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Pero ako lang ang sumisiap dito at walas ako sa ilalim ng niebe.
- 24 Рон — 42.9 % · mk 0.014 · 3.19  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Wa langtaw ni yebe lang at ni yebe pa.
- 25 Барсик — 30.0 % · eu 0.026 · 3.56  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Isang hulat talot na ngayon amangapahanitopa.
- 26 Топа — 71.4 % · sw 0.202 · 3.5  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Subuka natin sa bahay walang ni yebe doon.
- 28 Топа — 27.3 % · sw 0.08 · 3.36  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Tap-tap na rinigwa ninyo, hindir rumah langit sengi tamang apahako.

## Герои: it_ipa

- 1 Топа — 42.9 % · sw 0.004 · 3.14  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Uli naririnig ba ninyo lumalangit ni tang ni yebe.
- 4 Рон — 0.0 % · la 0.001 · 3.22  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Klik-klik kuma kanta niebe!
- 8 Филя — 50.0 % · en 0.002 · 3.04  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tingnan ni nyo isang butel nang niebe an liit liit lumalang it ngit ba ito.
- 9 Барсик — 0.0 % · sw 0.002 · 3.62  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Bakitluma langitmita niebe yanampalaisipan.
- 10 Пик — 50.0 % · tl 0.989 · 2.89  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Alamin natin sinuang may hulat.
- 11 Пик — 11.1 % · sw 0.002 · 2.46  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Anausa tingini ninyo mangabata bakiti itoro malangitinit.
- 12 Рон — 60.0 % · sw 0.003 · 3.0  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko may na kaupod sa ilalim na niebe at sumisi ap.
- 13 Топа — 30.0 % · sw 0.061 · 2.98  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: O bakang manapa akon lumalangit nit malalaki sila.
- 14 Филя — 18.2 % · is 0.001 · 3.34  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: Og ba kanna ba balis ang manga bú til nang nieve, tík hat lumalangit niit.
- 15 Пик — 27.3 % · ar 0.004 · 2.23  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong hulat subukannati nisaisa, una ang hulat niron.
- 16 Рон — 33.3 % · la 0.006 · 4.24  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Hukay, hukay, hoisinon sumisiap diyan luma baska.
- 18 Пик — 23.1 % · en 0.004 · 2.25  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Rona kola mensumisi ap dito, at walata kosa ilalin ng niebe.
- 24 Рон — 42.9 % · sw 0.004 · 3.49  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Walang tao ni yebe langat ni yebe pa.
- 25 Барсик — 40.0 % · sl 0.026 · 3.65  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Isang hula talot na ngayonan manga paani topa.
- 26 Топа — 28.6 % · it 0.004 · 3.83  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Subukan natin sabaha iwalang ni Yebedon.
- 28 Топа — 45.5 % · sw 0.015 · 3.17  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Tap-tap na rinigba ninyo, hindi druma langit ngita mga paha kwa.

Время: 18.8 мин.
