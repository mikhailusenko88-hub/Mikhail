# Названия и описания серии 51 «Почему ночью на снегу светло?!» на 10 языках для YouTube (07.12.2026). В perevod/<сборка>.json → ключ "yt".
# Вид — как yt50.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 50: Why is it bright on the snow at night? / ¿Por qué de noche hay luz en la nieve? / …
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish, «… eğitici çocuk çizgi filmleri (Türkçe).»), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder» (так в lang_lib.js с 05.12, trTitle оставит как есть).
# id: как yt.id в 50 — без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …».
# Слова — как в tr51.py: фонарик = flashlight / linterna / lanterna / टॉर्च / Taschenlampe / lampe de poche / مصباح / ライト / fener / sénter;
#   зеркальце = mirror / espejito / espelhinho / शीशा / Spiegel / miroir / مرآة / かがみ / ayna / cermin; льдинка = piece of ice / trocito de hielo / pedacinho de gelo / बर्फ़ का टुकड़ा /
#   Eisstückchen / glaçon / قطعة جليد / 小さなこおり / minik buz / es kecil; «отдаёт / прячет свет» = gives light back / hides it, devuelve / esconde la luz, devolve / esconde a luz,
#   रोशनी लौटाता / छिपाता, gibt Licht zurück / versteckt es, renvoie / cache la lumière, يعيد / يخفي الضوء, ひかりをかえす / かくす, ışık verir / saklar, memantulkan / menyimpan cahaya;
#   светоотражатель = reflector / reflectante / refletor / रिफ़्लेक्टर / Reflektor / bande réfléchissante / شريط عاكس / はんしゃざい / reflektör / reflektor; полярная ночь = polar night / noche polar /
#   noite polar / ध्रुवीय रात / Polarnacht / nuit polaire / الليل القطبي / ずっと夜がつづく「極夜」/ kutup gecesi / malam kutub; лупа — как в yt50 (magnifying glass / lupa / … / kaca pembesar).
#   Солнечный зайчик — «sun bunny» и т. п. (как в репликах). В описаниях (не в репликах) фр. фонарик — «lampe de poche», id — «senter» без «é» (знак нужен только голосу).
# Названия ≤ 100 знаков по len() (= [...s].length в lang_lib.js) и в UTF-16 (python3 yt51.py печатает обе длины; 🌙 в UTF-16 — 2 знака).
#   Полный вопрос не влез: es → «¿POR QUÉ BRILLA LA NIEVE DE NOCHE?!» (с «DE NOCHE HAY LUZ EN LA NIEVE» — 102, в UTF-16 103), de → «WARUM IST SCHNEE NACHTS HELL?!» (с «ES NACHTS AUF DEM SCHNEE» — 104, в UTF-16 105),
#   hi → «रात में बर्फ़ उजली क्यों?!» (с «बर्फ़ पर उजाला क्यों» — 101, в UTF-16 102). В описаниях вопрос полный, как в конце 50.
YT = {
 'en': {'title': "🌙 WHY IS IT BRIGHT ON THE SNOW AT NIGHT?! | Barsik the Cat | Cartoon for Kids | Episode 51",
        'desc': ("🌙 It's night and the sky is dark — but on the snow we can see everything! Ron looks for his flashlight, but he doesn't even need it. Why is it bright on the snow at night?\n\n"
                 "Three guesses: the snow glows by itself, like a flashlight (Ron); it's the moon shining, like a big lamp (Topa); the snow is like a little mirror (Filya). "
                 "At home the snowball doesn't glow: under the magnifying glass there are only tiny pieces of ice, not a single light bulb — and then the snowball melts. "
                 "The moon doesn't burn by itself: the sun shines on it from the other side of the Earth, and the moon, like a mirror, gives the light back to us. "
                 "Ron shines his flashlight on a little mirror — and a bright “sun bunny” jumps onto the wall. Every tiny piece of ice in the snow is a tiny mirror: "
                 "white snow gives back almost all the light, and dark ground hides it. At night we can see Filya better than Topa; the flashlight on a snowdrift lights up everything around, "
                 "but on Topa's fur coat there's only a little spot. Cats see best of all at night. Pik draws the path of light: sun → moon → snow → eyes. "
                 "In the city, light bounces between the snow and the clouds like a ball — that's why the night sky is bright there. Under a full moon you can even see shadows on the snow, "
                 "and far up north, during the polar night, the snow and the moon help. The game “Gives light back or hides it?” and a tip: ask mom to sew a reflector on your jacket — "
                 "then you're easy to see on the road. And why won't the snowball stick together?\n\n"
                 "A kind educational cartoon for kids about winter, the moon and light.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #moon #learningforkids")},
 'es': {'title': "🌙 ¿POR QUÉ BRILLA LA NIEVE DE NOCHE?! | Barsik el Gato | Dibujos animados para niños | Episodio 51",
        'desc': ("🌙 Es de noche y el cielo está oscuro… ¡pero en la nieve se ve todo! Ron busca su linterna, pero no le hace falta. ¿Por qué de noche hay luz en la nieve?\n\n"
                 "Tres ideas: la nieve brilla sola, como una linterna (Ron); es la luna, que alumbra como una gran lámpara (Topa); la nieve es como un espejito (Filya). "
                 "En casa, la bola de nieve no brilla: con la lupa solo se ven trocitos de hielo, ni una bombilla… y luego la bola se derrite. "
                 "La luna no se enciende sola: el sol la ilumina desde el otro lado de la Tierra, y la luna, como un espejo, nos devuelve la luz. "
                 "Ron alumbra un espejito con su linterna, y en la pared aparece un «conejito de sol». Cada trocito de hielo de la nieve es un espejito diminuto: "
                 "la nieve blanca devuelve casi toda la luz, y la tierra oscura la esconde. De noche, Filya se ve mejor que Topa; la linterna sobre un montón de nieve ilumina todo alrededor, "
                 "pero sobre el abrigo de Topa solo deja una manchita. Los gatos son los que mejor ven de noche. Pik dibuja el camino de la luz: sol → luna → nieve → ojos. "
                 "En la ciudad, la luz rebota entre la nieve y las nubes como una pelota: por eso el cielo de noche es claro. Con luna llena, en la nieve se ven hasta las sombras, "
                 "y en el lejano norte, durante la noche polar, ayudan la nieve y la luna. El juego «¿Devuelve la luz o la esconde?» y un consejo: pídanle a mamá que les cosa un reflectante "
                 "en la chaqueta, ¡así los ven bien en la calle! ¿Y por qué la nieve no se pega?\n\n"
                 "Dibujos animados educativos para niños sobre el invierno, la luna y la luz.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "🌙 POR QUE À NOITE A NEVE FICA CLARA?! | Barsik o Gato | Desenho animado infantil | Episódio 51",
        'desc': ("🌙 É noite e o céu está escuro — mas na neve dá pra ver tudo! O Ron procura a lanterna, mas nem precisa dela. Por que à noite a neve fica clara?\n\n"
                 "Três palpites: a neve brilha sozinha, igual a uma lanterna (Ron); é a lua que brilha, como uma lâmpada grandona (Topa); a neve é como um espelhinho (Filya). "
                 "Em casa, a bola de neve não brilha: na lupa só tem pedacinhos de gelo, nenhuma lampadinha — e depois a bola derrete. "
                 "A lua não acende sozinha: o sol brilha nela do outro lado da Terra, e a lua, como um espelho, devolve a luz pra gente. "
                 "O Ron ilumina um espelhinho com a lanterna, e aparece um “coelhinho de sol” na parede. Cada pedacinho de gelo na neve é um espelhinho minúsculo: "
                 "a neve branca devolve quase toda a luz, e a terra escura esconde. À noite, o Filya aparece mais que o Topa; a lanterna num montinho de neve clareia tudo em volta, "
                 "mas no casaco do Topa fica só uma manchinha. Os gatos são os que enxergam melhor à noite. O Pik desenha o caminho da luz: sol → lua → neve → olhos. "
                 "Na cidade, a luz pula entre a neve e as nuvens como uma bola — por isso o céu fica claro à noite. Na lua cheia, dá pra ver até sombras na neve, "
                 "e lá no norte, na noite polar, a neve e a lua ajudam. Brincadeira “devolve a luz ou esconde?” e uma dica: peçam pra mamãe costurar um refletor na jaqueta — "
                 "assim todo mundo vê vocês na rua! E por que a neve não gruda?\n\n"
                 "Desenho educativo para crianças sobre o inverno, a lua e a luz.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "🌙 रात में बर्फ़ उजली क्यों?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 51",
        'desc': ("🌙 रात है, आसमान अँधेरा है — पर बर्फ़ पर सब दिख रहा है! रॉन अपनी टॉर्च ढूँढता है, पर उसकी ज़रूरत ही नहीं। रात में बर्फ़ पर उजाला क्यों होता है?\n\n"
                 "तीन अंदाज़े: बर्फ़ खुद चमकती है, टॉर्च जैसी (रॉन); चाँद चमक रहा है, बड़े लैंप जैसा (टोपा); बर्फ़ शीशे जैसी है (फ़िल्या)। "
                 "घर में स्नोबॉल नहीं चमकता: लेंस से देखो तो अंदर बस बर्फ़ के नन्हे टुकड़े हैं, एक भी बल्ब नहीं — और फिर स्नोबॉल पिघल जाता है। "
                 "चाँद खुद नहीं जलता: धरती की दूसरी तरफ़ से सूरज उस पर चमकता है, और चाँद शीशे की तरह रोशनी हमें लौटाता है। "
                 "रॉन टॉर्च से शीशे पर रोशनी डालता है — और दीवार पर “धूप वाला ख़रगोश” उछल आता है। बर्फ़ का हर नन्हा टुकड़ा छोटा सा शीशा है: "
                 "सफ़ेद बर्फ़ लगभग सारी रोशनी लौटाती है, और काली ज़मीन उसे छिपाती है। रात में फ़िल्या टोपा से ज़्यादा दिखता है; बर्फ़ के ढेर पर टॉर्च से चारों ओर उजाला हो जाता है, "
                 "पर टोपा के कोट पर बस छोटा सा धब्बा। बिल्लियाँ रात में सबसे अच्छा देखती हैं। पिक रोशनी का रास्ता बनाता है: सूरज → चाँद → बर्फ़ → आँखें। "
                 "शहर में रोशनी गेंद की तरह बर्फ़ और बादलों के बीच उछलती है — इसलिए रात का आसमान उजला होता है। पूरे चाँद में बर्फ़ पर परछाइयाँ भी दिखती हैं, "
                 "और दूर उत्तर में ध्रुवीय रात में बर्फ़ और चाँद मदद करते हैं। खेल “रोशनी लौटाता है या छिपाता है?” और सलाह: मम्मी से जैकेट पर रिफ़्लेक्टर सिलवाओ — "
                 "तब सड़क पर तुम अच्छे से दिखोगे। और स्नोबॉल क्यों नहीं बनता?\n\n"
                 "सर्दी, चाँद और रोशनी के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "🌙 WARUM IST SCHNEE NACHTS HELL?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 51",
        'desc': ("🌙 Es ist Nacht, der Himmel ist dunkel – aber auf dem Schnee sieht man alles! Ron sucht seine Taschenlampe, dabei braucht er sie gar nicht. Warum ist es nachts auf dem Schnee hell?\n\n"
                 "Drei Ideen: Der Schnee leuchtet von selbst wie eine Taschenlampe (Ron); der Mond leuchtet wie eine große Lampe (Topa); der Schnee ist wie ein kleiner Spiegel (Filya). "
                 "Zu Hause leuchtet der Schneeball nicht: Unter der Lupe sieht man nur kleine Eisstückchen, keine einzige Glühbirne – und dann schmilzt der Schneeball. "
                 "Der Mond leuchtet nicht selbst: Die Sonne scheint von der anderen Seite der Erde auf ihn, und der Mond gibt uns das Licht wie ein Spiegel zurück. "
                 "Ron leuchtet mit der Taschenlampe auf einen Spiegel – und an der Wand hüpft ein helles „Sonnenhäschen“. Jedes Eisstückchen im Schnee ist ein winziger Spiegel: "
                 "Weißer Schnee gibt fast das ganze Licht zurück, dunkle Erde versteckt es. Nachts sieht man Filya besser als Topa; die Taschenlampe auf dem Schneehaufen macht alles ringsum hell, "
                 "auf Topas Pelz bleibt nur ein kleiner Fleck. Katzen sehen nachts am besten. Pik malt den Weg des Lichts: Sonne → Mond → Schnee → Augen. "
                 "In der Stadt hüpft das Licht wie ein Ball zwischen Schnee und Wolken hin und her – darum ist der Himmel nachts hell. Bei Vollmond sieht man auf dem Schnee sogar Schatten, "
                 "und hoch im Norden helfen in der Polarnacht Schnee und Mond. Das Spiel „Gibt es Licht zurück oder versteckt es?“ und ein Tipp: Bittet Mama, einen Reflektor auf die Jacke zu nähen – "
                 "dann sieht man euch auf der Straße gut. Und warum hält der Schneeball nicht?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Winter, den Mond und das Licht.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "🌙 POURQUOI LA NEIGE EST CLAIRE LA NUIT ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 51",
        'desc': ("🌙 Il fait nuit, le ciel est noir… mais sur la neige, on voit tout ! Ron cherche sa lampe de poche, mais il n'en a même pas besoin. Pourquoi la neige est claire la nuit ?\n\n"
                 "Trois idées : la neige brille toute seule, comme une lampe de poche (Ron) ; c'est la lune qui brille, comme une grosse lampe (Topa) ; la neige est comme un petit miroir (Filya). "
                 "À la maison, la boule de neige ne brille pas : à la loupe, on ne voit que de petits glaçons, pas une seule ampoule… et ensuite la boule fond. "
                 "La lune ne s'allume pas toute seule : le soleil l'éclaire depuis l'autre côté de la Terre, et la lune, comme un miroir, nous renvoie la lumière. "
                 "Ron éclaire un petit miroir avec sa lampe, et un « lièvre de soleil » saute sur le mur. Chaque glaçon de la neige est un minuscule miroir : "
                 "la neige blanche renvoie presque toute la lumière, et la terre sombre la cache. La nuit, on voit mieux Filya que Topa ; la lampe sur un tas de neige éclaire tout autour, "
                 "mais sur le manteau de Topa, il n'y a qu'une petite tache. Ce sont les chats qui voient le mieux la nuit. Pik dessine le chemin de la lumière : soleil → lune → neige → yeux. "
                 "En ville, la lumière rebondit entre la neige et les nuages comme un ballon : c'est pour ça que le ciel est clair la nuit. À la pleine lune, on voit même les ombres sur la neige, "
                 "et tout au nord, pendant la nuit polaire, la neige et la lune aident. Le jeu « ça renvoie la lumière, ou ça la cache ? » et un conseil : demandez à maman de coudre une bande réfléchissante "
                 "sur votre manteau, comme ça, on vous voit bien sur la route ! Et pourquoi la boule de neige ne tient pas ?\n\n"
                 "Un dessin animé éducatif pour enfants sur l'hiver, la lune et la lumière.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "🌙 لماذا الثلج مضيء ليلا؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 51",
        'desc': ("🌙 الليل والسماء مظلمة… لكننا نرى كل شيء على الثلج! رون يبحث عن مصباحه، لكنه لا يحتاجه أصلا. لماذا الثلج مضيء ليلا؟\n\n"
                 "ثلاث أفكار: الثلج يضيء وحده مثل المصباح (رون)، القمر يضيء مثل مصباح كبير (توبا)، الثلج مثل مرآة صغيرة (فيليا). "
                 "في البيت لا تضيء كرة الثلج: بالعدسة نرى قطع جليد صغيرة فقط، ولا لمبة واحدة… ثم تذوب الكرة. "
                 "القمر لا يشتعل وحده: الشمس تضيئه من الجهة الأخرى من الأرض، والقمر مثل المرآة يعيد الضوء إلينا. "
                 "رون يضيء مرآة صغيرة بمصباحه، فيقفز «أرنب الشمس» على الحائط. كل قطعة جليد في الثلج مرآة صغيرة جدا: "
                 "الثلج الأبيض يعيد الضوء كله تقريبا، والأرض الداكنة تخفيه. في الليل نرى فيليا أكثر من توبا، والمصباح على كومة الثلج يضيء كل ما حولها، "
                 "أما على فرو توبا فبقعة صغيرة فقط. القطط ترى ليلا أفضل من الجميع. بيك يرسم طريق الضوء: الشمس ← القمر ← الثلج ← العيون. "
                 "في المدينة يقفز الضوء بين الثلج والغيوم مثل الكرة، لذلك السماء فاتحة ليلا. وفي ليلة البدر نرى حتى الظلال على الثلج، "
                 "وفي الشمال البعيد يساعد الثلج والقمر في الليل القطبي. لعبة «يعيد الضوء أم يخفيه؟» ونصيحة: اطلبوا من ماما أن تخيط شريطا عاكسا على السترة، "
                 "ليراكم الجميع على الطريق! ولماذا لا تتماسك كرة الثلج؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الشتاء والقمر والضوء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "🌙 どうして夜の雪はあかるいの？！ | ねこのバルシク | 子供向けアニメ | 第51話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🌙 夜で、そらはまっくら。でも、雪の上はぜんぶ見える！ロンはライトをさがしますが、いりません。どうして、夜の雪はあかるいのでしょう？ "
                 "考えは三つ：雪がライトみたいに自分で光る（ロン）、お月さまが大きなランプみたいに光っている（トパ）、雪はかがみみたい（フィーリャ）。"
                 "おうちでは、ゆきだまは光りません。虫めがねで見ると、小さなこおりだけ。でんきゅうはひとつもありません。そして、ゆきだまはとけてしまいます。"
                 "お月さまは自分では光りません。地球のむこうがわから、お日さまがてらしていて、お月さまはかがみのように、ひかりをぼくたちにかえすのです。"
                 "ロンがライトでかがみをてらすと、かべに「お日さまのウサギ」がぴょん！雪のこおりは、ひとつひとつが小さなかがみ。"
                 "白い雪はひかりをほとんどかえし、くらい色の地面はかくします。夜は、トパよりフィーリャのほうがよく見えます。雪山をライトでてらすと、まわりまであかるいのに、"
                 "トパのコートには小さなまるだけ。夜にいちばんよく見えるのは、ねこ。ピクがひかりの道をかきます：お日さま → お月さま → 雪 → 目。"
                 "まちでは、ひかりがボールみたいに、雪とくものあいだをいったりきたり。だから、夜のそらがあかるいのです。まんまるのお月さまの夜は、雪にかげまで見えます。"
                 "とおい北の、お日さまが出ないながい夜にも、雪とお月さまがたすけてくれます。「ひかりをかえす？かくす？」ゲーム。"
                 "子どもたちへのアドバイス：ママに、ジャンパーにはんしゃざいをつけてもらおう。道で、くるまからよく見えるよ！では、どうして雪がかたまらないのでしょう？\n\n"
                 "冬と、お月さまと、ひかりについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "🌙 GECE KAR NEDEN AYDINLIK?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 51",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🌙 Gece oldu, gök karanlık — ama karda her şey görünüyor! Ron fenerini arıyor, ama fenere hiç gerek yok. Gece kar neden aydınlık?\n\n"
                 "Üç tahmin: kar fener gibi kendi parlıyor (Ron), ay büyük bir lamba gibi parlıyor (Topa), kar küçük bir ayna gibi (Filya). "
                 "Evde kartopu parlamıyor: büyüteçle bakınca içinde sadece minik buzlar var, tek bir ampul bile yok — sonra kartopu eriyor. "
                 "Ay kendi yanmaz: güneş onu Dünya'nın öbür yanından aydınlatır, ay da ayna gibi ışığı bize geri verir. "
                 "Ron fenerle küçük bir aynaya tutuyor, duvara bir “güneş tavşanı” zıplıyor. Kardaki her minik buz minicik bir aynadır: "
                 "beyaz kar ışığın neredeyse hepsini geri verir, koyu toprak ise saklar. Gece Filya, Topa'dan daha iyi görünüyor; fener kar yığınına tutulunca etraf aydınlanıyor, "
                 "Topa'nın kürkünde ise sadece minik bir leke kalıyor. Gece en iyi kediler görür. Pik ışığın yolunu çiziyor: güneş → ay → kar → gözler. "
                 "Şehirde ışık kar ile bulutlar arasında top gibi gidip gelir, bu yüzden gece gök aydınlık olur. Dolunayda karda gölgeler bile görünür, "
                 "uzak kuzeyde kutup gecesinde de kar ve ay yardım eder. “Işık verir mi, saklar mı?” oyunu ve bir öneri: annenizden montunuza reflektör dikmesini isteyin, "
                 "böylece yolda sizi iyi görürler! Peki kartopu neden olmuyor?\n\n"
                 "Kış, ay ve ışık hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış #ay")},
 'id': {'title': "🌙 KENAPA SALJU TERANG SAAT MALAM?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 51",
        'desc': ("🌙 Malam, langit gelap — tapi di salju semua kelihatan! Ron mencari senternya, padahal tidak perlu. Kenapa salju terang saat malam?\n\n"
                 "Tiga tebakan: salju bersinar sendiri seperti senter (Ron), bulan yang bersinar seperti lampu besar (Topa), dan salju seperti cermin kecil (Filya). "
                 "Di rumah bola salju tidak bersinar: dengan kaca pembesar hanya kelihatan es kecil-kecil, tidak ada lampu satu pun — lalu bola saljunya meleleh. "
                 "Bulan tidak menyala sendiri: matahari menyinarinya dari sisi lain Bumi, dan bulan, seperti cermin, memantulkan cahaya ke kita. "
                 "Ron menyinari cermin kecil dengan senter — dan “kelinci matahari” melompat ke dinding. Setiap es kecil di salju adalah cermin mungil: "
                 "salju putih memantulkan hampir semua cahaya, dan tanah gelap menyimpannya. Malam hari Filya lebih kelihatan daripada Topa; senter di tumpukan salju membuat sekitarnya terang, "
                 "tapi di bulu Topa hanya ada titik kecil. Kucing paling jelas melihat di malam hari. Pik menggambar perjalanan cahaya: matahari → bulan → salju → mata. "
                 "Di kota, cahaya memantul di antara salju dan awan seperti bola — makanya langit malam terang. Saat bulan purnama, bayangan pun kelihatan di salju, "
                 "dan jauh di utara, saat malam kutub, salju dan bulan membantu. Permainan “memantulkan atau menyimpan cahaya?” dan pesan: minta ibu menjahit reflektor di jaket — "
                 "supaya kalian mudah kelihatan di jalan. Lalu kenapa bola salju tidak mau jadi?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang musim dingin, bulan, dan cahaya.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
