# Названия и описания серии 50 «Почему Филю не видно на снегу?!» на 10 языках для YouTube (06.12.2026). В perevod/<сборка>.json → ключ "yt".
# Вид — как yt49.py, но сразу словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 49: Why can't we see Filya on the snow? / ¿Por qué no se ve a Filya en la nieve? / …
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish, «… eğitici çocuk çizgi filmleri (Türkçe).»), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder» (так в lang_lib.js с 05.12, trTitle оставит как есть).
# id: как yt.id в 49b.json — без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …».
# Слова — как в tr50.py: маскировка = camouflage / camuflaje / camuflagem / छलावरण / Tarnung / camouflage / التمويه / カモフラージュ / kamuflaj / kamuflase;
#   куропатка = ptarmigan / perdiz blanca / perdiz-branca / सफ़ेद तीतर / Schneehuhn / perdrix des neiges / الحجل الأبيض / ライチョウ / kar tavuğu / burung puyuh salju;
#   песец = arctic fox / zorro ártico / raposa-do-ártico / आर्कटिक लोमड़ी / Polarfuchs / renard polaire / الثعلب القطبي / ホッキョクギツネ / kutup tilkisi / rubah kutub;
#   горностай = stoat / armiño / arminho / स्टोट / Hermelin / hermine / القاقم / オコジョ / kakım / cerpelai; лупа = magnifying glass / lupa / lupa / लेंस / Lupe / loupe / العدسة / 虫めがね / büyüteç / kaca pembesar.
# Названия ≤ 100 знаков по len() (= [...s].length в lang_lib.js) и в UTF-16 (python3 yt50.py печатает обе длины). Полный вопрос не влез: es (102) → «¿POR QUÉ NO SE VE A FILYA?!»,
#   hi (106) → «फ़िल्या बर्फ़ पर क्यों गुम?!», de (102) → «WARUM VERSCHWINDET FILYA IM SCHNEE?!», fr (104) → «POURQUOI FILYA DISPARAÎT SUR LA NEIGE ?!», id (101) → «… TAK KELIHATAN …». В описаниях вопрос полный.
YT = {
 'en': {'title': "🐰 WHY CAN'T WE SEE FILYA ON THE SNOW?! | Barsik the Cat | Cartoon for Kids | Episode 50",
        'desc': ("🐰 Ron runs across the snow and trips over Filya — he can't see him at all, only the carrot! Why can't we see Filya on the snow?\n\n"
                 "Three guesses: Filya is a wizard who can turn invisible (Ron), Filya digs into the snow (Topa), and the snow is so bright that it blinds us (Barsik). "
                 "At home we can see Filya — so he isn't invisible. Topa “hides” on the snow — and we can see him: he's brown! We can see Ron too: a gray puppy with a white cap and a red collar. "
                 "Ron rolls in the snow to turn white — but his cap and collar still show! The answer: Filya is white, and the snow is white — that's camouflage. "
                 "Under the magnifying glass: there's air inside every white hair, so the fur coat is warm. Pik draws a hare in summer (gray) and in winter (white): "
                 "in autumn the hare grows a white fur coat, and in spring it turns gray again. Why hide? Because of the fox, the wolf and the owl. "
                 "Ron plays the fox and Topa plays the owl: while Filya sits still, nobody can find him; when he jumps, we see him! Hares zigzag and mix up their tracks. "
                 "Who else turns white in winter? The ptarmigan, the arctic fox and the stoat (with a black tail tip); the polar bear is always white. "
                 "The game “Can you see it on the snow or not?”. A tip for kids: in winter, wear a bright jacket or hat — so people can see you better! "
                 "And why is it bright on the snow at night?\n\n"
                 "A kind educational cartoon for kids about winter and hares.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #bunny #learningforkids")},
 'es': {'title': "🐰 ¿POR QUÉ NO SE VE A FILYA?! | Barsik el Gato | Dibujos animados para niños | Episodio 50",
        'desc': ("🐰 Ron corre por la nieve y tropieza con Filya: ¡no se le ve nada, solo la zanahoria! ¿Por qué no se ve a Filya en la nieve?\n\n"
                 "Tres ideas: Filya es un mago que se vuelve invisible (Ron), Filya se mete en la nieve (Topa) y la nieve brilla tanto que nos ciega (Barsik). "
                 "En casa, Filya se ve: no es invisible. Topa se «esconde» en la nieve… y se le ve: ¡es marrón! A Ron también se le ve: cachorro gris, gorra blanca y collar rojo. "
                 "Ron se revuelca en la nieve para quedar blanco, ¡pero la gorra y el collar se siguen viendo! La respuesta: Filya es blanco y la nieve es blanca: eso es camuflaje. "
                 "Con la lupa: cada pelito blanco tiene aire dentro, por eso el abrigo es calentito. Pik dibuja la liebre en verano (gris) y en invierno (blanca): "
                 "en otoño le crece un abrigo blanco, y en primavera vuelve a ser gris. ¿Por qué se esconde? Por el zorro, el lobo y el búho. "
                 "Ron hace de zorro y Topa de búho: si Filya se queda quietito, nadie lo encuentra; si salta, ¡se le ve! Las liebres hacen zigzag y enredan sus huellas. "
                 "¿Quién más se vuelve blanco en invierno? La perdiz blanca, el zorro ártico y el armiño (con la punta de la cola negra); el oso polar es blanco siempre. "
                 "El juego «¿se ve en la nieve o no?». Un consejo para los niños: en invierno, pónganse una chaqueta o un gorro de colores vivos, ¡así se les ve mejor! "
                 "¿Y por qué de noche hay luz en la nieve?\n\n"
                 "Dibujos animados educativos para niños sobre el invierno y las liebres.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "🐰 POR QUE NÃO DÁ PRA VER O FILYA NA NEVE?! | Barsik o Gato | Desenho animado infantil | Episódio 50",
        'desc': ("🐰 O Ron corre na neve e tropeça no Filya — não dá pra ver ele, só a cenoura! Por que não dá pra ver o Filya na neve?\n\n"
                 "Três palpites: o Filya é mágico e fica invisível (Ron), o Filya se enfia na neve (Topa), e a neve brilha tanto que cega (Barsik). "
                 "Em casa dá pra ver o Filya — então ele não é invisível. O Topa se “esconde” na neve — e aparece: ele é marrom! O Ron também aparece: cachorro cinza, boné branco e coleira vermelha. "
                 "O Ron rola na neve pra ficar branco — mas o boné e a coleira continuam aparecendo! A resposta: o Filya é branco, e a neve é branca — isso é camuflagem. "
                 "Na lupa: cada pelinho branco tem ar dentro, por isso o casaco é quentinho. O Pik desenha a lebre no verão (cinza) e no inverno (branca): "
                 "no outono nasce um casaco branco, e na primavera ela fica cinza de novo. Por que se esconder? Por causa da raposa, do lobo e da coruja. "
                 "O Ron vira raposa, e o Topa, coruja: se o Filya fica quietinho, ninguém acha; se ele pula, aparece! As lebres fazem zigue-zague e embaralham as pegadas. "
                 "Quem mais fica branco no inverno? A perdiz-branca, a raposa-do-ártico e o arminho (com a pontinha do rabo preta); o urso-polar é sempre branco. "
                 "Brincadeira “dá pra ver na neve ou não?”. Uma dica pras crianças: no inverno, usem jaqueta ou gorro bem colorido — assim todo mundo vê vocês! "
                 "E por que a neve fica clara à noite?\n\n"
                 "Desenho educativo para crianças sobre o inverno e as lebres.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "🐰 फ़िल्या बर्फ़ पर क्यों गुम?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 50",
        'desc': ("🐰 रॉन बर्फ़ पर दौड़ता है और फ़िल्या से टकरा जाता है — फ़िल्या बिल्कुल नहीं दिखता, बस गाजर दिखती है! फ़िल्या बर्फ़ पर क्यों नहीं दिखता?\n\n"
                 "तीन अंदाज़े: फ़िल्या जादूगर है और ग़ायब हो सकता है (रॉन), फ़िल्या बर्फ़ में घुस जाता है (टोपा), और बर्फ़ इतनी चमकीली है कि आँखें चौंधिया जाती हैं (बार्सिक)। "
                 "घर में फ़िल्या दिखता है — मतलब वो अदृश्य नहीं। टोपा बर्फ़ पर “छिपता” है — पर दिखता है: वो भूरा है! रॉन भी दिखता है: स्लेटी पिल्ला, सफ़ेद टोपी, लाल पट्टा। "
                 "रॉन सफ़ेद बनने के लिए बर्फ़ में लोटता है — पर टोपी और पट्टा फिर भी दिखते हैं! जवाब: फ़िल्या सफ़ेद है, और बर्फ़ भी सफ़ेद — यही छलावरण है। "
                 "लेंस से देखो: हर सफ़ेद बाल के अंदर हवा है, इसलिए कोट गरम है। पिक गर्मी का ख़रगोश (स्लेटी) और सर्दी का ख़रगोश (सफ़ेद) बनाता है: "
                 "पतझड़ में सफ़ेद कोट उगता है, और वसंत में फिर स्लेटी। छिपना क्यों? लोमड़ी, भेड़िये और उल्लू से बचने के लिए। "
                 "रॉन लोमड़ी बनता है, टोपा उल्लू: जब तक फ़िल्या चुपचाप बैठा है, कोई नहीं ढूँढ पाता; उछला — तो दिख गया! ख़रगोश टेढ़ा-मेढ़ा भागकर निशान उलझा देते हैं। "
                 "सर्दी में और कौन सफ़ेद होता है? सफ़ेद तीतर, आर्कटिक लोमड़ी और स्टोट (पूँछ का सिरा काला); सफ़ेद भालू तो हमेशा सफ़ेद रहता है। "
                 "खेल “बर्फ़ पर दिखता है या नहीं?”। बच्चों के लिए सलाह: सर्दी में चमकीली जैकेट या टोपी पहनो — तब तुम अच्छे से दिखोगे! "
                 "और रात में बर्फ़ पर उजाला क्यों होता है?\n\n"
                 "सर्दी और ख़रगोशों के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "🐰 WARUM VERSCHWINDET FILYA IM SCHNEE?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 50",
        'desc': ("🐰 Ron rennt durch den Schnee und stolpert über Filya – man sieht ihn gar nicht, nur die Karotte! Warum sieht man Filya im Schnee nicht?\n\n"
                 "Drei Ideen: Filya ist ein Zauberer und kann unsichtbar werden (Ron), Filya gräbt sich im Schnee ein (Topa), und der Schnee ist so hell, dass er blendet (Barsik). "
                 "Zu Hause sieht man Filya – also ist er nicht unsichtbar. Topa „versteckt“ sich im Schnee – und man sieht ihn: Er ist braun! Auch Ron sieht man: grauer Welpe, weiße Kappe, rotes Halsband. "
                 "Ron wälzt sich im Schnee, um weiß zu werden – aber Kappe und Halsband sieht man trotzdem! Die Antwort: Filya ist weiß, und der Schnee ist weiß – das ist Tarnung. "
                 "Unter der Lupe: In jedem weißen Härchen ist Luft, darum ist der Pelz warm. Pik malt einen Hasen im Sommer (grau) und im Winter (weiß): "
                 "Im Herbst wächst dem Hasen ein weißer Pelz, im Frühling wird er wieder grau. Warum sich verstecken? Wegen Fuchs, Wolf und Eule. "
                 "Ron spielt den Fuchs und Topa die Eule: Solange Filya ganz still sitzt, findet ihn keiner; hüpft er, sieht man ihn! Hasen schlagen Haken und verwirren ihre Spuren. "
                 "Wer wird im Winter noch weiß? Das Schneehuhn, der Polarfuchs und das Hermelin (mit schwarzer Schwanzspitze); der Eisbär ist immer weiß. "
                 "Das Spiel „Sieht man es im Schnee oder nicht?“. Ein Tipp für Kinder: Zieht im Winter eine bunte Jacke oder Mütze an – dann sieht man euch besser! "
                 "Und warum ist es nachts auf dem Schnee hell?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Winter und die Hasen.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "🐰 POURQUOI FILYA DISPARAÎT SUR LA NEIGE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 50",
        'desc': ("🐰 Ron court dans la neige et trébuche sur Filya — on ne le voit pas du tout, on ne voit que la carotte ! Pourquoi on ne voit pas Filya sur la neige ?\n\n"
                 "Trois idées : Filya est un magicien qui devient invisible (Ron), Filya s'enfouit dans la neige (Topa), et la neige brille tellement qu'elle éblouit (Barsik). "
                 "À la maison, on voit Filya : il n'est donc pas invisible. Topa se « cache » sur la neige… et on le voit : il est marron ! On voit Ron aussi : un chiot gris, une casquette blanche et un collier rouge. "
                 "Ron se roule dans la neige pour devenir blanc, mais on voit toujours sa casquette et son collier ! La réponse : Filya est blanc, et la neige est blanche — c'est le camouflage. "
                 "À la loupe : dans chaque poil blanc, il y a de l'air, c'est pour ça que le manteau tient chaud. Pik dessine le lièvre en été (gris) et en hiver (blanc) : "
                 "en automne, il lui pousse un manteau blanc, et au printemps, il redevient gris. Pourquoi se cacher ? À cause du renard, du loup et du hibou. "
                 "Ron joue le renard et Topa le hibou : tant que Filya reste immobile, personne ne le trouve ; quand il saute, on le voit ! Les lièvres font des zigzags et brouillent leurs traces. "
                 "Qui d'autre devient blanc en hiver ? La perdrix des neiges, le renard polaire et l'hermine (avec le bout de la queue noir) ; l'ours blanc, lui, est toujours blanc. "
                 "Le jeu « on le voit sur la neige, ou pas ? ». Un conseil aux enfants : l'hiver, mettez un manteau ou un bonnet de couleur vive, comme ça, on vous voit mieux ! "
                 "Et pourquoi la neige est claire la nuit ?\n\n"
                 "Un dessin animé éducatif pour enfants sur l'hiver et les lièvres.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "🐰 لماذا لا نرى فيليا على الثلج؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 50",
        'desc': ("🐰 رون يركض على الثلج ويتعثر بفيليا… لا نراه أبدا، نرى الجزرة فقط! لماذا لا نرى فيليا على الثلج؟\n\n"
                 "ثلاث أفكار: فيليا ساحر يستطيع أن يختفي (رون)، فيليا يدخل في الثلج (توبا)، والثلج لامع جدا ويبهر العيون (بارسيك). "
                 "في البيت نرى فيليا، إذن هو ليس خفيا. توبا «يختبئ» على الثلج… لكننا نراه: إنه بني! ونرى رون أيضا: جرو رمادي بقبعة بيضاء وطوق أحمر. "
                 "رون يتدحرج في الثلج ليصبح أبيض، لكن القبعة والطوق ما زالا ظاهرين! الجواب: فيليا أبيض والثلج أبيض، وهذا هو التمويه. "
                 "وبالعدسة: في كل شعرة بيضاء هواء، لذلك الفرو دافئ. بيك يرسم الأرنب في الصيف (رمادي) وفي الشتاء (أبيض): في الخريف ينمو له فرو أبيض، وفي الربيع يعود رماديا. "
                 "لماذا يختبئ؟ من الثعلب والذئب والبومة. رون يمثل الثعلب وتوبا البومة: ما دام فيليا ساكنا لا يجده أحد، وإذا قفز نراه! والأرانب تركض متعرجة وتخلط آثارها. "
                 "من يبيض أيضا في الشتاء؟ الحجل الأبيض والثعلب القطبي والقاقم (طرف ذيله أسود)، أما الدب القطبي فأبيض دائما. "
                 "لعبة «نراه على الثلج أم لا؟». نصيحة للأطفال: في الشتاء البسوا سترة أو قبعة بلون زاه، ليراكم الجميع جيدا! ولماذا الثلج مضيء في الليل؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الشتاء والأرانب، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "🐰 どうして雪の上のフィーリャは見えないの？！ | ねこのバルシク | 子供向けアニメ | 第50話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🐰 ロンが雪の上を走っていて、フィーリャにつまずきました！フィーリャはぜんぜん見えなくて、見えるのはにんじんだけ。どうして、雪の上のフィーリャは見えないのでしょう？ "
                 "考えは三つ：フィーリャはとうめいになれるまほうつかい（ロン）、フィーリャは雪にもぐる（トパ）、雪がまぶしすぎる（バルシク）。おうちでは、フィーリャが見えます。とうめいではありません。"
                 "トパが雪の上で「かくれる」と…見える！ちゃいろだからです。ロンも見えます：はいいろの子犬、白いぼうし、赤いくびわ。"
                 "ロンは白くなろうと雪の上をころがりますが、ぼうしとくびわは、やっぱり見えます！こたえは、フィーリャも雪も白いから。これがカモフラージュです。"
                 "虫めがねで見ると、白い毛の一本一本の中にくうきがあって、だからコートはあったかいのです。ピクが、夏のウサギ（はいいろ）と冬のウサギ（白）をかきます。"
                 "秋になると白いコートがはえて、春にはまたはいいろに。どうしてかくれるの？キツネやオオカミ、フクロウがいるから。"
                 "ロンがキツネ、トパがフクロウになってみると、フィーリャがじっとしていると見つからない。はねると見える！ウサギはジグザグに走って、あしあとをごちゃごちゃにします。"
                 "冬に白くなるのは、ほかに、ライチョウ、ホッキョクギツネ、オコジョ（しっぽの先は黒）。シロクマは、いつでも白いです。「雪の上で見える？見えない？」ゲーム。"
                 "子どもたちへのアドバイス：冬は、あかるい色のジャンパーやぼうしで、よく見えるようにしよう！では、どうして夜の雪はあかるいのでしょう？\n\n"
                 "冬と、ウサギについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "🐰 FİLYA KARDA NEDEN GÖRÜNMÜYOR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 50",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🐰 Ron karda koşarken Filya'ya takılıp düşüyor — Filya hiç görünmüyor, sadece havuç görünüyor! Filya karda neden görünmüyor?\n\n"
                 "Üç tahmin: Filya görünmez olabilen bir sihirbaz (Ron), Filya karın içine giriyor (Topa), kar o kadar parlak ki göz kamaştırıyor (Barsik). "
                 "Evde Filya görünüyor, demek görünmez değil. Topa karda “saklanıyor” ama görünüyor: o kahverengi! Ron da görünüyor: gri köpek, beyaz şapka, kırmızı tasma. "
                 "Ron beyaz olmak için karda yuvarlanıyor ama şapkası ve tasması yine görünüyor! Cevap: Filya beyaz, kar da beyaz, buna kamuflaj denir. "
                 "Büyüteçle bakınca: her beyaz tüyün içinde hava var, bu yüzden kürk sıcak. Pik tavşanı yazın (gri) ve kışın (beyaz) çiziyor: sonbaharda beyaz kürk çıkar, baharda yine gri olur. "
                 "Neden saklanır? Tilki, kurt ve baykuş yüzünden. Ron tilki, Topa baykuş oluyor: Filya kıpırdamadan oturunca bulunmuyor, zıplayınca görünüyor! Tavşanlar zikzak yapıp izlerini karıştırır. "
                 "Kışın başka kim beyazlar? Kar tavuğu, kutup tilkisi ve kakım (kuyruğunun ucu siyah); kutup ayısı ise hep beyaz. “Karda görünür mü, görünmez mi?” oyunu. "
                 "Çocuklara öneri: kışın parlak renkli mont ya da bere giyin, böylece sizi daha iyi görürler! Peki gece kar neden aydınlık?\n\n"
                 "Kış ve tavşanlar hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış #tavşan")},
 'id': {'title': "🐰 KENAPA FILYA TAK KELIHATAN DI SALJU?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 50",
        'desc': ("🐰 Ron berlari di salju dan tersandung Filya — Filya sama sekali tidak kelihatan, hanya wortelnya yang kelihatan! Kenapa Filya tidak kelihatan di salju?\n\n"
                 "Tiga tebakan: Filya penyihir yang bisa menghilang (Ron), Filya masuk ke dalam salju (Topa), dan salju terlalu terang sampai mata silau (Barsik). "
                 "Di rumah Filya kelihatan — jadi dia tidak menghilang. Topa “bersembunyi” di salju — tapi kelihatan: dia cokelat! Ron juga kelihatan: anak anjing abu-abu dengan topi putih dan kalung merah. "
                 "Ron berguling di salju supaya jadi putih — tapi topi dan kalungnya tetap kelihatan! Jawabannya: Filya putih, dan salju juga putih — itulah kamuflase. "
                 "Dengan kaca pembesar: di dalam setiap helai bulu putih ada udara, makanya bulunya hangat. Pik menggambar kelinci di musim panas (abu-abu) dan di musim dingin (putih): "
                 "di musim gugur tumbuh bulu putih, dan di musim semi jadi abu-abu lagi. Kenapa harus bersembunyi? Karena ada rubah, serigala, dan burung hantu. "
                 "Ron jadi rubah, Topa jadi burung hantu: selama Filya diam, tidak ada yang menemukannya; begitu melompat, langsung kelihatan! Kelinci lari zig-zag dan membuat jejaknya membingungkan. "
                 "Siapa lagi yang memutih di musim dingin? Burung puyuh salju, rubah kutub, dan cerpelai (ujung ekornya hitam); beruang kutub selalu putih. "
                 "Permainan “kelihatan di salju atau tidak?”. Pesan untuk anak-anak: di musim dingin, pakailah jaket atau topi yang cerah — supaya kalian mudah dilihat! "
                 "Lalu kenapa salju terang di malam hari?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang musim dingin dan kelinci.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
