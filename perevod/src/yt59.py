# Названия и описания серии 59 «Почему сосульки растут вниз?!» на 10 языках для YouTube (11.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🧊 ПОЧЕМУ СОСУЛЬКИ РАСТУТ ВНИЗ?! …» (подзаголовок русского названия в названия других языков не входит — вид как в yt54–58).
# Вид — как yt58.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 58 (tr58.py) и в начале 59 (tr59.py): Why do icicles grow down? /
#   ¿Por qué los carámbanos crecen hacia abajo? / Por que os pingentes de gelo crescem pra baixo? / बर्फ़ की डंडियाँ नीचे की ओर क्यों बढ़ती हैं? / Warum wachsen Eiszapfen nach unten? /
#   Pourquoi les glaçons poussent vers le bas ? / لماذا تنمو دلايات الجليد إلى الأسفل؟ / つららは、どうして、下に、のびるの？ / Buz sarkıtları neden aşağı uzar? / Kenapa es gantung tumbuh ke bawah?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr59.py: сосулька = icicle / carámbano / pingente de gelo / बर्फ़ की डंडी / Eiszapfen / glaçon / دلاية الجليد / つらら / buz sarkıtı / es gantung;
#   капелька = drop / gotita / gotinha / बूँद / Tropfen / goutte / قطرة / しずく / damla / tetesan; ложка = spoon / cuchara / colher / चम्मच / Löffel / cuillère / ملعقة / スプーン / kaşık / sendok;
#   морозилка = freezer / congelador / freezer / फ़्रीज़र / Gefrierfach / congélateur / الفريزر / れいとうこ / buzluk / freezer. Игра «Вниз или вверх?» — как в tr59.py.
# Безопасность — как в репликах: под крышами с сосульками не ходим; сосульки не лижем и не едим; сбивают сосульки только взрослые; по льду — маленькими шажками; опыт — с мамой или папой.
# Последний вопрос — название 60-й: Why are birds round in winter? / ¿Por qué los pajaritos son redondos en invierno? / Por que os passarinhos ficam redondos no inverno? /
#   सर्दी में चिड़ियाँ गोल क्यों होती हैं? / Warum sind Vögel im Winter rund? / Pourquoi les oiseaux sont ronds en hiver ? / لماذا تكون العصافير مستديرة في الشتاء؟ /
#   とりは、どうして、冬に、まるいの？ / Kuşlar kışın neden yuvarlak? / Kenapa burung bulat di musim dingin?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt59.py печатает обе длины; 🧊 — 1 знак по len() и 2 в UTF-16). Полный вопрос с номером влез в en, de, ar, ja, tr, id.
#   es, pt, hi, fr — полный вопрос не влезает с номером (108, 108, 111, 104 в UTF-16): по правилу навыка дубляжа «не влезает — без номера» (так же делает trTitle)
#   номер серии убран, вопрос оставлен целиком — слово «сосулька» в названии то же, что в репликах (короче было бы только «EL CARÁMBANO CRECE ABAJO», «OS PINGENTES»
#   без «DE GELO», «बर्फ़ नीचे…» без «डंडियाँ», «LE GLAÇON POUSSE» — хуже для поиска и звучит неестественно).
YT = {
 'en': {'title': "🧊 WHY DO ICICLES GROW DOWN?! | Barsik the Cat | Cartoon for Kids | Episode 59",
        'desc': ("🧊 Ron runs to Barsik — and falls right into a puddle! Splash! The snow is melting, and Filya finds an icicle that fell from the roof, pointy like a carrot. Why do icicles grow down?\n\n"
                 "Three guesses: the icicles are looking at us (Ron), something pulls them down (Topa), little drops make the icicle (Filya). "
                 "The friends hide — and the icicles don't turn: they hang just like before, nose down. "
                 "We never walk under a roof with icicles: an icicle is heavy and sharp and can fall right on your head. "
                 "Topa jumps up and falls down — every time! At home, a drop of water runs down a spoon to the very tip and hangs there like a little bead: everything falls down, heavy and light. "
                 "Pik draws a roof: in the daytime the sun melts the snow, and a drop runs to the edge of the roof; at night the frost freezes it — and the icicle gets a little longer, drop by drop, always downward. That's why its tip is thin and pointy. "
                 "In the kitchen we make a little icicle on a spoon in the freezer. Over tea with honey: riddles about the icicle and the snow. "
                 "We don't lick or eat icicles: there's dust and dirt on the roof, and icicles are very cold. In the evening the puddle has frozen and become slippery — we walk on ice with tiny steps. "
                 "Only grown-ups knock down icicles, after checking that nobody is underneath. The game “Down or up?”. "
                 "And why are birds round in winter?\n\n"
                 "A kind educational cartoon for kids about icicles, water and ice, and staying safe in winter.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #learningforkids")},
 'es': {'title': "🧊 ¿POR QUÉ LOS CARÁMBANOS CRECEN HACIA ABAJO?! | Barsik el Gato | Dibujos animados para niños",
        'desc': ("🧊 Ron corre hacia Barsik… ¡y cae en un charco! ¡Plaf! La nieve se derrite, y Filya encuentra un carámbano que cayó del techo, con punta como una zanahoria. ¿Por qué los carámbanos crecen hacia abajo?\n\n"
                 "Tres ideas: los carámbanos nos miran (Ron), algo los tira hacia abajo (Topa), las gotitas hacen el carámbano (Filya). "
                 "Los amigos se esconden, y los carámbanos no se giran: siguen colgando igual, con la nariz hacia abajo. "
                 "Nunca caminamos bajo un techo con carámbanos: el carámbano pesa, tiene punta y puede caer en la cabeza. "
                 "Topa salta hacia arriba y cae hacia abajo, ¡siempre! En casa, una gotita de agua baja por la cuchara hasta la puntita y cuelga como una perla: todo cae hacia abajo, lo pesado y lo ligero. "
                 "Pik dibuja un techo: de día, el sol derrite la nieve y la gotita corre al borde; de noche, la helada la congela, y el carámbano crece un poquito, gotita a gotita, siempre hacia abajo. Por eso su punta es fina. "
                 "En la cocina hacemos un carámbano chiquito en una cuchara, en el congelador. Con el té y la miel: adivinanzas sobre el carámbano y la nieve. "
                 "Los carámbanos no se lamen ni se comen: en el techo hay polvo y mugre, y además son muy fríos. Por la tarde, el charco se congeló y resbala: en el hielo, a pasitos. "
                 "Solo los adultos tiran los carámbanos, y primero miran que no haya nadie abajo. El juego «¿Abajo o arriba?». "
                 "¿Y por qué los pajaritos son redondos en invierno?\n\n"
                 "Dibujos animados educativos para niños sobre los carámbanos, el agua y el hielo, y cómo cuidarse en invierno.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "🧊 POR QUE OS PINGENTES DE GELO CRESCEM PRA BAIXO?! | Barsik o Gato | Desenho animado infantil",
        'desc': ("🧊 O Ron corre até o Barsik — e cai numa poça! Plof! A neve tá derretendo, e o Filya acha um pingente de gelo que caiu do telhado, pontudo que nem cenoura. Por que os pingentes de gelo crescem pra baixo?\n\n"
                 "Três palpites: os pingentes olham pra gente (Ron), algo puxa eles pra baixo (Topa), as gotinhas fazem o pingente (Filya). "
                 "Os amigos se escondem, e os pingentes nem viram: continuam iguais, de nariz pra baixo. "
                 "Nunca ande embaixo de telhado com pingente de gelo: ele é pesado, pontudo e pode cair bem na cabeça. "
                 "O Topa pula pra cima e cai pra baixo, toda vez! Em casa, uma gotinha desce pela colher até a pontinha e fica pendurada que nem continha: tudo cai, o pesado e o leve. "
                 "O Pik desenha um telhado: de dia, o sol derrete a neve e a gotinha corre pra beirada; de noite, o frio congela a gotinha, e o pingente cresce um pouquinho, gotinha por gotinha, sempre pra baixo. Por isso a ponta é fininha. "
                 "Na cozinha, a gente faz um pingentinho numa colher, no freezer. Na hora do chá com mel: adivinhas sobre o pingente e a neve. "
                 "Pingente não se lambe nem se come: no telhado tem poeira e sujeira, e ele é muito gelado. De noitinha, a poça congelou e escorrega: no gelo, de passinho. "
                 "Só adulto derruba pingente, e antes olha se não tem ninguém embaixo. Brincadeira “Pra baixo ou pra cima?”. "
                 "E por que os passarinhos ficam redondos no inverno?\n\n"
                 "Desenho educativo para crianças sobre os pingentes de gelo, a água e o gelo, e cuidados no inverno.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "🧊 बर्फ़ की डंडियाँ नीचे क्यों बढ़ती हैं?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून",
        'desc': ("🧊 रॉन बार्सिक की ओर दौड़ता है — और सीधे पोखर में गिर जाता है! छपाक! बर्फ़ पिघल रही है, और फ़िल्या को छत से गिरी बर्फ़ की डंडी मिलती है, गाजर जैसी नुकीली। बर्फ़ की डंडियाँ नीचे की ओर क्यों बढ़ती हैं?\n\n"
                 "तीन अंदाज़े: डंडियाँ हमें देख रही हैं (रॉन), उन्हें कुछ नीचे खींचता है (टोपा), डंडी को बूँदें बनाती हैं (फ़िल्या)। "
                 "दोस्त छिप जाते हैं — पर डंडियाँ नहीं मुड़तीं: वैसे ही लटकी रहती हैं, नाक नीचे करके। "
                 "बर्फ़ की डंडियों वाली छत के नीचे कभी नहीं चलते: डंडी भारी और नुकीली होती है और सीधे सिर पर गिर सकती है। "
                 "टोपा ऊपर कूदता है और नीचे गिरता है — हर बार! घर पर पानी की बूँद चम्मच पर नीचे बहकर सिरे पर मोती जैसी लटक जाती है: भारी हो या हल्का, सब नीचे गिरता है। "
                 "पिक छत बनाता है: दिन में धूप बर्फ़ पिघलाती है और बूँद छत के किनारे तक बहती है; रात को ठंड उसे जमा देती है — और डंडी बूँद-बूँद करके थोड़ी लंबी होती है, हमेशा नीचे की ओर। इसीलिए उसका सिरा पतला और नुकीला है। "
                 "रसोई में हम फ़्रीज़र में चम्मच पर छोटी-सी बर्फ़ की डंडी बनाते हैं। शहद वाली चाय के साथ: बर्फ़ की डंडी और बर्फ़ की पहेलियाँ। "
                 "बर्फ़ की डंडियाँ न चाटते हैं, न खाते हैं: छत पर धूल और गंदगी होती है, और वो बहुत ठंडी होती हैं। शाम को पोखर जमकर फिसलन भरा हो गया — बर्फ़ पर छोटे-छोटे क़दमों से चलते हैं। "
                 "डंडियाँ सिर्फ़ बड़े गिराते हैं, और पहले देखते हैं कि नीचे कोई न हो। खेल “नीचे या ऊपर?”। "
                 "और सर्दी में चिड़ियाँ गोल क्यों होती हैं?\n\n"
                 "बर्फ़ की डंडियों, पानी, बर्फ़ और सर्दी में सावधानी के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "🧊 WARUM WACHSEN EISZAPFEN NACH UNTEN?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 59",
        'desc': ("🧊 Ron rennt zu Barsik – und fällt mitten in eine Pfütze! Platsch! Der Schnee taut, und Filya findet einen Eiszapfen, der vom Dach gefallen ist – spitz wie eine Möhre. Warum wachsen Eiszapfen nach unten?\n\n"
                 "Drei Ideen: Die Eiszapfen schauen uns an (Ron), etwas zieht sie nach unten (Topa), Tropfen machen den Eiszapfen (Filya). "
                 "Die Freunde verstecken sich – und die Eiszapfen drehen sich nicht: Sie hängen wie vorher, mit der Nase nach unten. "
                 "Unter einem Dach mit Eiszapfen gehen wir nie: Ein Eiszapfen ist schwer und spitz und kann direkt auf den Kopf fallen. "
                 "Topa springt hoch und fällt runter – jedes Mal! Zu Hause läuft ein Wassertropfen am Löffel bis zur Spitze und hängt dort wie eine Perle: Alles fällt nach unten, Schweres und Leichtes. "
                 "Pik malt ein Dach: Am Tag schmilzt die Sonne den Schnee, und ein Tropfen läuft bis zum Dachrand; in der Nacht friert ihn der Frost – und der Eiszapfen wird ein bisschen länger, Tropfen für Tropfen, immer nach unten. Darum ist seine Spitze dünn und spitz. "
                 "In der Küche machen wir im Gefrierfach einen kleinen Eiszapfen auf einem Löffel. Beim Tee mit Honig: Rätsel über den Eiszapfen und den Schnee. "
                 "Eiszapfen lecken und essen wir nicht: Auf dem Dach sind Staub und Schmutz, und Eiszapfen sind sehr kalt. Am Abend ist die Pfütze gefroren und glatt – auf Eis gehen wir mit kleinen Schritten. "
                 "Eiszapfen schlagen nur Erwachsene herunter, und vorher schauen sie, dass unten niemand ist. Das Spiel „Nach unten oder nach oben?“. "
                 "Und warum sind Vögel im Winter rund?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Eiszapfen, Wasser und Eis – und wie man im Winter sicher bleibt.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "🧊 POURQUOI LES GLAÇONS POUSSENT VERS LE BAS ?! | Barsik le Chat | Dessin animé pour enfant",
        'desc': ("🧊 Ron court vers Barsik… et tombe dans une flaque ! Plouf ! La neige fond, et Filya trouve un glaçon tombé du toit, pointu comme une carotte. Pourquoi les glaçons poussent vers le bas ?\n\n"
                 "Trois idées : les glaçons nous regardent (Ron), quelque chose les tire vers le bas (Topa), ce sont les gouttes qui font le glaçon (Filya). "
                 "Les amis se cachent, et les glaçons ne se tournent pas : ils pendent comme avant, le nez vers le bas. "
                 "On ne marche jamais sous un toit avec des glaçons : un glaçon est lourd et pointu, et il peut tomber sur la tête. "
                 "Topa saute vers le haut et retombe vers le bas, à chaque fois ! À la maison, une goutte d'eau descend sur une cuillère jusqu'au bout et pend comme une perle : tout tombe, le lourd comme le léger. "
                 "Pik dessine un toit : le jour, le soleil fait fondre la neige, et une goutte coule jusqu'au bord du toit ; la nuit, le gel la fait geler, et le glaçon s'allonge un peu, goutte après goutte, toujours vers le bas. Voilà pourquoi son bout est fin et pointu. "
                 "Dans la cuisine, on fait un petit glaçon sur une cuillère, au congélateur. Pendant le thé au miel : des devinettes sur le glaçon et la neige. "
                 "On ne lèche pas les glaçons et on ne les mange pas : sur le toit, il y a de la poussière et de la saleté, et ils sont très froids. Le soir, la flaque a gelé et elle glisse : sur la glace, on marche à petits pas. "
                 "Seuls les adultes font tomber les glaçons, après avoir vérifié qu'il n'y a personne en dessous. Le jeu « Vers le bas, ou vers le haut ? ». "
                 "Et pourquoi les oiseaux sont ronds en hiver ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les glaçons, l'eau et la glace, et la prudence en hiver.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "🧊 لماذا تنمو دلايات الجليد إلى الأسفل؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 59",
        'desc': ("🧊 رون يركض إلى بارسيك… ويقع في بركة ماء! طش! الثلج يذوب، وفيليا يجد دلاية جليد سقطت من السطح، حادة مثل الجزرة. لماذا تنمو دلايات الجليد إلى الأسفل؟\n\n"
                 "ثلاث أفكار: الدلايات تنظر إلينا (رون)، شيء يشدها إلى الأسفل (توبا)، القطرات تصنع الدلاية (فيليا). "
                 "يختبئ الأصدقاء، والدلايات لا تلتفت: معلقة كما كانت، وأنفها إلى الأسفل. "
                 "لا نمشي أبدا تحت سطح عليه دلايات جليد: الدلاية ثقيلة وحادة وقد تسقط على الرأس. "
                 "توبا يقفز إلى الأعلى ويقع إلى الأسفل في كل مرة! في البيت تجري قطرة ماء على الملعقة حتى الطرف وتتعلق مثل خرزة: الثقيل والخفيف يسقطان إلى الأسفل. "
                 "بيك يرسم سطحا: في النهار تذيب الشمس الثلج وتجري القطرة إلى الحافة، وفي الليل يجمدها الصقيع، فتطول الدلاية قليلا، قطرة بعد قطرة، إلى الأسفل دائما. لهذا طرفها رفيع وحاد. "
                 "في المطبخ نصنع دلاية صغيرة على ملعقة في الفريزر. ومع الشاي والعسل: ألغاز عن دلاية الجليد والثلج. "
                 "لا نلعق دلايات الجليد ولا نأكلها: على السطح غبار ووسخ، وهي باردة جدا. وفي المساء تجمدت البركة وصارت زلقة، فنمشي على الجليد بخطوات صغيرة. "
                 "الكبار فقط يسقطون الدلايات، بعد أن يتأكدوا أن لا أحد تحتها. ولعبة «للأسفل أم للأعلى؟». "
                 "ولماذا تكون العصافير مستديرة في الشتاء؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن دلايات الجليد والماء والجليد والسلامة في الشتاء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "🧊 つららは、どうして、下に、のびるの？！ | ねこのバルシク | 子供向けアニメ | 第59話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🧊 ロンが、バルシクのところへ走ってきて、みずたまりに、パシャッ！雪が、とけています。フィーリャは、やねからおちた、にんじんみたいにとがった、つららを見つけました。つららは、どうして、下に、のびるのでしょう？ "
                 "考えは三つ：つららが、ぼくらを見ている（ロン）、下に、ひっぱられている（トパ）、しずくが、つららをつくる（フィーリャ）。"
                 "みんなでかくれても、つららは、むきません。はなを下にして、そのまま、ぶらさがっています。"
                 "つららのある、やねの下は、あるきません。つららは、おもくて、とがっていて、あたまにおちてくるかもしれないから。"
                 "トパは、上にとんで、下におちる。いつも！おうちでは、スプーンの水のしずくが、さきっぽまでながれて、ビーズみたいに、ぶらさがります。おもくても、かるくても、みんな下におちるの。"
                 "ピクが、やねをかきます。ひるは、お日さまが雪をとかして、しずくが、やねのはしへ。よるは、さむさで、しずくがこおって、つららが、すこしずつ、下へのびるの。だから、さきっぽは、ほそくて、とがっています。"
                 "だいどころで、れいとうこに入れたスプーンで、ちいさなつららを、つくります。はちみつのおちゃを、のみながら、つららと、雪のなぞなぞ。"
                 "つららは、なめないし、たべません。やねには、ほこりや、よごれがあって、とてもつめたいから。ゆうがた、みずたまりはこおって、つるつる。こおりの上は、ちいさな足で、そっとあるこうね。"
                 "つららをおとすのは、おとなだけ。下にだれもいないか、たしかめてからです。「下？上？」ゲーム。"
                 "では、とりは、どうして、冬に、まるいのでしょう？\n\n"
                 "つららと、水と、こおりと、冬のあんぜんについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "🧊 BUZ SARKITLARI NEDEN AŞAĞI UZAR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 59",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🧊 Ron, Barsik'e koşuyor ve su birikintisine düşüyor! Şap! Kar eriyor, Filya da çatıdan düşmüş, havuç gibi sivri bir buz sarkıtı buluyor. Buz sarkıtları neden aşağı uzar?\n\n"
                 "Üç tahmin: buz sarkıtları bize bakıyor (Ron), onları bir şey aşağı çekiyor (Topa), buz sarkıtını damlalar yapıyor (Filya). "
                 "Arkadaşlar saklanıyor, buz sarkıtları dönmüyor: aynen asılı duruyorlar, burunları aşağıda. "
                 "Buz sarkıtlı çatının altından asla geçmeyiz: buz sarkıtı ağır ve sivridir, tam başımıza düşebilir. "
                 "Topa yukarı zıplıyor, aşağı düşüyor, her seferinde! Evde bir su damlası kaşıktan ucuna kadar akıyor ve boncuk gibi asılı kalıyor: ağır da hafif de her şey aşağı düşer. "
                 "Pik bir çatı çiziyor: gündüz güneş karı eritir, damla çatının kenarına akar; gece ayaz onu dondurur ve buz sarkıtı damla damla, hep aşağı doğru biraz uzar. Ucu bu yüzden ince ve sivri. "
                 "Mutfakta buzlukta bir kaşığın üstünde minik bir buz sarkıtı yapıyoruz. Ballı çay içerken buz sarkıtı ve kar bilmeceleri. "
                 "Buz sarkıtı yalanmaz, yenmez: çatıda toz ve kir var, hem de çok soğuk. Akşam su birikintisi donmuş ve kaygan, buzda minik adımlarla yürürüz. "
                 "Buz sarkıtlarını sadece büyükler düşürür, önce altta kimse olmadığına bakarlar. “Aşağı mı, yukarı mı?” oyunu. "
                 "Peki kuşlar kışın neden yuvarlak?\n\n"
                 "Buz sarkıtları, su, buz ve kışın dikkatli olmak hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış")},
 'id': {'title': "🧊 KENAPA ES GANTUNG TUMBUH KE BAWAH?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 59",
        'desc': ("🧊 Ron berlari ke Barsik — dan jatuh ke genangan air! Byur! Salju meleleh, dan Filya menemukan es gantung yang jatuh dari atap, runcing seperti wortel. Kenapa es gantung tumbuh ke bawah?\n\n"
                 "Tiga tebakan: es gantung melihat kita (Ron), ada yang menarik mereka ke bawah (Topa), es gantung dibuat oleh tetesan (Filya). "
                 "Teman-teman bersembunyi, tapi es gantung tidak menoleh: tetap menggantung, hidungnya ke bawah. "
                 "Jangan pernah lewat di bawah atap yang ada es gantungnya: es gantung berat dan runcing, bisa jatuh ke kepala. "
                 "Topa melompat ke atas dan jatuh ke bawah, setiap kali! Di rumah, tetesan air mengalir di sendok sampai ke ujung dan menggantung seperti manik-manik: yang berat dan yang ringan, semua jatuh ke bawah. "
                 "Pik menggambar atap: siang hari matahari melelehkan salju, dan tetesan mengalir ke pinggir atap; malam hari udara dingin membekukannya, dan es gantung bertambah panjang sedikit demi sedikit, tetes demi tetes, selalu ke bawah. Makanya ujungnya tipis dan runcing. "
                 "Di dapur, kita membuat es gantung kecil di sendok dalam freezer. Sambil minum teh dengan madu: teka-teki tentang es gantung dan salju. "
                 "Es gantung tidak dijilat dan tidak dimakan: di atap ada debu dan kotoran, dan es gantung dingin sekali. Sore hari genangan air membeku dan licin, jadi di atas es kita berjalan dengan langkah kecil. "
                 "Yang boleh menjatuhkan es gantung hanya orang dewasa, setelah memastikan tidak ada orang di bawah. Permainan “Ke bawah atau ke atas?”. "
                 "Lalu kenapa burung bulat di musim dingin?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang es gantung, air dan es, serta keselamatan di musim dingin.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
