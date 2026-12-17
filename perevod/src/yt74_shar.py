# Названия и описания серии 74 «Нос огромный?!» (ёлочный шар) на 10 языках для YouTube. В perevod/<сборка>.json → ключ "yt". Файл yt74.py — другая серия (новогодняя).
# Русское: «🎄 НОС ОГРОМНЫЙ?! Кто живёт в ёлочном шарике | Кот Барсик | Новая серия 74». Первая часть названия (до « | ») — она же на обложке:
#   HUGE NOSE?! / ¿NARIZ GIGANTE?! / NARIZ GIGANTE?! / इतनी बड़ी नाक?! / RIESENNASE?! / NEZ ÉNORME ?! / أنف ضخم؟! / はなが、でっかい？！ / KOCAMAN BURUN?! / HIDUNG RAKSASA?!
# Вид — как yt72.py: {язык: {'title', 'desc'}}, дальше в названии — бренд | главный запрос | «серия» N (trTitle в lang_lib.js). Слова — как в tr74_shar.py (Носатик, ёлочный шар, честное и смешное зеркало, спинка и ямка ложки).
# tr: первая строка описания — строка lang_lib.js, чтобы trDesc её не задвоил. ja: первая строка — 子供向けアニメ：…（日本語）。
#   id: без строки поиска, без строки о голосе, без хэштегов и без «é». ar — без строки 🐱. Пятый хэштег — тема серии (зеркало). ar, tr, id, hi, ja — шар с ёлки нейтрально, без праздника.
# Где спрятан сюрприз и что в нём — не говорим. Правила — как в репликах: стеклянный шар не кусаем и не бросаем; осколки не трогаем, зовём взрослых; железо на морозе не лижем; с горки — сначала смотрим вниз; горячую кастрюлю не трогаем; на шкаф не лезем.
# Последний вопрос — вопрос серии 75 («Кто свистит на кухне?»), как в конце tr74_shar.py. Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt74_shar.py печатает обе длины и длину первой части).
YT = {
 'en': {'title': "🎄 HUGE NOSE?! | Barsik the Cat | Cartoon for Kids | Episode 74",
        'desc': ("🎄 Ron looks into a Christmas ornament, and there's a puppy with a huge nose in there! “He's stuck! I'll bite it open and let him out!” “Stop, Ron! That's glass!” Why does everything look so funny in an ornament?\n\n"
                 "Pik hid a surprise: solve three shiny clues, and you'll find it! "
                 "The first clue is a little mirror. It's flat and honest: it shows everything just as it is. "
                 "The second clue is under the snow: a spoon! On its back, Ron's nose is big, and in the hollow he's upside down. Ron calls his reflection Nosey, and now Nosey lives in a spoon! "
                 "In the kitchen, the friends find out that light bounces off shiny things, like a ball off a wall. "
                 "Try it at home: ask Mom for a clean spoon, look at the back of it, then turn the hollow side toward you. Who's upside down? "
                 "On the hill, we learn why there are round mirrors on road bends: they help drivers see around the corner. "
                 "And the third clue is the ornament itself: the closer it is, the bigger it looks, and the whole room fits inside! Will the reflection help Ron find the surprise? "
                 "Did you know? A craftsman blows into a long tube, and the hot glass puffs up like a soap bubble. That's how ornaments are made! "
                 "Important: glass ornaments aren't for biting or throwing. If one breaks, we don't touch the pieces, we call a grown-up. We don't lick metal in the frost, we don't touch hot pots, and we don't climb on closets. And before sledding, we check that nobody's down below. "
                 "Riddles in rhyme and the game “Honest mirror or funny mirror?”: a hallway mirror, a spoon, a dark window, a mirror by the road and… a pillow (Ron gets it wrong and does the Nosey dance!). "
                 "And who's whistling in the kitchen?\n\n"
                 "A kind educational cartoon for kids about mirrors and reflections: why a flat mirror shows everything as it is, and why your nose looks huge in an ornament or a spoon.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #mirror #learningforkids")},
 'es': {'title': "🎄 ¿NARIZ GIGANTE?! | Barsik el Gato | Dibujos animados para niños | Episodio 74",
        'desc': ("🎄 Ron mira la bola del árbol de Navidad, ¡y adentro hay un cachorrito con una narizota! «¡Está atrapado! ¡Muerdo la bola y lo saco!» «¡Alto, Ron! ¡Es de vidrio!» ¿Por qué en la bola del árbol todo se ve tan gracioso?\n\n"
                 "Pik escondió una sorpresa: ¡hay que resolver tres pistas brillantes para encontrarla! "
                 "La primera es un espejito: es plano y honesto, muestra todo como es. "
                 "La segunda está bajo la nieve: ¡una cuchara! Por la espalda, la nariz de Ron es grande, y en el hueco él está patas arriba. Ron llama Narizotas a su reflejo, ¡y ahora Narizotas vive en una cuchara! "
                 "En la cocina, los amigos descubren que la luz rebota en lo brillante, como una pelota en la pared. "
                 "Háganlo en casa: pídanle a mamá una cuchara limpia, miren la parte de atrás y luego pongan el hueco hacia ustedes. ¿Quién está patas arriba? "
                 "En la colina aprendemos para qué hay espejos redondos en las curvas: ayudan a los conductores a ver quién viene. "
                 "Y la tercera pista es la propia bola: lo que está más cerca se ve más grande, ¡y cabe todo el cuarto! ¿Ayudará el reflejo a encontrar la sorpresa? "
                 "¿Sabían que un artesano sopla por un tubo largo y el vidrio caliente se infla como una burbuja de jabón? ¡Así se hacen las bolas! "
                 "Importante: las bolas de vidrio no se muerden ni se tiran. Si una se rompe, no tocamos los pedazos y llamamos a un adulto. Con frío no lamemos metal, no tocamos la olla caliente y no nos subimos al armario. Y antes de bajar en trineo, miramos que no haya nadie abajo. "
                 "Adivinanzas con rima y el juego «¿Espejo honesto o gracioso?»: el espejo de la entrada, la cuchara, una ventana oscura, el espejo de la calle y… ¡una almohada! (Ron se equivoca y baila el baile de Narizotas). "
                 "¿Y quién silba en la cocina?\n\n"
                 "Dibujos animados educativos para niños sobre los espejos y los reflejos: por qué el espejo plano muestra todo como es y por qué en una bola o en una cuchara la nariz se ve enorme.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #espejo #niños")},
 'pt': {'title': "🎄 NARIZ GIGANTE?! | Barsik o Gato | Desenho animado infantil | Episódio 74",
        'desc': ("🎄 O Ron olha a bolinha da árvore de Natal, e lá dentro tem um cachorrinho com um narigão! “Ele está preso! Mordo a bolinha e solto ele!” “Para, Ron! É de vidro!” Por que na bolinha da árvore tudo fica tão engraçado?\n\n"
                 "A Pik escondeu uma surpresa: é só resolver três pistas brilhantes para achar! "
                 "A primeira é um espelhinho: ele é plano e honesto, mostra tudo como é. "
                 "A segunda está debaixo da neve: uma colher! Nas costas dela, o nariz do Ron fica grande, e no buraquinho ele fica de ponta-cabeça. O Ron chama o reflexo dele de Narigão, e agora o Narigão mora na colher! "
                 "Na cozinha, os amigos descobrem que a luz quica no que brilha, que nem bola na parede. "
                 "Façam em casa: peçam uma colher limpa para a mamãe, olhem as costas da colher e depois virem o buraquinho para vocês. Quem ficou de ponta-cabeça? "
                 "No morrinho, a gente aprende para que servem os espelhos redondos nas curvas: eles ajudam o motorista a ver quem vem na esquina. "
                 "E a terceira pista é a própria bolinha: quanto mais perto, maior, e a sala inteira cabe nela! Será que o reflexo ajuda o Ron a achar a surpresa? "
                 "Vocês sabiam? Um artesão sopra num canudo comprido, e o vidro quente incha que nem bolha de sabão. É assim que se faz a bolinha! "
                 "Importante: bolinha de vidro não se morde nem se joga. Se quebrar, a gente não toca nos cacos e chama um adulto. No frio a gente não lambe metal, não põe a mão na panela quente e não sobe no armário. E antes de descer de trenó, olha se não tem ninguém lá embaixo. "
                 "Adivinhas com rima e o jogo “Espelho honesto ou engraçado?”: o espelho da entrada, a colher, uma janela escura, o espelho da rua e… o travesseiro (o Ron erra e dança a dança do Narigão!). "
                 "E quem assobia na cozinha?\n\n"
                 "Desenho educativo para crianças sobre espelhos e reflexos: por que o espelho plano mostra tudo como é e por que na bolinha ou na colher o nariz fica enorme.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #espelho")},
 'hi': {'title': "🎄 इतनी बड़ी नाक?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 74",
        'desc': ("🎄 रॉन पेड़ पर लटके चमकीले गोले में झाँकता है, और वहाँ बड़ी-सी नाक वाला पिल्ला है! “वो फँस गया है! गोला काटकर निकालता हूँ!” “रुको, रॉन! ये काँच है!” चमकीले गोले में सब इतना मज़ेदार क्यों दिखता है?\n\n"
                 "पिक ने सरप्राइज़ छिपाया है: तीन चमकीले सुराग सुलझाओ, तो मिल जाएगा! "
                 "पहला सुराग है आईना: वो सपाट और सच्चा है, सब वैसा ही दिखाता है। "
                 "दूसरा सुराग बर्फ़ के नीचे है: एक चम्मच! उसकी पीठ पर रॉन की नाक बड़ी दिखती है, और गड्ढे में रॉन उल्टा हो जाता है। रॉन अपनी तस्वीर को नाकू कहता है, और अब नाकू चम्मच में रहता है! "
                 "रसोई में दोस्तों को पता चलता है कि रोशनी चमकीली चीज़ से उछलती है, जैसे दीवार से गेंद। "
                 "घर पर करके देखो: मम्मी से साफ़ चम्मच माँगो, पहले उसकी पीठ देखो, फिर गड्ढा अपनी तरफ़ करो। कौन उल्टा हो गया? "
                 "पहाड़ी पर हम जानेंगे कि सड़क के मोड़ पर गोल आईना क्यों लगाते हैं: उसमें ड्राइवर को दिखता है कि मोड़ के पीछे कौन आ रहा है। "
                 "और तीसरा सुराग ख़ुद चमकीला गोला है: जो पास, वो बड़ा, और पूरा कमरा उसमें समा जाता है! क्या रॉन को तस्वीर में सरप्राइज़ दिखेगा? "
                 "क्या तुम जानते हो? कारीगर लंबी नली में फूँकता है, और गरम काँच साबुन के बुलबुले-सा फूल जाता है। ऐसे ही गोला बनता है! "
                 "ज़रूरी बात: काँच के गोले को न काटते हैं, न फेंकते हैं। टूट जाए, तो टुकड़े नहीं छूते, बड़ों को बुलाते हैं। ठंड में लोहा नहीं चाटते, गरम पतीला नहीं छूते और अलमारी पर नहीं चढ़ते। और पहाड़ी से फिसलने से पहले देखते हैं, नीचे कोई है तो नहीं। "
                 "तुकबंदी वाली पहेलियाँ और खेल “सच्चा आईना या मज़ेदार?”: दरवाज़े वाला आईना, चम्मच, अँधेरी खिड़की, सड़क वाला आईना और… तकिया (रॉन ग़लती करता है और नाकू वाला नाच नाचता है!)। "
                 "और रसोई में सीटी कौन बजाता है?\n\n"
                 "आईने और उसमें दिखने वाली तस्वीर के बारे में बच्चों का प्यारा शैक्षिक कार्टून: सपाट आईना सब वैसा ही क्यों दिखाता है, और गोले या चम्मच में नाक इतनी बड़ी क्यों दिखती है।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #आईना")},
 'de': {'title': "🎄 RIESENNASE?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 74",
        'desc': ("🎄 Ron schaut in eine Christbaumkugel, und da drin ist ein Welpe mit Riesennase! „Er steckt fest! Ich beiß sie auf und lass ihn raus!“ „Halt, Ron! Das ist Glas!“ Warum sieht in der Baumkugel alles so lustig aus?\n\n"
                 "Pik hat eine Überraschung versteckt: Wer drei glänzende Hinweise löst, findet sie! "
                 "Der erste Hinweis ist ein Spiegel. Er ist flach und ehrlich und zeigt alles, wie es ist. "
                 "Der zweite Hinweis liegt unterm Schnee: ein Löffel! Auf seinem Rücken ist Rons Nase riesig, und in der Kuhle steht Ron auf dem Kopf. Knolli – so nennt Ron sein Spiegelbild – wohnt jetzt im Löffel! "
                 "In der Küche finden die Freunde heraus: Licht prallt an Glänzendem ab, wie ein Ball an der Wand. "
                 "Probiert das zu Hause: Bittet Mama um einen sauberen Löffel, schaut auf seinen Rücken und dreht dann die Kuhle zu euch. Wer steht auf dem Kopf? "
                 "Am Hügel lernen wir, warum in Kurven runde Spiegel hängen: Darin sieht der Fahrer, wer um die Ecke kommt. "
                 "Und der dritte Hinweis ist die Kugel selbst: je näher, desto größer, und das ganze Zimmer passt rein! Hilft das Spiegelbild, die Überraschung zu finden? "
                 "Wusstet ihr das? Ein Glasbläser pustet in ein langes Rohr, und das heiße Glas bläht sich auf wie eine Seifenblase. So entsteht eine Kugel! "
                 "Wichtig: In Glaskugeln beißen wir nicht rein, und wir werfen sie nicht. Geht eine kaputt, fassen wir die Scherben nicht an und holen die Großen. Bei Frost lecken wir kein Metall ab, wir fassen keinen heißen Topf an und klettern nicht auf den Schrank. Und vor dem Rodeln gucken wir, ob unten jemand ist. "
                 "Gereimte Rätsel und das Spiel „Ehrlicher Spiegel oder lustiger?“: der Spiegel im Flur, der Löffel, ein dunkles Fenster, der Spiegel an der Straße und … ein Kissen (Ron irrt sich und tanzt den Knolli-Tanz!). "
                 "Und wer pfeift in der Küche?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Spiegel und Spiegelbilder: warum ein flacher Spiegel alles zeigt, wie es ist, und warum die Nase in einer Kugel oder im Löffel so riesig aussieht.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #spiegel")},
 'fr': {'title': "🎄 NEZ ÉNORME ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 74",
        'desc': ("🎄 Ron regarde dans une boule de Noël, et dedans, il y a un chiot au nez énorme ! « Il est coincé ! Je croque la boule et je le libère ! » « Ron, arrête ! C'est du verre ! » Pourquoi tout est si rigolo dans la boule du sapin ?\n\n"
                 "Pik a caché une surprise : pour la trouver, il faut deviner trois indices brillants ! "
                 "Le premier indice, c'est un petit miroir. Il est plat et honnête : il montre tout comme c'est. "
                 "Le deuxième est sous la neige : une cuillère ! Sur son dos, Ron a un gros nez, et dans le creux, il a la tête en bas. Ron appelle son reflet Nézou, et maintenant, Nézou habite dans une cuillère ! "
                 "Dans la cuisine, les amis découvrent que la lumière rebondit sur ce qui brille, comme une balle sur un mur. "
                 "Essayez chez vous : demandez une cuillère propre à maman, regardez son dos, puis tournez le creux vers vous. Qui a la tête en bas ? "
                 "Sur la colline, on apprend pourquoi il y a des miroirs ronds dans les virages : le conducteur y voit qui arrive. "
                 "Et le troisième indice, c'est la boule : plus c'est près, plus c'est gros, et toute la pièce tient dedans ! Le reflet aidera-t-il Ron à trouver la surprise ? "
                 "Le saviez-vous ? Un artisan souffle dans un long tube, et le verre chaud gonfle comme une bulle de savon. Voilà comment on fait une boule ! "
                 "Important : on ne mord pas les boules en verre, et on ne les lance pas. Si une boule casse, on ne touche pas aux morceaux, on appelle un adulte. On ne lèche pas le métal quand il gèle, on ne touche pas la casserole brûlante, et on ne grimpe pas sur l'armoire. Et avant de descendre en luge, on regarde s'il y a quelqu'un en bas. "
                 "Des devinettes en rimes et le jeu « Miroir honnête, ou rigolo ? » : le miroir de l'entrée, la cuillère, une fenêtre noire, le miroir de la route et… un oreiller (Ron se trompe et danse la danse de Nézou !). "
                 "Et qui siffle dans la cuisine ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les miroirs et les reflets : pourquoi un miroir plat montre tout comme c'est, et pourquoi le nez est énorme dans une boule ou une cuillère.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #miroir")},
 'ar': {'title': "🎄 أنف ضخم؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 74",
        'desc': ("🎄 ينظر رون في الكرة اللامعة على الشجرة، فيرى جروا أنفه ضخم! «إنه عالق! سأعض الكرة وأخرجه!» «لا يا رون! هذا زجاج!» لماذا يبدو كل شيء مضحكا في الكرة اللامعة؟\n\n"
                 "خبأت بيك مفاجأة: حلوا ثلاثة أدلة لامعة وستجدونها! "
                 "الدليل الأول مرآة مسطحة وصادقة، تظهر كل شيء كما هو. "
                 "والدليل الثاني تحت الثلج: إنه ملعقة! على ظهرها يصبح أنف رون كبيرا، وفي حفرتها رون مقلوب. «أبو أنف»، هكذا يسمي رون صورته، يسكن الآن في ملعقة! "
                 "في المطبخ يكتشف الأصدقاء أن الضوء يرتد عن الأشياء اللامعة، مثل الكرة عن الحائط. "
                 "جربوا في البيت: خذوا من أمكم ملعقة نظيفة، انظروا إلى ظهرها، ثم أديروا الحفرة نحوكم. من صار مقلوبا؟ "
                 "وعند التلة نعرف لماذا توضع مرآة مدورة عند منعطف الطريق: فيها يرى السائق القادم خلف الزاوية. "
                 "والدليل الثالث هو الكرة نفسها: الأقرب يبدو أكبر، وهي تتسع للغرفة كلها! هل تساعد الصورة رون على إيجاد المفاجأة؟ "
                 "هل تعلمون؟ ينفخ صانع الزجاج في أنبوب طويل، فينتفخ الزجاج الساخن مثل فقاعة الصابون. هكذا تصنع الكرة! "
                 "مهم: لا نعض الكرة الزجاجية ولا نرميها. وإذا انكسرت لا نلمس القطع، بل ننادي الكبار. لا نلعق الحديد في البرد، ولا نلمس الوعاء الساخن، ولا نتسلق الخزانة. وقبل التزلج ننظر: هل أحد في الأسفل؟ "
                 "ألغاز مسجوعة، ولعبة «مرآة صادقة أم مضحكة؟»: مرآة المدخل، الملعقة، نافذة مظلمة، مرآة الطريق، ووسادة (رون يخطئ فيرقص رقصة أبو أنف!). "
                 "ومن يصفر في المطبخ؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن المرآة والصورة فيها: لماذا تظهر المرآة المسطحة كل شيء كما هو، ولماذا يبدو الأنف ضخما في كرة أو ملعقة، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #المرآة")},
 'ja': {'title': "🎄 はなが、でっかい？！ | ねこのバルシク | 子供向けアニメ | 第74話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🎄 きらきらボールを、のぞいた、ロン。なかに、はなの、でっかい、こいぬが、いる！「ボールを、かじって、だすよ！」「まって、ロン！ガラスだよ！」どうして、きらきらボールの、なかは、こんなに、おもしろいのでしょう？"
                 "ピクが、サプライズを、かくしました。きらきらヒントを、みっつ、あてたら、見つかるよ！"
                 "ひとつめは、かがみ。たいらで、しょうじき。そのまま、うつします。"
                 "ふたつめは、雪の、したの、スプーン！せなかに、うつすと、ロンの、はなは、おおきくて、へこんだ、ほうに、うつすと、さかさま。ロンは、じぶんの、うつった、すがたを、はなまるくんと、よんでいます。"
                 "キッチンで、わかったこと：ひかりは、ぴかぴかの、ものに、あたると、ボールみたいに、はねかえるのです。"
                 "おうちで、やってみてね：ママに、きれいな、スプーンを、かりて、せなかを、見てみよう。つぎに、へこんだ、ほうを、見てね。さかさまに、なったのは、だれ？"
                 "おかの、うえでは、まがりかどの、まるい、かがみの、おはなし。うんてんしゅさんが、見ると、かどの、むこうが、わかるのです。"
                 "みっつめの、ヒントは、きらきらボール。ちかいほど、おおきく、うつって、おへやも、まるごと、はいっちゃう！ロンは、サプライズを、見つけられるかな？"
                 "しってた？しょくにんさんが、ながい、つつを、ふくと、あつい、ガラスが、シャボンだまみたいに、ふくらんで、ボールに、なるのです。"
                 "たいせつな、こと：ガラスの、ボールは、かじらない、なげない。われたら、かけらに、さわらないで、おとなを、よんでね。さむい、そとで、てつを、なめないこと。あつい、おなべに、さわらないこと。タンスに、のぼらないこと。そりの、まえには、したに、だれも、いないか、見ようね。"
                 "なぞなぞと、「しょうじきかがみ？おもしろかがみ？」ゲーム。げんかんの、かがみ、スプーン、よるの、まど、みちの、かがみ、そして…まくら（ロンは、まちがえて、はなまるダンス！）。"
                 "だいどころで、ふえを、ふくのは、だれ？\n\n"
                 "たいらな、かがみは、どうして、そのまま、うつすのか、ボールや、スプーンだと、どうして、はなが、でっかいのかを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #かがみ")},
 'tr': {'title': "🎄 KOCAMAN BURUN?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 74",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🎄 Ron ağaçtaki parlak süs topuna bakıyor, içinde kocaman burunlu bir köpek var! “Sıkışmış, topu ısırıp çıkarayım!” “Dur Ron, o cam!” Süs topunda her şey neden bu kadar komik görünür?\n\n"
                 "Pik bir sürpriz sakladı: üç parlak ipucunu çözen onu bulur! "
                 "İlk ipucu bir ayna: düz ve dürüst, her şeyi olduğu gibi gösterir. "
                 "İkinci ipucu karın altında: bir kaşık! Sırtında Ron'un burnu büyük, çukurunda ise Ron baş aşağı. Ron kendi yansımasına Burnoş diyor, Burnoş artık kaşıkta yaşıyor! "
                 "Mutfakta arkadaşlar öğreniyor: ışık parlak şeylere çarpınca top gibi seker. "
                 "Bunu evde deneyin: annenizden temiz bir kaşık isteyin, önce sırtına bakın, sonra çukur tarafını kendinize çevirin. Kim baş aşağı oldu? "
                 "Tepede virajlara neden yuvarlak ayna asıldığını öğreniyoruz: sürücü köşeden kimin geldiğini görür. "
                 "Üçüncü ipucu ise süs topunun kendisi: yakın olan büyük görünür ve bütün oda içine sığar! Yansıma, Ron'un sürprizi bulmasına yardım edecek mi? "
                 "Biliyor muydunuz? Cam ustası uzun bir boruya üfler, sıcak cam sabun köpüğü gibi şişer. Süs topu işte böyle yapılır! "
                 "Önemli: cam süs topunu ısırmayız, fırlatmayız. Kırılırsa parçalara dokunmayız, büyükleri çağırırız. Soğukta metal yalamayız, sıcak tencereye dokunmayız, dolaba tırmanmayız. Kızakla kaymadan önce aşağıda biri var mı diye bakarız. "
                 "Kafiyeli bilmeceler ve “Dürüst ayna mı, komik ayna mı?” oyunu: girişteki ayna, kaşık, karanlık pencere, yoldaki ayna ve… yastık (Ron yanılıyor ve Burnoş dansı yapıyor!). "
                 "Peki mutfakta kim ıslık çalıyor?\n\n"
                 "Aynalar ve yansımalar hakkında sevimli, eğitici bir çizgi film: düz ayna neden her şeyi olduğu gibi gösterir, süs topunda ve kaşıkta burun neden kocaman görünür.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #ayna")},
 'id': {'title': "🎄 HIDUNG RAKSASA?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 74",
        'desc': ("🎄 Ron melihat ke dalam bola hias yang berkilau di pohon, dan di situ ada anak anjing berhidung raksasa! “Dia terjebak! Bolanya kugigit, biar keluar!” “Stop, Ron! Itu kaca!” Kenapa di bola hias semuanya terlihat lucu?\n\n"
                 "Pik menyembunyikan kejutan: tebak tiga petunjuk berkilau, nanti ketemu! "
                 "Petunjuk pertama adalah cermin. Cermin itu datar dan jujur: semua terlihat apa adanya. "
                 "Petunjuk kedua ada di bawah salju: sendok! Di punggung sendok, hidung Ron jadi besar, dan di cekungannya Ron terbalik. Ron memanggil pantulannya Pak Hidung, dan sekarang Pak Hidung tinggal di sendok! "
                 "Di dapur, mereka menemukan bahwa cahaya memantul dari benda berkilau, seperti bola dari dinding. "
                 "Coba di rumah: minta sendok bersih ke ibu, lihat punggung sendoknya, lalu hadapkan cekungannya ke kalian. Siapa yang terbalik? "
                 "Di bukit, kita belajar kenapa ada cermin bulat di tikungan: sopir bisa melihat siapa yang datang dari balik tikungan. "
                 "Dan petunjuk ketiga adalah bola hias itu sendiri: makin dekat, makin besar, dan satu kamar muat di dalamnya! Apakah pantulan membantu Ron menemukan kejutannya? "
                 "Tahukah kalian? Perajin kaca meniup pipa panjang, dan kaca panasnya menggembung seperti gelembung sabun. Begitulah bola hias dibuat! "
                 "Penting: bola kaca jangan digigit dan jangan dilempar. Kalau pecah, jangan sentuh pecahannya, panggil orang dewasa. Waktu dingin, besi jangan dijilat. Panci panas jangan dipegang, dan jangan panjat lemari. Sebelum meluncur, lihat dulu ada orang di bawah atau tidak. "
                 "Teka-teki berima dan permainan “Cermin jujur atau cermin lucu?”: cermin di dekat pintu, sendok, jendela gelap, cermin di jalan, dan… bantal (Ron salah dan harus menari tari Pak Hidung!). "
                 "Lalu siapa yang bersiul di dapur?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang cermin dan pantulan: kenapa cermin datar jujur, dan kenapa hidung terlihat raksasa di bola hias atau di sendok.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| первая часть', len(h), h, '| описание', len(v['desc']))
