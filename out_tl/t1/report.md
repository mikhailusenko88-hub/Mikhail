# Тагальский — проба t1 (сборка 44b, 16 реплик)

Понято — слова, которые распознаватель (faster-whisper large-v3-turbo, тагальский) услышал как в тексте. «Это тагальский» — его уверенность в языке без подсказки (0–1) и сколько реплик он сам назвал тагальскими. UTMOS — естественность (живой диктор ≈ 4–4,5). kontrol_edge — голос Microsoft, только мерка.

| вариант | понято, % | это тагальский | назвал тагальским | UTMOS |
|---|---|---|---|---|
| es_ipa | 19.3 | 0.013 | 0 из 16 | 3.32 |
| it_ipa | 24.4 | 0.003 | 0 из 16 | 4.03 |
| es_txt | 45.7 | 0.014 | 0 из 16 | 3.54 |
| ms_mtl | 47.6 | 0.317 | 5 из 16 | 3.36 |
| kontrol_edge | 80.4 | 0.997 | 16 из 16 | 3.61 |
| ms_mtl → герои | 40.4 | 0.065 | 1 из 16 | 2.49 |
| es_txt → герои | 38.8 | 0.035 | 1 из 16 | 3.17 |

## Источник: es_ipa

- 1 Топа — 14.3 % · eu 0.002 · 2.84  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Uwis naririenik ba ni nio, luma langitangitang ni iebe.
- 4 Рон — 0.0 % · ms 0.006 · 3.01  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Akrik akrik ku makanan tang ni ye beh.
- 8 Филя — 41.7 % · sw 0.02 · 3.36  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tingana ni nio iisangabutil nang niyebe ang liit liit luma langitangit ba yito.
- 9 Барсик — 0.0 % · sw 0.005 · 3.79  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Pakitluma langitengi tangniebe, iyanampala yesipan.
- 10 Пик — 0.0 % · sw 0.017 · 3.44  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Ala minenatin si ino anga mayuhulat.
- 11 Пик — 11.1 % · sw 0.019 · 3.62  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Ano satiangin niniyo mangarbata balkit iito lumalangitangit.
- 12 Рон — 20.0 % · sk 0.004 · 3.7  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alamko, majnaka upot sa jilalim nang nijebe at sumisi yap.
- 13 Топа — 0.0 % · sw 0.054 · 3.08  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: Ubarikan manga paha kwan lumalang itengit, malala kisila.
- 14 Филя — 36.4 % · sw 0.012 · 3.12  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: Obay ka nababali sa mga abutil nang niyebe, atik at lumalangitengit.
- 15 Пик — 36.4 % · eu 0.007 · 3.6  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong hulat su bukane natin yesa-yesa, una ang hulat nieron.
- 16 Рон — 0.0 % · fi 0.002 · 3.53  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Hukai, hukai, hoi sinong sumisijap dian lumal baska.
- 18 Пик — 38.5 % · sk 0.014 · 3.44  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Ron ako langan sumisi yap adito at wala tako sa yilalim nang niebe.
- 24 Рон — 57.1 % · sw 0.017 · 3.06  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Walang etaw ni yebe lang at ni yebe pa.
- 25 Барсик — 10.0 % · eu 0.014 · 3.43  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Gizang hulat etalot na ngayonang manga pahani etopa.
- 26 Топа — 42.9 % · sw 0.007 · 3.18  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Tu bukane natin sae bahay walang niye bedoon.
- 28 Топа — 0.0 % · sw 0.011 · 2.88  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Etap, etap, naririenik baninio, hinedit luma langitengi tangmanga pahako.

## Источник: it_ipa

- 1 Топа — 14.3 % · sw 0.003 · 3.58  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Uj naririenik baninio lumalangitangitang niyebe.
- 4 Рон — 40.0 % · sq 0.0 · 4.04  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: E krik e krik kuma ka natang ni jebe.
- 8 Филя — 25.0 % · eu 0.002 · 3.89  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tingana niniyo jisangabu til nang niebe, an liit liit lumalang itengit ba iito.
- 9 Барсик — 57.1 % · sw 0.002 · 4.25  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Bakit lumalangitengitang niyebe, iyan ang pala yesipan.
- 10 Пик — 16.7 % · sw 0.006 · 4.3  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Ala amini natin sinu angema yuhulat.
- 11 Пик — 11.1 % · sw 0.002 · 4.18  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Ano satiengi niniyo manga eba tath, ba kitito lumalangite ngit.
- 12 Рон — 20.0 % · he 0.005 · 4.1  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko maina kaupo tsaila limnang niye baatzumi siyap.
- 13 Топа — 20.0 % · eu 0.004 · 4.15  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: Obaikan manga paa kon luma langitinit malala haki sila.
- 14 Филя — 9.1 % · fi 0.002 · 3.91  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: Obaikana balbali sa manga ubutil nang niebe, etik at lumalang itengit.
- 15 Пик — 36.4 % · la 0.001 · 4.12  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong hulat subukane natin jisa jisa, una ang hulat nieron.
- 16 Рон — 11.1 % · fi 0.001 · 4.22  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Hukai hukai hoi sinoan sumisiap diyan lumal baska.
- 18 Пик — 38.5 % · la 0.001 · 4.01  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Eronako lang ansumisi ya pedito, at wala taiko sa ilalim nang nijebe.
- 24 Рон — 57.1 % · sw 0.004 · 3.64  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Walang etao ni yebe lang at ni yebe pa.
- 25 Барсик — 20.0 % · sw 0.004 · 4.0  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Iye sanghulat italo na ngayona mga pahani itopa.
- 26 Топа — 14.3 % · sw 0.005 · 4.15  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Subukanen atinsaibahai walang niyebedoon.
- 28 Топа — 0.0 % · eu 0.001 · 3.96  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Etap-etap naririenik baninio, hinedir lumalangitengitan manga paako.

## Источник: es_txt

- 1 Топа — 42.9 % · es 0.006 · 3.14  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Uy naririnig ba niño, lo malang hitin hitang ni jebe.
- 4 Рон — 60.0 % · es 0.005 · 3.6  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Krik-krik kuma kanta ang nijebe.
- 8 Филя — 66.7 % · es 0.005 · 3.42  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tingnan ninyo isang butilene geni jebe, ang liit liit lumalangit ngit ba ito.
- 9 Барсик — 14.3 % · sw 0.043 · 3.58  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Pakit lumalang hitang hitang ni jebe, iyanang palaisipan.
- 10 Пик — 50.0 % · sw 0.013 · 4.17  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Alamin natin sinu ang maiula.
- 11 Пик — 44.4 % · en 0.002 · 3.95  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Ano sa tinghin niño e mehe abata bakit ito lumalanghit nghit.
- 12 Рон — 30.0 % · es 0.016 · 3.7  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko maina kaupo sailali meneheni llebe at sumisi yap.
- 13 Топа — 30.0 % · en 0.018 · 3.06  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: Obaka ang emejea pa akong lumalanghitinjit malalaki sila.
- 14 Филя — 63.6 % · es 0.01 · 3.83  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: O baka nababali ang MGA Butile negeni jebe, tik at lumalan hitin hit.
- 15 Пик — 54.5 % · eu 0.047 · 3.43  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong ula subukan natin isaisa una angula ni Ron.
- 16 Рон — 55.6 % · es 0.025 · 3.49  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Ukay, ukay, oisino ang sumisiyap diyan lumabas ka.
- 18 Пик — 53.8 % · es 0.004 · 3.6  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Ron ako langan sumisiyap dito at wala ako saylali menejeni lleve.
- 24 Рон — 42.9 % · sw 0.008 · 3.52  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Walangtao nijebe lang at nijebe pa.
- 25 Барсик — 40.0 % · es 0.006 · 3.44  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Isang ula talo na e negayon ang emejea pa Anitopa.
- 26 Топа — 28.6 % · sw 0.007 · 3.28  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Tubuka natin sabahai walang nijebe thon.
- 28 Топа — 54.5 % · eu 0.008 · 3.48  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Tap, tap, naririnig ba niño, indi luma langit ngit ang MGA pako.

## Источник: ms_mtl

- 1 Топа — 28.6 % · en 0.355 · 3.48  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Ohoy, naririniba ninyo? Lumalangini ang niebe!
- 4 Рон — 20.0 % · tl 0.825 · 2.48  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Greet, greet, kumaganta ang niebe!
- 8 Филя — 41.7 % · en 0.376 · 3.23  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tinan ninyo, isang putil no niebe. Ang lili, lumalangit nige ba ito?
- 9 Барсик — 28.6 % · en 0.002 · 3.46  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Pakid lumang langit ang ni ebay, yan ang palasipan. I see a early day and jers, hambash and see in this and...
- 10 Пик — 50.0 % · fi 0.001 · 3.59  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Ola minnotin, sino ang mei hula?
- 11 Пик — 55.6 % · ms 0.004 · 3.34  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Anong sa tingin ninyo, mga patah, makik ito lumalangitnya.
- 12 Рон — 60.0 % · tl 0.972 · 2.51  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko, may nakaupo sa ilalimno ni Ibe at sumisiap!
- 13 Топа — 60.0 % · ms 0.076 · 3.44  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: O baka ang mga pako ang lumalangit nit, manalaki sila.
- 14 Филя — 45.5 % · ms 0.004 · 3.7  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: O baka nababali ama ka butilang nyebe tik at lumalangit nigi.
- 15 Пик — 100.0 % · tl 0.985 · 3.29  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong hula. Subukan natin isa-isa. Una ang hula ni Ron.
- 16 Рон — 0.0 % · ms 0.004 · 3.47  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Okay, okay. Hoi, sinuang semi siap dia. Luma pasca.
- 18 Пик — 76.9 % · tl 0.519 · 3.65  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Ron, ako lang ang sumisiap pito at wala ako sa ilalim no niyebe.
- 24 Рон — 42.9 % · en 0.001 · 3.6  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Wa lang tao. Niye be lang at niye be ba.
- 25 Барсик — 60.0 % · ms 0.033 · 3.74  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Isang hula, talo na. Ngayon, ang magapan nito pa, nito pa.
- 26 Топа — 28.6 % · ms 0.015 · 3.16  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: So bukan natin sabahay, walang ye beron.
- 28 Топа — 63.6 % · tl 0.904 · 3.57  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Tap-tap, naririnig ba ninyo? Hindi lumanangit nga ang magabako?

## Источник: kontrol_edge

- 1 Топа — 57.1 % · tl 0.997 · 2.8  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Uway, naririnig ba ninyo? Lumalangit-ngit ang nyebe.
- 4 Рон — 80.0 % · tl 0.991 · 3.51  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Krik-krik! Kumakanta ang nyebe!
- 8 Филя — 66.7 % · tl 0.998 · 3.19  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tingnan ninyo, isang butilang niebe. Ang liit-liit. Lumalangit-nit ba ito?
- 9 Барсик — 71.4 % · tl 0.998 · 3.39  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Bakit yung malangit-ngit ang nyebe? Iyan ang palaisipan.
- 10 Пик — 100.0 % · tl 0.996 · 3.66  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Alamin natin, sino ang may hula?
- 11 Пик — 88.9 % · tl 0.997 · 4.0  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitingit?
- 12 Рон — 80.0 % · tl 0.998 · 3.59  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko, may nakaupo sa ilalim ng nyebe at sumisihap.
- 13 Топа — 70.0 % · tl 0.998 · 3.84  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: O baka ang mga paako ang lumalangit-ngit? Malalaki sila.
- 14 Филя — 81.8 % · tl 0.998 · 3.62  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: O baka nababali ang mga butil ng yebe? Tik at lumalangit-ngit.
- 15 Пик — 100.0 % · tl 0.997 · 3.9  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong hula. Subukan natin isa-isa. Una ang hula ni Ron.
- 16 Рон — 88.9 % · tl 0.997 · 3.76  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Hukay, hukay. Hoy, sino ang sumisiyap dyan? Lumabas ka.
- 18 Пик — 92.3 % · tl 0.998 · 3.71  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Ron, ako lang ang sumisiyap dito. At wala ako sa ilalim ng niebe.
- 24 Рон — 71.4 % · tl 0.997 · 4.05  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Walang tao. Niebe lang at niebe pa.
- 25 Барсик — 80.0 % · tl 0.998 · 3.41  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Isang hula, talo na. Ngayon ang mga paa nito pa.
- 26 Топа — 85.7 % · tl 0.996 · 4.0  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Subukan natin sa bahay. Walang nyebe doon.
- 28 Топа — 72.7 % · tl 0.998 · 3.34  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Tap-tap, naririnig ba ninyo? Hindi lumalangit-ngit ang mga paako.

## Герои: ms_mtl

- 1 Топа — 42.9 % · ms 0.371 · 3.63  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Ohoy, naririni ba ninyo? Lumalangini ang niebe.
- 4 Рон — 20.0 % · ms 0.017 · 2.48  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Kri-kri! Ko makanta ang ni ya, babe!
- 8 Филя — 41.7 % · tl 0.391 · 1.89  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tinan ninyo, isang putil no niebe. Ang liit liit! Rumalangit ni ki boy to!
- 9 Барсик — 42.9 % · en 0.011 · 2.89  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Bakit luma langit ang nye be, yan ang palasipan. I see a early enders, hambash and see in the thin...
- 10 Пик — 50.0 % · fi 0.006 · 1.99  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Ola minnatin, sino ang mei hula.
- 11 Пик — 44.4 % · ms 0.052 · 1.43  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Ano sa tingin ninyo, nga patah. Maki kita lumayan nyeyik.
- 12 Рон — 40.0 % · sw 0.053 · 2.15  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko! May nakaw posa ilalimno niyebe! Atsume siap!
- 13 Топа — 60.0 % · ms 0.021 · 3.86  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: O baka ang moga paku ang lumalan niit ni, malalaki sila.
- 14 Филя — 18.2 % · ms 0.005 · 1.76  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: Opa ka? Napa pali amaga? Butil lang ni e, ba? Tick, at lumang langit ni, gi.
- 15 Пик — 100.0 % · ms 0.01 · 1.61  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong hula, subukan natin isa-isa, una ang hula ni Ron.
- 16 Рон — 11.1 % · ms 0.012 · 2.63  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Okay, okay. Hoi, si no ang sumi siap dia. Luma baska.
- 18 Пик — 23.1 % · ms 0.005 · 1.58  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Ron, akulang ang sumi siap ito. At walak ako so'ilalim nuni, bear.
- 24 Рон — 28.6 % · zh 0.007 · 2.81  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Walang tau niye belang at niyo de ba.
- 25 Барсик — 50.0 % · ms 0.005 · 2.48  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: Ye sang hula, talo na, na yun, ama kapan ni topa, ni topa.
- 26 Топа — 28.6 % · ms 0.039 · 2.99  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Subukan nakin sepahay. Walang yeberun.
- 28 Топа — 45.5 % · ms 0.035 · 3.72  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Tap-tap, nari rini baninyo, Hindi lumana ngit ni ang magapa ko?

## Герои: es_txt

- 1 Топа — 28.6 % · id 0.008 · 3.97  
  текст: Uy! Naririnig ba ninyo? Lumalangitngit ang niyebe!  
  услышал: Uy, nari dinik ba niño, lumala hito hitang ni jebe.
- 4 Рон — 20.0 % · es 0.004 · 2.92  
  текст: Krik-krik! Kumakanta ang niyebe!  
  услышал: Klik-klik ko ma kanta ang Ijebe.
- 8 Филя — 58.3 % · es 0.032 · 2.65  
  текст: Tingnan ninyo, isang butil ng niyebe! Ang liit-liit! Lumalangitngit ba ito?  
  услышал: Tingnan niño isang butile na geni jebe ang liit liit lumalanghitahit ba ito.
- 9 Барсик — 28.6 % · id 0.029 · 3.37  
  текст: Bakit lumalangitngit ang niyebe? Iyan ang palaisipan!  
  услышал: Pagito lumalang hitang-hitang ni jebe, iyan ang pala isipan.
- 10 Пик — 16.7 % · ro 0.004 · 2.36  
  текст: Alamin natin! Sino ang may hula?  
  услышал: Palami natin sinuang mai ula.
- 11 Пик — 77.8 % · es 0.003 · 2.39  
  текст: Ano sa tingin ninyo, mga bata? Bakit ito lumalangitngit?  
  услышал: Ano sa tingin niño, MGA bata, bakit ito luma langit ngit.
- 12 Рон — 40.0 % · eu 0.005 · 3.59  
  текст: Alam ko! May nakaupo sa ilalim ng niyebe! At sumisiyap!  
  услышал: Alam ko maina kaupo sa ilali meneheni yebe at sumisi yap.
- 13 Топа — 20.0 % · en 0.027 · 3.95  
  текст: O baka ang mga paa ko ang lumalangitngit? Malalaki sila.  
  услышал: Obaka anya meheapa kon lumalanghitehit malalaki sila.
- 14 Филя — 36.4 % · eu 0.0 · 2.24  
  текст: O baka nababali ang mga butil ng niyebe? Tik, at lumalangitngit!  
  услышал: O baka naba bali ang emizea buti lehen jeni jebe txik at lumalan hitin hit.
- 15 Пик — 45.5 % · id 0.04 · 2.05  
  текст: Tatlong hula! Subukan natin isa-isa. Una, ang hula ni Ron!  
  услышал: Tatlong wula, subukan natin isa-isa, une angula nirun.
- 16 Рон — 11.1 % · id 0.033 · 3.36  
  текст: Hukay, hukay! Hoy, sino ang sumisiyap diyan? Lumabas ka!  
  услышал: Ukai-ukai, oisi non sumisi yap diyan luma baska.
- 18 Пик — 23.1 % · es 0.005 · 2.16  
  текст: Ron, ako lang ang sumisiyap dito! At wala ako sa ilalim ng niyebe!  
  услышал: Ron akulayan sumisiyya aptito at wala akosailali menejeni yebay.
- 24 Рон — 57.1 % · zh 0.005 · 3.5  
  текст: Walang tao. Niyebe lang, at niyebe pa.  
  услышал: Walang tau ni jaybe lang at ni jaybe pa.
- 25 Барсик — 40.0 % · es 0.017 · 3.82  
  текст: Isang hula, talo na. Ngayon, ang mga paa ni Topa!  
  услышал: I sang ula talo na enigayon anya mihiapa ni topa.
- 26 Топа — 71.4 % · tl 0.333 · 4.31  
  текст: Subukan natin sa bahay! Walang niyebe doon.  
  услышал: Subukan natin sa pahay walang ni jebe doon.
- 28 Топа — 45.5 % · en 0.009 · 4.04  
  текст: Tap, tap! Naririnig ba ninyo? Hindi lumalangitngit ang mga paa ko!  
  услышал: Tap-tap na dirinig ba niño, indi luma langhit-hit ang MGA Paco.

Время: 69.8 мин.
