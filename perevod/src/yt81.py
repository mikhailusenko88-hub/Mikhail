# Названия и описания серии 81 (до 20.12 — 74) «Где Новый год наступает раньше?!» на 10 языках для YouTube (16.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🎄 ГДЕ НОВЫЙ ГОД РАНЬШЕ?! Новый год идёт по Земле | Кот Барсик | Новая серия 81».
# Вид — как yt73.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Первая часть названия до « | » — на свиток обложки одной строкой, поэтому короче вопроса из tr74.py (≤ 31 знака).
# Праздничное слово — в самой загадке: New Year / Año Nuevo / Ano Novo / नया साल / Neujahr (и «Silvester mit Barsik») / Nouvel An / رأس السنة / お正月 / Yılbaşı / Tahun Baru.
#   trTitle (studio_js/lang_lib.js) не трогает название, если в нём слово в слово есть главный запрос — запрос не менять (en — «New Year Cartoon for Kids»: «Cartoon for Kids» внутри).
# Первая строка описания — новогодний запрос; tr и ja — сначала строка lang_lib.js (TR_CFG). id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# «У нас» в описании — «у Барсика»; страну называем только там, где «в России первые — Камчатка и Чукотка». Последний вопрос — следующая серия («Почему в ёлочном шарике всё кривое?»), как в конце tr74.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt74.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "🎄 WHERE IS NEW YEAR FIRST?! | Barsik the Cat | New Year Cartoon for Kids | Episode 81",
        'desc': ("New Year cartoon for kids\n\n"
                 "🎄 Grandma calls Topa from Kazakhstan: New Year gets to her before it gets to the friends! So where does New Year come first? And why?\n\n"
                 "Three guesses: where there are more fir trees (Ron), where the biggest clock is (Topa), where the sun rises first (Filya). "
                 "But fir trees don't wear watches, and Grandma's clock is small! So Pik draws the Earth and the sun, and the friends test it: the flashlight is the sun, the ball is the Earth. "
                 "The Earth is round, and it spins like a top: where the sun shines, it's day, and on the other side, it's night. One turn takes a whole day and night. "
                 "The sun comes to Grandma earlier, so her midnight is earlier, too: when it's midnight in Kazakhstan, it's only ten in the evening at Barsik's. Filya guessed right! "
                 "Little islands far away in the ocean welcome New Year first. In Russia, Kamchatka and Chukotka are first: when it's midnight there, Ron is still eating his soup at three in the afternoon. New Year rolls across the Earth like a wave! "
                 "Then the friends have tea with pie, decorate the tree, practice the countdown — five, four, three, two, one! — and make wishes. "
                 "Good rules: party poppers and sparklers only with grown-ups, going out at night only with Mom or Dad, and staying up till midnight only if they say yes. "
                 "Riddles and the game “Where is it earlier?”: morning, evening and New Year — at Grandma's or here? "
                 "And how do people celebrate New Year in different countries?\n\n"
                 "A kind New Year cartoon for kids about the Earth, the sun, day and night, and time around the world.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #newyear #learningforkids")},
 'es': {'title': "🎄 ¿DÓNDE EMPIEZA EL AÑO NUEVO?! | Barsik el Gato | Dibujos animados para niños | Episodio 81",
        'desc': ("Dibujos animados de Año Nuevo para niños\n\n"
                 "🎄 La abuelita llama a Topa desde Kazajistán: ¡su Año Nuevo llega antes! ¿Dónde llega primero el Año Nuevo? ¿Y por qué?\n\n"
                 "Tres ideas: donde hay más pinos (Ron), donde está el reloj más grande (Topa), donde el sol sale primero (Filya). "
                 "¡Pero los pinos no usan reloj, y el de la abuelita es chiquito! Entonces Pik dibuja la Tierra y el sol, y los amigos hacen la prueba: la linterna es el sol, y la pelota, la Tierra. "
                 "La Tierra es redonda y gira como un trompo: donde da el sol es de día, y del otro lado, de noche. Una vuelta dura un día y una noche. "
                 "A la abuelita el sol le llega antes, y la medianoche también: cuando en Kazajistán es medianoche, en casa de Barsik apenas son las diez de la noche. ¡Filya adivinó! "
                 "Los primeros en celebrar son unas islitas lejanas en el océano. En Rusia, Kamchatka y Chukotka: allá es medianoche, y Ron todavía toma la sopa a las tres de la tarde. ¡El Año Nuevo recorre la Tierra como una ola! "
                 "Después, los amigos toman té con pastel, adornan el arbolito, practican la cuenta regresiva —¡cinco, cuatro, tres, dos, uno!— y piden deseos. "
                 "Buenas reglas: petardos y bengalas, solo con adultos; salir de noche, solo con mamá o papá; y quedarse despiertos hasta medianoche, solo con permiso. "
                 "Adivinanzas y el juego «¿Dónde es antes?»: la mañana, la noche y el Año Nuevo, ¿con la abuelita o aquí? "
                 "¿Y cómo celebran el Año Nuevo en otros países?\n\n"
                 "Dibujos animados de Año Nuevo para niños sobre la Tierra, el sol, el día y la noche, y la hora en el mundo.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #añonuevo #niños")},
 'pt': {'title': "🎄 ONDE O ANO NOVO CHEGA ANTES?! | Barsik o Gato | Desenho animado infantil | Episódio 81",
        'desc': ("Desenho animado de Ano Novo\n\n"
                 "🎄 A vovó liga do Cazaquistão para o Topa: o Ano Novo dela chega antes! Onde o Ano Novo chega primeiro? E por quê?\n\n"
                 "Três palpites: onde tem mais pinheiros (Ron), onde tem o maior relógio (Topa), onde o sol nasce primeiro (Filya). "
                 "Mas pinheiro não usa relógio, e o da vovó é pequenininho! Então a Pik desenha a Terra e o sol, e os amigos fazem o teste: a lanterna é o sol, e a bola é a Terra. "
                 "A Terra é redonda e gira que nem um pião: onde o sol bate é dia, e do outro lado é noite. Uma volta leva um dia e uma noite. "
                 "O sol chega antes para a vovó, e a meia-noite também: quando é meia-noite no Cazaquistão, na casa do Barsik ainda são dez da noite. O Filya acertou! "
                 "Os primeiros a festejar são umas ilhazinhas bem longe, no oceano. Na Rússia, Kamchatka e Chukotka: lá é meia-noite, e o Ron ainda toma sopa às três da tarde. O Ano Novo passa pela Terra que nem uma onda! "
                 "Depois, os amigos tomam chá com torta, enfeitam a árvore, treinam a contagem regressiva — cinco, quatro, três, dois, um! — e fazem pedidos. "
                 "Boas regras: bombinhas e estrelinhas de fogo, só com adultos; sair à noite, só com a mamãe ou o papai; e ficar acordado até meia-noite, só se eles deixarem. "
                 "Adivinhas e o jogo “Onde é antes?”: a manhã, a noite e o Ano Novo — na casa da vovó ou aqui? "
                 "E como comemoram o Ano Novo em outros países?\n\n"
                 "Desenho de Ano Novo para crianças sobre a Terra, o sol, o dia e a noite, e as horas pelo mundo.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #anonovo")},
 'hi': {'title': "🎄 नया साल पहले कहाँ आता है?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 81",
        'desc': ("नए साल का कार्टून बच्चों के लिए\n\n"
                 "🎄 कज़ाख़स्तान से टोपा की दादी का फ़ोन आता है: उनका नया साल पहले आएगा! तो नया साल सबसे पहले कहाँ आता है? और क्यों?\n\n"
                 "तीन अंदाज़े: जहाँ ज़्यादा देवदार हैं (रॉन), जहाँ सबसे बड़ी घड़ी है (टोपा), जहाँ सूरज पहले निकलता है (फ़िल्या)। "
                 "पर देवदार घड़ी नहीं पहनते, और दादी की घड़ी तो छोटी-सी है! तो पिक धरती और सूरज बनाती है, और दोस्त ख़ुद जाँचते हैं: टॉर्च है सूरज, और गेंद है धरती। "
                 "धरती गोल है और लट्टू जैसी घूमती है: जहाँ सूरज, वहाँ दिन, और दूसरी तरफ़ रात। एक चक्कर में पूरा दिन और पूरी रात लगती है। "
                 "सूरज दादी के पास पहले आता है, इसलिए आधी रात भी पहले होती है: जब कज़ाख़स्तान में आधी रात, तब बार्सिक के घर रात के दस ही बजते हैं। फ़िल्या ने सही बताया! "
                 "सबसे पहले नया साल दूर महासागर के छोटे-छोटे टापू मनाते हैं। रूस में सबसे पहले कामचटका और चुकोटका: वहाँ आधी रात है, और रॉन दिन के तीन बजे अभी सूप पी रहा है। नया साल धरती पर लहर की तरह चलता है! "
                 "फिर दोस्त पाई के साथ चाय पीते हैं, पेड़ सजाते हैं, उल्टी गिनती का अभ्यास करते हैं — पाँच, चार, तीन, दो, एक! — और अपनी-अपनी इच्छा बताते हैं। "
                 "अच्छी आदतें: पटाख़े और फुलझड़ियाँ सिर्फ़ बड़ों के साथ; रात को बाहर सिर्फ़ मम्मी या पापा के साथ; और आधी रात तक तभी जागते हैं, जब इजाज़त मिले। "
                 "पहेलियाँ और खेल “पहले कहाँ?”: सुबह, शाम और नया साल — दादी के यहाँ या हमारे यहाँ? "
                 "और अलग-अलग देशों में नया साल कैसे मनाते हैं?\n\n"
                 "धरती, सूरज, दिन-रात और दुनिया भर के समय के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #नयासाल")},
 'de': {'title': "🎄 WO IST ZUERST NEUJAHR?! | Silvester mit Barsik | Zeichentrickfilme für Kinder | Folge 81",
        'desc': ("Silvester-Zeichentrick für Kinder\n\n"
                 "🎄 Oma ruft Topa aus Kasachstan an: Bei ihr kommt das neue Jahr früher! Wo kommt das neue Jahr zuerst an? Und warum?\n\n"
                 "Drei Ideen: wo mehr Tannen stehen (Ron), wo die größte Uhr ist (Topa), wo die Sonne zuerst aufgeht (Filya). "
                 "Aber Tannen tragen keine Uhr, und Omas Uhr ist ganz klein! Also malt Pik die Erde und die Sonne, und die Freunde probieren es aus: Die Taschenlampe ist die Sonne, der Ball ist die Erde. "
                 "Die Erde ist rund und dreht sich wie ein Kreisel: Wo die Sonne hinscheint, ist Tag, auf der anderen Seite ist Nacht. Eine Runde dauert einen Tag und eine Nacht. "
                 "Zu Oma kommt die Sonne früher, und Mitternacht auch: Wenn in Kasachstan Mitternacht ist, ist es bei Barsik erst zehn Uhr abends. Filya hatte recht! "
                 "Zuerst feiern kleine Inseln weit im Ozean. In Russland sind Kamtschatka und Tschukotka die Ersten: Dort ist Mitternacht, und Ron isst um drei Uhr nachmittags noch seine Suppe. Das neue Jahr läuft wie eine Welle um die Erde! "
                 "Dann gibt es Tee und Kuchen, die Freunde schmücken den Baum, üben den Countdown – fünf, vier, drei, zwei, eins! – und wünschen sich etwas. "
                 "Gute Regeln: Knallbonbons und Wunderkerzen nur mit Erwachsenen; nachts rausgehen nur mit Mama oder Papa; und bis Mitternacht aufbleiben nur, wenn man darf. "
                 "Rätsel und das Spiel „Wo ist es früher?“: Morgen, Abend und Neujahr – bei Oma oder bei uns? "
                 "Und wie feiert man Neujahr in anderen Ländern?\n\n"
                 "Ein lieber Silvester-Zeichentrick für Kinder über die Erde, die Sonne, Tag und Nacht und die Uhrzeit in aller Welt.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #silvester #neujahr")},
 'fr': {'title': "🎄 NOUVEL AN : OÙ EN PREMIER ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 81",
        'desc': ("Dessin animé du Nouvel An pour enfants\n\n"
                 "🎄 Mamie appelle Topa du Kazakhstan : son Nouvel An arrive plus tôt ! Où le Nouvel An arrive-t-il en premier ? Et pourquoi ?\n\n"
                 "Trois idées : là où il y a plus de sapins (Ron), là où il y a la plus grande horloge (Topa), là où le soleil se lève en premier (Filya). "
                 "Mais un sapin n'a pas de montre, et l'horloge de mamie est toute petite ! Alors, Pik dessine la Terre et le soleil, et les amis font le test : la lampe de poche, c'est le soleil, et la balle, c'est la Terre. "
                 "La Terre est ronde et tourne comme une toupie : côté soleil, c'est le jour, et de l'autre côté, c'est la nuit. Un tour dure un jour et une nuit. "
                 "Le soleil arrive d'abord chez mamie, et minuit aussi : quand il est minuit au Kazakhstan, il n'est que dix heures du soir chez Barsik. Filya a deviné ! "
                 "Les premières à faire la fête, ce sont des petites îles, loin dans l'océan. En Russie, ce sont le Kamtchatka et la Tchoukotka : là-bas, il est minuit, et Ron mange encore sa soupe à trois heures de l'après-midi. Le Nouvel An fait le tour de la Terre comme une vague ! "
                 "Ensuite, les amis boivent du thé avec du gâteau, décorent le sapin, répètent le compte à rebours (cinq, quatre, trois, deux, un !) et font des vœux. "
                 "Les bonnes règles : pétards et cierges magiques, seulement avec les adultes ; la nuit, on sort seulement avec maman ou papa ; et on veille jusqu'à minuit seulement si on a la permission. "
                 "Des devinettes et le jeu « Où est-ce plus tôt ? » : le matin, le soir et le Nouvel An, chez mamie ou ici ? "
                 "Et comment fête-t-on le Nouvel An dans d'autres pays ?\n\n"
                 "Un dessin animé du Nouvel An tout doux pour enfants sur la Terre, le soleil, le jour et la nuit, et l'heure dans le monde.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #nouvelan")},
 'ar': {'title': "🎄 أين يأتي رأس السنة أولا؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 81",
        'desc': ("كرتون رأس السنة للأطفال\n\n"
                 "🎄 تتصل الجدة بتوبا من كازاخستان: رأس السنة يصلها قبلهم! أين يأتي رأس السنة أولا؟ ولماذا؟\n\n"
                 "ثلاث أفكار: حيث تكثر أشجار الصنوبر (رون)، حيث توجد أكبر ساعة (توبا)، حيث تشرق الشمس أولا (فيليا). "
                 "لكن الصنوبر لا يلبس ساعة، وساعة الجدة صغيرة! فترسم بيك الأرض والشمس، ويجرب الأصدقاء بأنفسهم: المصباح شمس، والكرة أرض. "
                 "الأرض مستديرة وتدور كالدوامة: أمام الشمس نهار، وخلفها ليل، والدورة الواحدة يوم كامل. "
                 "تصل الشمس إلى الجدة أولا، ومنتصف الليل أيضا: حين ينتصف الليل في كازاخستان، تكون الساعة عند بارسيك العاشرة مساء. لقد أصاب فيليا! "
                 "أول من يحتفل جزر صغيرة بعيدة في المحيط، وفي روسيا أولا كامتشاتكا وتشوكوتكا: هناك منتصف الليل، ورون ما زال يأكل الحساء في الثالثة عصرا. رأس السنة يمر على الأرض كالموجة! "
                 "ثم يشرب الأصدقاء الشاي مع الفطيرة، ويزينون الشجرة، ويتدربون على العد التنازلي، ويتمنى كل واحد أمنية. "
                 "عادات جميلة: المفرقعات مع الكبار فقط، ولا نخرج ليلا إلا مع ماما أو بابا، ولا نسهر حتى منتصف الليل إلا إذا سمحوا لنا. "
                 "ألغاز ولعبة «أين أولا؟»: الصباح والمساء ورأس السنة، عند الجدة أم عندنا؟ "
                 "وكيف يحتفلون برأس السنة في البلدان الأخرى؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الأرض والشمس والليل والنهار والوقت حول العالم، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #رأس_السنة")},
 'ja': {'title': "🎄 お正月が、さきに、くるのは、どこ？！ | ねこのバルシク | 子供向けアニメ | 第81話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "お正月の子供向けアニメ\n\n"
                 "🎄 カザフスタンの、おばあちゃんから、トパに、でんわ。おばあちゃんの、ところは、お正月が、さきに、くるんだって！お正月が、さきに、くるのは、どこ？どうして？"
                 "考えは三つ：もみの木が、おおいところ（ロン）、いちばん、おおきな、とけいの、ところ（トパ）、おひさまが、さきに、のぼる、ところ（フィーリャ）。"
                 "でも、もみの木は、とけいを、しないし、おばあちゃんの、とけいは、ちいさいのです！そこで、ピクが、ちきゅうと、おひさまの、えを、かいて、みんなで、じっけん。ライトが、おひさま、ボールが、ちきゅうです。"
                 "ちきゅうは、まるくて、こまみたいに、まわっています。おひさまの、ほうは、ひる、はんたいがわは、よる。ひとまわりで、まるいちにち。"
                 "おばあちゃんには、おひさまが、さきに、くるから、まよなかも、さき。カザフスタンが、まよなかのとき、バルシクの、うちは、まだ、よるの、10時。フィーリャの考えが、あたり！"
                 "いちばん、さいしょに、お正月が、くるのは、とおい、うみの、ちいさな、しま。ロシアでは、カムチャツカと、チュコトカ。むこうが、まよなかのとき、ロンは、ごごの、3時で、まだ、スープを、たべています。お正月は、なみみたいに、ちきゅうを、まわるんだね！"
                 "それから、みんなで、おちゃと、パイ。もみの木を、かざって、カウントダウンの、れんしゅう。ご、よん、さん、に、いち！ねがいごとも、しましたよ。"
                 "やくそく：クラッカーと、はなびは、おとなと、いっしょに。よるの、おさんぽは、パパか、ママと。まよなかまで、おきてるのは、いいよって、いわれたときだけ。"
                 "なぞなぞと、「どっちが、さき？」ゲーム。あさ、ゆうがた、お正月が、さきに、くるのは、おばあちゃんの、ところ？ここ？"
                 "では、いろんな、くにでは、お正月を、どうやって、おいわいするのでしょう？\n\n"
                 "ちきゅうと、おひさま、ひると、よる、せかいの、じかんについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #お正月")},
 'tr': {'title': "🎄 YILBAŞI ÖNCE NEREYE GELİR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 81",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Çocuklar için yılbaşı çizgi filmi\n\n"
                 "🎄 Topa'yı Kazakistan'dan ninesi arıyor: yeni yıl ona daha önce gelecekmiş! Yeni yıl önce nereye gelir? Neden?\n\n"
                 "Üç tahmin: çamı çok olan yere (Ron), en büyük saatin olduğu yere (Topa), güneşin önce doğduğu yere (Filya). "
                 "Ama çam ağacı saat takmaz, ninenin saati de küçücük! Pik Dünya'yı ve güneşi çiziyor, arkadaşlar da kendileri deniyor: fener güneş, top da Dünya. "
                 "Dünya yuvarlaktır ve topaç gibi döner: güneşli yanı gündüz, öbür yanı gece. Bir dönüşü tam bir gün bir gece sürer. "
                 "Güneş nineye önce gelir, gece yarısı da: Kazakistan'da gece yarısıyken Barsik'in evinde saat daha akşam on. Filya doğru bildi! "
                 "Yeni yılı ilk kutlayanlar uzak okyanustaki küçük adalar. Rusya'da ise ilk Kamçatka ve Çukotka: orada gece yarısıyken Ron öğleden sonra üçte daha çorba içiyor. Yeni yıl Dünya'da dalga gibi ilerliyor! "
                 "Sonra arkadaşlar börekle çay içiyor, ağacı süslüyor, geri sayım provası yapıyor (beş, dört, üç, iki, bir!) ve dilek tutuyor. "
                 "Güzel kurallar: konfeti ve maytap sadece büyüklerle; gece dışarı sadece anneyle ya da babayla; gece yarısını da ancak izin verilirse bekleriz. "
                 "Bilmeceler ve “Önce nerede?” oyunu: sabah, akşam ve yeni yıl önce ninede mi, bizde mi? "
                 "Peki başka ülkelerde yılbaşı nasıl kutlanır?\n\n"
                 "Dünya, güneş, gece ile gündüz ve dünyadaki saatler hakkında sevimli, eğitici bir yılbaşı çizgi filmi.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #yılbaşı")},
 'id': {'title': "🎄 DI MANA TAHUN BARU LEBIH DULU?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 81",
        'desc': ("Kartun Tahun Baru untuk anak\n\n"
                 "🎄 Nenek menelepon Topa dari Kazakhstan: Tahun Baru datang ke sana lebih dulu! Di mana Tahun Baru datang lebih dulu? Kenapa?\n\n"
                 "Tiga tebakan: tempat yang banyak cemara (Ron), tempat jam paling besar (Topa), tempat matahari terbit lebih dulu (Filya). "
                 "Tapi cemara tidak pakai jam, dan jam nenek kecil! Jadi Pik menggambar Bumi dan matahari, lalu mereka mencoba sendiri: senter jadi matahari, bola jadi Bumi. "
                 "Bumi bulat dan berputar seperti gasing: yang kena matahari, siang; sisi lainnya, malam. Satu putaran lamanya sehari semalam. "
                 "Matahari datang ke nenek lebih dulu, tengah malam juga: waktu di Kazakhstan tengah malam, di rumah Barsik baru jam sepuluh malam. Tebakan Filya betul! "
                 "Yang pertama merayakan adalah pulau-pulau kecil di samudra yang jauh. Di Rusia, yang pertama Kamchatka dan Chukotka: di sana tengah malam, Ron masih makan sup jam tiga sore. Tahun Baru berjalan di Bumi seperti ombak! "
                 "Lalu mereka minum teh dengan kue, menghias pohon, latihan hitung mundur — lima, empat, tiga, dua, satu! — dan membuat harapan. "
                 "Kebiasaan baik: petasan dan kembang api hanya bersama orang dewasa; keluar malam hanya bersama ayah atau ibu; begadang sampai tengah malam hanya kalau diizinkan. "
                 "Teka-teki dan permainan “Di mana lebih dulu?”: pagi, sore, dan Tahun Baru — di rumah nenek atau di sini? "
                 "Dan kenapa di bola pohon semuanya bengkok?\n\n"
                 "Kartun edukasi Tahun Baru yang ramah untuk anak-anak tentang Bumi, matahari, siang dan malam, dan waktu di seluruh dunia.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
