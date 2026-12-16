# Названия и описания серии 71 «Лапка прилипла?!» (почему мёд липкий) на 10 языках для YouTube. В perevod/<сборка>.json → ключ "yt".
# Русское: «🍯 ЛАПКА ПРИЛИПЛА?! Топа и липкий-липкий мёд | Кот Барсик | Новая серия 71». Первая часть названия (до « | ») — она же на обложке, слова — из второй реплики Топы в tr71.py:
#   STICKY PAW?! / ¿PATITA PEGADA?! / PATINHA GRUDOU?! / पंजा चिपक गया?! / PFOTE KLEBT FEST?! / PATTE COLLÉE ?! / يدي التصقت؟! / てが、くっついた？！ / PATİM YAPIŞTI?! / TANGAN LENGKET?!
# Вид — как yt70.py: {язык: {'title', 'desc'}}, дальше в названии — бренд | главный запрос | «серия» N (trTitle в lang_lib.js). Вопрос серии — как в tr71.py; последний вопрос — название 72-й («Почему мы чихаем?»).
# tr: первая строка описания — нынешняя строка lang_lib.js, чтобы trDesc её не задвоил; в описании (его читают, а не слушают) тёплая вода — «ılık». ja: первая строка — 子供向けアニメ：…（日本語）。
#   id: без строки поиска, без строки о голосе, без хэштегов и без «é». ar — без строки 🐱. Пятый хэштег — тема серии (мёд).
# Наука и безопасность — как в репликах: в мёде много сахара и мало воды, он густой, мочит лапку и не отпускает; тёплая вода растворяет сахар; на холоде гуще;
#   детям до года мёд нельзя; кто ещё не пробовал — сначала спросить маму; после мёда чистим зубы; липкими лапками ничего не трогаем.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt71.py печатает обе длины).
YT = {
 'en': {'title': "🍯 STICKY PAW?! | Barsik the Cat | Cartoon for Kids | Episode 71",
        'desc': ("🍯 Topa took some honey, and now: “My paw is stuck! The honey won't let me go!” Filya runs to help, slips and arrives lying down! Why is honey so sticky?\n\n"
                 "Three guesses: there's glue in it (Topa), it's just wet, like a wet sock (Filya), it ate too much sugar and got thick and lazy (Ron). "
                 "Glue dries overnight, but yesterday's drop of honey is still soft — and now a pillow is stuck to Filya! So honey isn't glue. "
                 "Two drops on a plate: the water runs away at once, and the honey crawls like a snail. Water is wet, but not sticky. "
                 "Barsik takes the honey out in the frost: it'll freeze and fall off! But honey doesn't freeze like water, it just gets thicker. Ron races a drop of honey on his sled — and goes down the hill twice before it falls! In the cold, honey is thicker. When it's warm, it's runnier. "
                 "At home, cold water hardly helps. But warm water (not hot — Mom poured it) dissolves the sugar, and the paw is free! Honey has lots of sugar and little water. It's thick: it wets the paw, hugs it, and won't let go. Ron guessed right! "
                 "Try it at home with grown-ups: put a drop of water and a drop of honey on a saucer and touch them. Then wash the honey off with cold water and with warm. Which one is faster? "
                 "Who makes honey? Bees! In summer they gather nectar, flap their wings, and the extra water flies away. In winter they huddle in the hive and eat their honey. And white, hard honey hasn't gone bad — its sugar just gathered into little grains. "
                 "Important: babies under one year old can't have honey! If you've never tried it, ask your mom first. After honey, we brush our teeth. And if our paws are sticky, we don't touch anything — we wash them with warm water and soap. "
                 "Riddles (Topa? No, honey! Barsik? No, a bee!) and the game “Sticky or not sticky?”: honey on a paw, a drop of water, jam on a cheek, Ron's wet nose, dry sugar (Ron gets it wrong and buzzes!), a clean paw — and Ron after pancakes with honey. "
                 "In the evening, the friends catch snowflakes with their noses — and sneeze! Why do we sneeze?\n\n"
                 "A kind educational cartoon for kids about honey: why it's sticky, why warm water washes it off, how bees make it, and who can't have honey.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #honey #learningforkids")},
 'es': {'title': "🍯 ¿PATITA PEGADA?! | Barsik el Gato | Dibujos animados para niños | Episodio 71",
        'desc': ("🍯 Topa agarró miel, y ahora: «¡Se me pegó la patita! ¡La miel no me suelta!». Filya corre a ayudar, se resbala ¡y llega acostado! ¿Por qué la miel es tan pegajosa?\n\n"
                 "Tres ideas: le echaron pegamento (Topa), solo está mojada, como un calcetín (Filya), comió mucha azúcar y se puso espesa y perezosa (Ron). "
                 "El pegamento se seca en una noche, pero la gota de miel de ayer sigue blandita, ¡y ahora la almohada se le pegó a Filya! La miel no es pegamento. "
                 "Dos gotas en un plato: el agua se escapa enseguida, y la miel va despacito, como un caracol. El agua moja, pero no es pegajosa. "
                 "Barsik saca la miel al frío: ¡se congela y se cae! Pero la miel no se congela como el agua, solo se pone más espesa. Ron hace una carrera en trineo contra una gota de miel, ¡y baja la colina dos veces antes de que caiga! Con frío, la miel es espesa. Con calor, más líquida. "
                 "En casa, el agua fría casi no ayuda. Pero el agua tibia (no caliente; la sirvió mamá) disuelve el azúcar, ¡y la patita queda libre! La miel tiene mucha azúcar y poca agua. Es espesa: moja la patita, la abraza y no la suelta. ¡Ron acertó! "
                 "Háganlo en casa con un adulto: pongan una gota de agua y una de miel en un platito y tóquenlas. Luego quiten la miel con agua fría y con agua tibia. ¿Cuál es más rápida? "
                 "¿Quién hace la miel? ¡Las abejas! En verano juntan néctar, baten las alitas, y el agua que sobra se va volando. En invierno se juntan en la colmena y comen su miel. Y si la miel está blanca y dura, no se echó a perder: el azúcar se juntó en granitos. "
                 "Importante: ¡los bebés menores de un año no pueden comer miel! Si nunca la probaron, primero pregunten a mamá. Después de la miel nos lavamos los dientes. Y con las patitas pegajosas no tocamos nada: las lavamos con agua tibia y jabón. "
                 "Adivinanzas (¿Topa? ¡No, la miel! ¿Barsik? ¡No, la abejita!) y el juego «¿Pegajoso o no pegajoso?»: miel en la patita, una gota de agua, mermelada en el cachete, la nariz mojada de Ron, azúcar seca (¡Ron se equivoca y zumba!), una patita limpia… y Ron después de los panqueques con miel. "
                 "De noche, los amigos atrapan copos de nieve con la nariz, ¡y estornudan! ¿Por qué estornudamos?\n\n"
                 "Dibujos animados educativos para niños sobre la miel: por qué es pegajosa, por qué el agua tibia la quita, cómo la hacen las abejas y quién no puede comerla.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #miel #niños")},
 'pt': {'title': "🍯 PATINHA GRUDOU?! | Barsik o Gato | Desenho animado infantil | Episódio 71",
        'desc': ("🍯 O Topa pegou mel, e agora: “A minha patinha grudou! O mel não me solta!” O Filya corre para ajudar, escorrega e chega deitado! Por que o mel gruda tanto?\n\n"
                 "Três palpites: puseram cola nele (Topa), ele só está molhado, como uma meia (Filya), comeu açúcar demais e ficou grosso e preguiçoso (Ron). "
                 "A cola seca numa noite, mas a gota de mel de ontem continua molinha — e agora o travesseiro grudou no Filya! Então o mel não é cola. "
                 "Duas gotas num prato: a água foge logo, e o mel vai devagarinho, que nem um caracol. A água é molhada, mas não gruda. "
                 "O Barsik leva o mel para o frio: ele congela e cai! Mas o mel não congela como a água, só fica mais grosso. O Ron aposta corrida de trenó com uma gota de mel — e desce o morrinho duas vezes antes de ela cair! No frio, o mel é grosso. No calor, mais líquido. "
                 "Em casa, a água fria quase não ajuda. Mas a água morna (não quente, foi a mamãe que colocou) dissolve o açúcar, e a patinha está livre! O mel tem muito açúcar e pouca água. Ele é grosso: molha a patinha, abraça e não solta. O Ron acertou! "
                 "Façam em casa com um adulto: pinguem uma gota de água e uma de mel num pratinho e toquem. Depois lavem o mel com água fria e com água morna. Qual é mais rápida? "
                 "Quem faz o mel? As abelhas! No verão elas juntam néctar, batem as asinhas, e a água que sobra vai embora. No inverno ficam juntinhas na colmeia e comem o mel delas. E o mel branco e duro não estragou: o açúcar só virou grãozinhos. "
                 "Importante: bebê com menos de um ano não pode comer mel! Se vocês nunca provaram, primeiro perguntem para a mamãe. Depois do mel, escovamos os dentes. E com as patinhas grudentas a gente não toca em nada: lava com água morna e sabão. "
                 "Adivinhas (o Topa? Não, o mel! O Barsik? Não, a abelhinha!) e o jogo “Gruda ou não gruda?”: mel na patinha, uma gota de água, geleia na bochecha, o nariz molhado do Ron, açúcar seco (o Ron erra e vai zumbir!), uma patinha limpa — e o Ron depois da panqueca com mel. "
                 "À noite, os amigos pegam flocos de neve com o nariz — e espirram! Por que a gente espirra?\n\n"
                 "Desenho educativo para crianças sobre o mel: por que ele gruda, por que a água morna limpa, como as abelhas fazem o mel e quem não pode comer.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #mel")},
 'hi': {'title': "🍯 पंजा चिपक गया?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 71",
        'desc': ("🍯 टोपा ने शहद लिया, और लो: “पंजा चिपक गया! शहद मुझे छोड़ता ही नहीं!” फ़िल्या मदद को दौड़ता है, फिसलता है और लेटे-लेटे पहुँचता है! शहद इतना चिपचिपा क्यों होता है?\n\n"
                 "तीन अंदाज़े: इसमें गोंद डाला है (टोपा), ये बस गीला है, जैसे गीला मोज़ा (फ़िल्या), इसने बहुत चीनी खा ली और गाढ़ा और आलसी हो गया (रॉन)। "
                 "गोंद रात भर में सूख जाता है, पर कल की शहद की बूँद अब भी नरम है — और अब तकिया फ़िल्या से चिपक गया! यानी शहद गोंद नहीं है। "
                 "प्लेट पर दो बूँदें: पानी तुरंत भाग जाता है, और शहद घोंघे की तरह रेंगता है। पानी गीला है, पर चिपचिपा नहीं। "
                 "बार्सिक शहद को ठंड में ले जाता है: जम जाएगा और गिर जाएगा! पर शहद पानी की तरह नहीं जमता, बस और गाढ़ा हो जाता है। रॉन स्लेज पर शहद की बूँद से दौड़ लगाता है — और बूँद गिरने से पहले दो बार पहाड़ी से फिसल लेता है! ठंड में शहद गाढ़ा होता है, और गरमी में पतला। "
                 "घर पर ठंडे पानी से शहद मुश्किल से छूटता है। पर गुनगुना पानी (गरम नहीं, और मम्मी ने डाला है) चीनी को घोल देता है, और पंजा आज़ाद! शहद में चीनी ज़्यादा है, पानी कम। वो गाढ़ा है: पंजे को भिगोता है, गले लगाता है और छोड़ता नहीं। रॉन सही था! "
                 "घर पर बड़ों के साथ करके देखो: प्लेट पर पानी और शहद की एक-एक बूँद टपकाओ और उँगली से छुओ। फिर शहद को ठंडे और गुनगुने पानी से धोओ। किससे जल्दी छूटता है? "
                 "शहद कौन बनाता है? मधुमक्खियाँ! गर्मी में वो मकरंद जमा करती हैं, पंख हिलाती हैं, और फ़ालतू पानी उड़ जाता है। सर्दी में वो छत्ते में सटकर गरम रहती हैं और अपना शहद खाती हैं। और सफ़ेद, सख़्त शहद ख़राब नहीं होता: बस चीनी के दाने बन जाते हैं। "
                 "ज़रूरी बात: एक साल से छोटे बच्चों को शहद नहीं देते! अगर तुमने शहद कभी नहीं चखा, तो पहले मम्मी से पूछो। शहद के बाद दाँत साफ़ करते हैं। और पंजे चिपचिपे हों, तो कुछ नहीं छूते: उन्हें गुनगुने पानी और साबुन से धोते हैं। "
                 "पहेलियाँ (टोपा? नहीं, शहद! बार्सिक? नहीं, मधुमक्खी!) और खेल “चिपचिपा है या नहीं?”: पंजे पर शहद, पानी की बूँद, गाल पर जैम, रॉन की गीली नाक, सूखी चीनी (रॉन ग़लती करता है और मधुमक्खी बनता है!), साफ़ पंजा — और शहद वाले पराठे खाकर रॉन। "
                 "शाम को दोस्त नाक से बर्फ़ के फाहे पकड़ते हैं — और छींकते हैं! हमें छींक क्यों आती है?\n\n"
                 "शहद के बारे में बच्चों का प्यारा शैक्षिक कार्टून: शहद चिपचिपा क्यों होता है, गुनगुने पानी से क्यों छूटता है, मधुमक्खियाँ उसे कैसे बनाती हैं और किसे शहद नहीं देते।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #शहद")},
 'de': {'title': "🍯 PFOTE KLEBT FEST?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 71",
        'desc': ("🍯 Topa hat Honig genommen, und jetzt: „Meine Pfote klebt fest! Der Honig lässt mich nicht los!“ Filya rennt zu Hilfe, rutscht aus und kommt im Liegen an! Warum ist Honig so klebrig?\n\n"
                 "Drei Ideen: Da hat jemand Kleber reingetan (Topa), er ist einfach nass, wie eine nasse Socke (Filya), er hat zu viel Zucker gefuttert und ist jetzt dick und faul (Ron). "
                 "Kleber trocknet über Nacht, aber der Honigtropfen von gestern ist noch ganz weich – und jetzt klebt ein Kissen an Filya! Honig ist also kein Kleber. "
                 "Zwei Tropfen auf einem Teller: Das Wasser läuft sofort weg, und der Honig kriecht wie eine Schnecke. Wasser ist nass, aber nicht klebrig. "
                 "Barsik bringt den Honig raus in den Frost: Er friert und fällt ab! Aber Honig friert nicht wie Wasser, er wird nur dicker. Ron fährt mit dem Schlitten um die Wette mit einem Honigtropfen – und rodelt zweimal den Hügel runter, bevor der Tropfen fällt! In der Kälte ist Honig dicker, in der Wärme flüssiger. "
                 "Zu Hause hilft kaltes Wasser kaum. Aber warmes Wasser (nicht heiß, Mama hat es eingegossen) löst den Zucker auf, und die Pfote ist frei! Im Honig ist viel Zucker und wenig Wasser. Er ist dick: Er macht die Pfote nass, umarmt sie und lässt sie nicht los. Ron hatte recht! "
                 "Probiert das zu Hause mit Erwachsenen: Tropft Wasser und Honig auf einen Teller und fasst sie mit dem Finger an. Dann wascht den Honig mit kaltem und mit warmem Wasser ab. Welches ist schneller? "
                 "Wer macht den Honig? Die Bienen! Im Sommer sammeln sie Nektar, schlagen mit den Flügeln, und das überflüssige Wasser fliegt weg. Im Winter wärmen sie sich zusammen im Bienenstock und essen ihren Honig. Und weißer, harter Honig ist nicht schlecht: Der Zucker ist nur zu Körnchen geworden. "
                 "Wichtig: Babys unter einem Jahr dürfen keinen Honig essen! Wenn ihr ihn noch nie probiert habt, fragt zuerst Mama. Nach dem Honig putzen wir die Zähne. Und sind die Pfoten klebrig, fassen wir nichts an: Wir waschen sie mit warmem Wasser und Seife. "
                 "Rätsel (Topa? Nein, der Honig! Barsik? Nein, die Biene!) und das Spiel „Klebrig oder nicht klebrig?“: Honig an der Pfote, ein Tropfen Wasser, Marmelade auf der Backe, Rons nasse Nase, trockener Zucker (Ron irrt sich und summt!), eine saubere Pfote – und Ron nach Pfannkuchen mit Honig. "
                 "Am Abend fangen die Freunde Schneeflocken mit der Nase – und niesen! Warum niesen wir?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Honig: warum er klebrig ist, warum warmes Wasser ihn abwäscht, wie Bienen ihn machen und wer keinen Honig essen darf.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #honig")},
 'fr': {'title': "🍯 PATTE COLLÉE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 71",
        'desc': ("🍯 Topa a pris du miel, et voilà : « Ma patte est collée ! Le miel ne me lâche pas ! » Filya court l'aider, glisse… et arrive sur le ventre ! Pourquoi le miel colle autant ?\n\n"
                 "Trois idées : on y a mis de la colle (Topa), il est juste mouillé, comme une chaussette (Filya), il a mangé trop de sucre, et il est devenu épais et paresseux (Ron). "
                 "La colle sèche en une nuit, mais la goutte de miel d'hier est encore molle… et maintenant, l'oreiller est collé à Filya ! Le miel n'est donc pas de la colle. "
                 "Deux gouttes sur une assiette : l'eau se sauve tout de suite, et le miel avance comme un escargot. L'eau mouille, mais elle ne colle pas. "
                 "Barsik sort le miel dans le froid : il va geler et tomber ! Mais le miel ne gèle pas comme l'eau, il devient juste plus épais. Ron fait la course en luge avec une goutte de miel… et il descend la colline deux fois avant qu'elle tombe ! Au froid, le miel est plus épais. Au chaud, il est plus liquide. "
                 "À la maison, l'eau froide n'aide presque pas. Mais l'eau tiède (pas chaude, c'est maman qui l'a versée) fait fondre le sucre, et la patte est libre ! Dans le miel, il y a beaucoup de sucre et peu d'eau. Il est épais : il mouille la patte, lui fait un câlin et ne la lâche plus. Ron avait raison ! "
                 "Essayez chez vous avec un adulte : posez une goutte d'eau et une goutte de miel sur une assiette, et touchez du doigt. Puis rincez le miel à l'eau froide, et à l'eau tiède. Laquelle est la plus rapide ? "
                 "Qui fait le miel ? Les abeilles ! L'été, elles récoltent du nectar, elles battent des ailes, et l'eau en trop s'envole. L'hiver, elles se serrent dans la ruche et mangent leur miel. Et le miel blanc et dur n'est pas abîmé : le sucre s'est juste mis en petits grains. "
                 "Important : les bébés de moins d'un an ne doivent pas manger de miel ! Si vous n'en avez jamais goûté, demandez d'abord à maman. Après le miel, on se brosse les dents. Et si nos pattes sont collantes, on ne touche à rien : on les lave à l'eau tiède, avec du savon. "
                 "Des devinettes (Topa ? Non, le miel ! Barsik ? Non, l'abeille !) et le jeu « Ça colle, ou pas ? » : du miel sur la patte, une goutte d'eau, de la confiture sur la joue, le nez mouillé de Ron, du sucre sec (Ron se trompe et bourdonne !), une patte propre… et Ron après les crêpes au miel. "
                 "Le soir, les amis attrapent des flocons avec le nez… et ils éternuent ! Pourquoi on éternue ?\n\n"
                 "Un dessin animé éducatif pour enfants sur le miel : pourquoi il colle, pourquoi l'eau tiède l'enlève, comment les abeilles le fabriquent et qui ne doit pas en manger.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #miel")},
 'ar': {'title': "🍯 يدي التصقت؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 71",
        'desc': ("🍯 أخذ توبا العسل فصاح: يدي التصقت! العسل لا يتركني! يركض فيليا ليساعده فينزلق ويصل زاحفا! لماذا العسل لزج؟\n\n"
                 "ثلاث أفكار: وضعوا فيه غراء (توبا)، هو مبلل فقط مثل الجورب (فيليا)، أكل سكرا كثيرا فصار كثيفا وكسولا (رون). "
                 "الغراء يجف في ليلة واحدة، لكن قطرة العسل منذ الأمس ما زالت طرية، وها هي الوسادة تلتصق بفيليا! إذن العسل ليس غراء. "
                 "قطرتان على صحن: الماء يهرب فورا، والعسل يزحف ببطء مثل الحلزون. الماء يبلل لكنه ليس لزجا. "
                 "يخرج بارسيك العسل إلى الصقيع ليتجمد ويسقط! لكن العسل لا يتجمد مثل الماء، بل يصير أكثف. ويتسابق رون على الزلاجة مع قطرة عسل، فينزل التلة مرتين قبل أن تسقط! العسل أكثف في البرد، وأخف في الدفء. "
                 "في البيت لا ينفع الماء البارد كثيرا. أما الماء الدافئ (ليس ساخنا، وقد صبته الأم) فيذيب السكر، وتتحرر اليد! في العسل سكر كثير وماء قليل. إنه كثيف: يبلل اليد ويعانقها ولا يتركها. فكرة رون صحيحة! "
                 "جربوا في البيت مع الكبار: ضعوا في صحن قطرة ماء وقطرة عسل والمسوهما. ثم اغسلوا العسل بماء بارد ثم دافئ. أيهما أسرع؟ "
                 "ومن يصنع العسل؟ النحل! في الصيف يجمع الرحيق ويرفرف بأجنحته، فيطير الماء الزائد. وفي الشتاء يتجمع في الخلية ويتدفأ ويأكل عسله. والعسل الأبيض الصلب ليس فاسدا، فالسكر صار حبيبات. "
                 "مهم: العسل ممنوع للرضع قبل عمر سنة! وإن لم تجربوه من قبل، فاسألوا أمكم أولا. بعد العسل ننظف أسناننا. واليد اللزجة لا تلمس شيئا: نغسلها بماء دافئ وصابون. "
                 "ألغاز (توبا؟ لا، العسل! بارسيك؟ لا، النحلة!)، ولعبة «لزج أم لا؟»: عسل على اليد، قطرة ماء، مربى على الخد، أنف رون المبلل، سكر جاف (رون يخطئ فيصبح نحلة!)، يد نظيفة، ورون بعد فطائر العسل. "
                 "وفي المساء يمسك الأصدقاء الثلج بأنوفهم، فيعطسون! لماذا نعطس؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن العسل: لماذا هو لزج، ولماذا يزيله الماء الدافئ، وكيف يصنعه النحل، ومن لا يجوز له أن يأكله، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #العسل")},
 'ja': {'title': "🍯 てが、くっついた？！ | ねこのバルシク | 子供向けアニメ | 第71話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🍯 トパが、はちみつを、さわったら、「てが、くっついた！はちみつが、はなしてくれない！」たすけに、はしってきた、フィーリャは、すべって、ねたまま、とうちゃく！はちみつは、どうして、べたべたなのでしょう？"
                 "考えは三つ：のりが、はいってる（トパ）、くつしたみたいに、ぬれてるだけ（フィーリャ）、おさとうを、たべすぎて、とろとろの、なまけものに、なった（ロン）。"
                 "のりは、ひとばんで、かわきます。でも、きのうの、はちみつは、まだ、やわらかい。こんどは、まくらが、フィーリャに、くっついた！はちみつは、のりでは、ありません。"
                 "おさらに、しずくを、ふたつ。おみずは、すぐ、にげて、はちみつは、かたつむりみたいに、ゆっくり。おみずは、ぬれるけど、べたべたしません。"
                 "バルシクは、はちみつを、さむい、そとへ。こおって、とれるかな？でも、はちみつは、おみずみたいには、こおらないで、かたくなるだけ。ロンは、そりで、はちみつの、しずくと、きょうそう！しずくが、おちるまえに、にかいも、すべりました。はちみつは、さむいと、かたくて、あったかいと、さらさら。"
                 "おうちで、つめたい、おみずでは、なかなか、おちません。でも、ぬるい、おゆ（あつくないよ。ママが、いれてくれました）は、おさとうを、とかします。ては、じゆう！はちみつは、おさとうが、いっぱいで、おみずが、ちょっぴり。とろとろだから、てを、ぬらして、ぎゅっと、だきついて、はなさないのです。ロンの考えが、あたり！"
                 "おうちで、おとなと、やってみてね：おさらに、おみずと、はちみつを、ひとしずく。ゆびで、さわってね。つぎは、つめたい、おみずと、ぬるい、おゆで、あらってみよう。どっちが、はやい？"
                 "はちみつは、だれが、つくるの？みつばち！なつに、おはなの、みつを、あつめて、はねを、パタパタ。いらない、おみずが、とんでいきます。ふゆは、すの、なかで、くっついて、ぽかぽか。はちみつも、たべます。しろくて、かたい、はちみつは、おさとうが、つぶに、なっただけ。だめに、なったのでは、ありません。"
                 "たいせつな、こと：いっさいまえの、あかちゃんに、はちみつは、だめ！まだ、たべたことが、ないなら、さきに、ママに、きいてね。たべたら、歯を、みがこう。てが、べたべたなら、なにも、さわらないで、ぬるい、おゆと、せっけんで、あらおうね。"
                 "なぞなぞ（トパ？いいえ、はちみつ！バルシク？いいえ、みつばち！）と、「べたべた？べたべたじゃない？」ゲーム。ての、はちみつ、おみず、ほっぺの、ジャム、ロンの、ぬれた、はな、かわいた、おさとう（ロンは、まちがえて、みつばちに！）、あらった、て、そして、はちみつケーキを、たべた、ロン。"
                 "よる、みんなは、はなで、ゆきを、つかまえて…くしゃみ！どうして、くしゃみが、でるのでしょう？\n\n"
                 "はちみつは、どうして、べたべたなのか、どうして、ぬるい、おゆで、おちるのか、みつばちが、どうやって、つくるのか、だれが、たべては、いけないのかを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #はちみつ")},
 'tr': {'title': "🍯 PATİM YAPIŞTI?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 71",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🍯 Topa balı eline alıyor ve: “Patim yapıştı, bal beni bırakmıyor!” Filya yardıma koşuyor, kayıyor ve yatarak geliyor! Bal neden bu kadar yapışkan?\n\n"
                 "Üç tahmin: içine yapıştırıcı koymuşlar (Topa), sadece ıslak, ıslak çorap gibi (Filya), çok şeker yemiş, koyu ve tembel olmuş (Ron). "
                 "Yapıştırıcı bir gecede kurur, ama dünkü bal damlası hâlâ yumuşacık. Şimdi de yastık Filya'ya yapıştı! Demek bal yapıştırıcı değil. "
                 "Tabakta iki damla: su hemen kaçıyor, bal salyangoz gibi yavaş yavaş sürünüyor. Su ıslak ama yapışkan değil. "
                 "Barsik balı soğuğa çıkarıyor: donar ve düşer! Ama bal su gibi donmaz, sadece koyulaşır. Ron kızakla bal damlasıyla yarışıyor ve damla düşene kadar tepeden iki kez kayıyor! Soğukta bal koyudur, sıcakta akışkan olur. "
                 "Evde soğuk su pek işe yaramıyor. Ama ılık su (sıcak değil, annesi koydu) şekeri eritiyor ve pati serbest! Balda çok şeker, az su var. Koyudur: patiyi ıslatır, ona sarılır, bırakmaz. Ron'un tahmini doğru! "
                 "Bunu evde büyüklerle deneyin: tabağa bir damla su, bir damla bal koyun ve parmağınızla dokunun. Sonra balı soğuk suyla ve ılık suyla yıkayın. Hangisi daha hızlı? "
                 "Balı kim yapar? Arılar! Yazın nektar toplar, kanat çırparlar, fazla su uçup gider. Kışın kovanda sarılıp ısınır, ballarını yerler. Beyaz ve sert bal bozulmamıştır, şekeri tane tane olmuştur. "
                 "Önemli: bir yaşından küçük bebeklere bal yasak! Siz de hiç yemediyseniz, önce annenize sorun. Baldan sonra dişlerimizi fırçalarız. Patiler yapışkansa hiçbir şeye dokunmayız, ılık su ve sabunla yıkarız. "
                 "Bilmeceler (Topa mı? Hayır, bal! Barsik mi? Hayır, arı!) ve “Yapışkan mı, değil mi?” oyunu: patideki bal, bir damla su, yanaktaki reçel, Ron'un ıslak burnu, kuru toz şeker (Ron yanılıyor ve vızıldıyor!), yıkanmış pati ve ballı krepten sonra Ron. "
                 "Akşam arkadaşlar kar tanelerini burunlarıyla yakalıyor ve hapşırıyor! Neden hapşırırız?\n\n"
                 "Bal hakkında sevimli, eğitici bir çizgi film: bal neden yapışkandır, ılık su onu neden temizler, arılar balı nasıl yapar ve kimler bal yiyemez.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #bal")},
 'id': {'title': "🍯 TANGAN LENGKET?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 71",
        'desc': ("🍯 Topa memegang madu, lalu: “Tanganku lengket! Madunya tidak mau lepas!” Filya berlari membantu, terpeleset, dan datang sambil tiduran! Kenapa madu lengket sekali?\n\n"
                 "Tiga tebakan: ada lemnya (Topa), cuma basah seperti kaus kaki basah (Filya), kebanyakan makan gula jadi kental dan malas (Ron). "
                 "Lem kering dalam semalam, tapi tetesan madu kemarin masih lembek — dan sekarang bantal menempel di Filya! Jadi madu bukan lem. "
                 "Dua tetes di piring: air langsung kabur, madu merayap pelan-pelan seperti siput. Air itu basah, tapi tidak lengket. "
                 "Barsik membawa madu ke luar yang dingin: nanti beku lalu lepas! Tapi madu tidak membeku seperti air, cuma makin kental. Ron balapan dengan setetes madu — dan sudah dua kali meluncur dari bukit sebelum madunya jatuh! Saat dingin, madu kental. Kalau hangat, jadi encer. "
                 "Di rumah, air dingin hampir tidak membantu. Tapi air hangat (bukan panas, ibu yang menuangkan) melarutkan gula, dan tangan pun bebas! Madu banyak gulanya dan sedikit airnya. Madu kental: membasahi tangan, memeluknya, dan tidak mau lepas. Tebakan Ron betul! "
                 "Coba di rumah dengan orang dewasa: teteskan air dan madu di piring, lalu sentuh pakai jari. Setelah itu cuci madunya dengan air dingin dan air hangat. Mana yang lebih cepat? "
                 "Siapa yang membuat madu? Lebah! Mereka mengumpulkan nektar, mengepakkan sayap, dan kelebihan airnya terbang. Saat dingin mereka merapat di sarang biar hangat sambil makan madu. Madu yang putih dan keras tidak basi: gulanya cuma jadi butiran. "
                 "Penting: bayi di bawah satu tahun tidak boleh makan madu! Kalau kalian belum pernah coba, tanya ibu dulu. Habis makan madu, gosok gigi. Kalau tangan lengket, jangan pegang apa-apa: cuci pakai air hangat dan sabun. "
                 "Teka-teki (Topa? Bukan, madu! Barsik? Bukan, lebah!) dan permainan “Lengket atau tidak?”: madu di tangan, setetes air, selai di pipi, hidung basah Ron, gula kering (Ron salah dan harus berdengung!), tangan yang sudah dicuci — dan Ron habis makan kue madu. "
                 "Malam hari, mereka menangkap salju pakai hidung — lalu bersin! Kenapa kita bersin?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang madu: kenapa madu lengket, kenapa air hangat membersihkannya, bagaimana lebah membuatnya, dan siapa yang tidak boleh makan madu.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
