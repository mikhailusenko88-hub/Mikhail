# Названия и описания серии 52 «Почему снежок не лепится?!» на 10 языках для YouTube (07.12.2026). В perevod/<сборка>.json → ключ "yt".
# Вид — как yt50.py / yt51.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 51 и в начале 52 (tr52.py): Why won't the snowball stick together? /
#   ¿Por qué la nieve no se pega? / Por que a neve não gruda? / स्नोबॉल क्यों नहीं बनता? / Warum hält der Schneeball nicht? / Pourquoi la boule de neige ne tient pas ? / لماذا لا تتماسك كرة الثلج؟ /
#   どうして、雪がかたまらないの？ / Kartopu neden olmuyor? / Kenapa bola salju tak mau jadi?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …».
# Слова — как в tr52.py: лепится = stick / pegarse / grudar / चिपकना (снежок — बनना) / kleben (снежок — halten) / coller (снежок — tenir) / تتماسك / かたまる / yapışmak / menempel;
#   мороз = freezing cold / cuando hiela / frio forte / कड़ाके की ठंड / Frost / quand il gèle / الصقيع / さむい日 / soğuk / saat beku; ноль = zero degrees / cero grados / zero grau / शून्य डिग्री /
#   null Grad / zéro degré / الصفر / れいど / sıfır derece / nol derajat; куличик = sand pie / flan de arena / bolinho de areia / रेत का केक / Sandkuchen / pâté de sable / كعكة رمل / すなのプリン /
#   kum pastası / kue pasir; замок = sand castle / castillo / castelo / रेत का महल / Sandburg / château de sable / قلعة رمل / すなのおしろ / kumdan kale / istana pasir; лупа — как в yt50.
# Последний вопрос — название 53-й: How do fish spend the winter under the ice? / ¿Cómo viven los peces bajo el hielo? / Como os peixes vivem sob o gelo? / मछलियाँ बर्फ़ के नीचे सर्दी कैसे बिताती हैं? /
#   Wie überwintern Fische unter dem Eis? / Comment les poissons passent l'hiver sous la glace ? / كيف تقضي الأسماك الشتاء تحت الجليد؟ / おさかなは、こおりの下で、どうしてるの？ /
#   Balıklar buz altında nasıl yaşar? / Bagaimana ikan melewati musim dingin di bawah es?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt52.py печатает обе длины; ⛄ в UTF-16 — 1 знак).
#   Полный вопрос не влез: fr → «POURQUOI LA NEIGE NE COLLE PAS ?!» (с «LA BOULE DE NEIGE NE TIENT PAS» — 101). В описании вопрос полный, как в репликах.
YT = {
 'en': {'title': "⛄ WHY WON'T THE SNOWBALL STICK TOGETHER?! | Barsik the Cat | Cartoon for Kids | Episode 52",
        'desc': ("⛄ Topa runs to make a snowball — and plop, into the snow! But the snow pours like flour. Yesterday it stuck together, but today it won't. Why won't the snowball stick together?\n\n"
                 "Three guesses: the snow broke overnight (Ron), you need to squeeze harder (Topa), it's too cold today (Filya). Under the magnifying glass: the snowflakes are whole, all their points are in place — "
                 "they're just dry and prickly, like sugar (but you must not eat snow!). Ron breathes on the snow — not enough. Topa squeezes with all his might — the snow pours out, but the middle sticks: his paws are warm. "
                 "In the kitchen the snow melts a little — and it sticks! Water is like glue. Zero degrees is the border: a little colder, and it's freezing; a little warmer, and it melts. "
                 "We remember the beach: dry sand falls apart, but wet sand makes a sand pie and a castle. Pik draws snowflakes: when it's warmer, each one has a thin layer of water. "
                 "In the afternoon the sun warms things up — the snow gets sticky, and the friends make a big snowman. The game “Does it stick or not?” and tips: wear mittens when it's freezing, "
                 "don't throw snowballs at faces, and don't eat snow. And how do fish spend the winter under the ice?\n\n"
                 "A kind educational cartoon for kids about winter, snow and snowmen.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #snowman #learningforkids")},
 'es': {'title': "⛄ ¿POR QUÉ LA NIEVE NO SE PEGA?! | Barsik el Gato | Dibujos animados para niños | Episodio 52",
        'desc': ("⛄ Topa corre a hacer una bola de nieve… ¡y plaf, cae en la nieve! Pero la nieve cae como harina. Ayer se pegaba, y hoy no. ¿Por qué la nieve no se pega?\n\n"
                 "Tres ideas: la nieve se rompió de noche (Ron), hay que apretar más fuerte (Topa), hoy hace demasiado frío (Filya). Con la lupa: los copos están enteros, con todas sus puntitas, "
                 "solo que están secos y pinchudos, como el azúcar (¡pero la nieve no se come!). Ron le echa aliento a la nieve: no alcanza. Topa aprieta con toda su fuerza: la nieve se cae, "
                 "pero en el centro se pega, porque sus patas son tibias. En la cocina la nieve se derrite un poco… ¡y se pega! El agua es como pegamento. Cero grados es la frontera: "
                 "un poco más de frío y hiela, un poco más de calor y se derrite. Recordamos la playa: la arena seca se deshace, y con la mojada salen un flan de arena y un castillo. "
                 "Pik dibuja copos: cuando hace menos frío, cada uno tiene una capita de agua. A mediodía el sol calienta, la nieve se pone pegajosa y los amigos hacen un gran muñeco de nieve. "
                 "El juego «¿se pega o no se pega?» y consejos: cuando hiela, pónganse guantes, no tiren bolas de nieve a la cara y no coman nieve. ¿Y cómo viven los peces bajo el hielo?\n\n"
                 "Dibujos animados educativos para niños sobre el invierno, la nieve y los muñecos de nieve.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "⛄ POR QUE A NEVE NÃO GRUDA?! | Barsik o Gato | Desenho animado infantil | Episódio 52",
        'desc': ("⛄ O Topa corre pra fazer uma bola de neve — e tchibum, cai na neve! Mas a neve esfarela que nem farinha. Ontem grudava, e hoje não. Por que a neve não gruda?\n\n"
                 "Três palpites: a neve quebrou de noite (Ron), tem que apertar mais forte (Topa), hoje está frio demais (Filya). Na lupa: os flocos estão inteiros, com todas as pontinhas — "
                 "só estão secos e espetadinhos, como açúcar (mas neve não se come!). O Ron sopra a neve — não basta. O Topa aperta com toda a força — a neve cai, mas no meio gruda: as patas dele são quentes. "
                 "Na cozinha a neve derrete um pouquinho — e gruda! A água é como cola. Zero grau é a fronteira: um pouco mais frio, congela; um pouco mais quente, derrete. "
                 "Lembramos da praia: a areia seca esfarela, e com a molhada dá pra fazer bolinho de areia e castelo. O Pik desenha os flocos: quando esquenta, cada um ganha uma camadinha de água. "
                 "De dia o sol esquenta — a neve fica grudenta, e os amigos fazem um boneco de neve enorme. Brincadeira “gruda ou não gruda?” e dicas: no frio, usem luvas, "
                 "não joguem bola de neve no rosto e não comam neve. E como os peixes vivem sob o gelo?\n\n"
                 "Desenho educativo para crianças sobre o inverno, a neve e os bonecos de neve.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "⛄ स्नोबॉल क्यों नहीं बनता?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 52",
        'desc': ("⛄ टोपा स्नोबॉल बनाने दौड़ता है — और धप्प से बर्फ़ में! पर बर्फ़ आटे जैसी बिखर रही है। कल तो स्नोबॉल बन रहा था, आज नहीं। स्नोबॉल क्यों नहीं बनता?\n\n"
                 "तीन अंदाज़े: रात में बर्फ़ टूट गई (रॉन), और ज़ोर से दबाना होगा (टोपा), आज बहुत ठंड है (फ़िल्या)। लेंस से देखो: फाहे पूरे हैं, सारी नोकें अपनी जगह — "
                 "बस सूखे और चुभने वाले हैं, चीनी जैसे (पर बर्फ़ खाना मना है!)। रॉन बर्फ़ पर फूँक मारता है — काफ़ी नहीं। टोपा पूरी ताकत से दबाता है — बर्फ़ गिरती है, पर बीच में चिपक जाती है: उसके पंजे गरम हैं। "
                 "रसोई में बर्फ़ थोड़ी पिघलती है — और चिपकने लगती है! पानी गोंद जैसा है। शून्य डिग्री एक सीमा है: थोड़ा ठंडा — पानी जमता है, थोड़ा गरम — बर्फ़ पिघलती है। "
                 "समुद्र तट याद करते हैं: सूखी रेत बिखरती है, और गीली रेत से रेत का केक और महल बनता है। पिक फाहे बनाता है: थोड़ी गरमी में हर फाहे पर पानी की पतली परत होती है। "
                 "दिन में धूप निकलती है — बर्फ़ चिपचिपी हो जाती है, और दोस्त बड़ा स्नोमैन बनाते हैं। खेल “चिपकता है या नहीं?” और सलाह: ठंड में दस्ताने पहनो, "
                 "किसी के चेहरे पर स्नोबॉल मत फेंको और बर्फ़ मत खाओ। और मछलियाँ बर्फ़ के नीचे सर्दी कैसे बिताती हैं?\n\n"
                 "सर्दी, बर्फ़ और स्नोमैन के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "⛄ WARUM HÄLT DER SCHNEEBALL NICHT?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 52",
        'desc': ("⛄ Topa rennt los, um einen Schneeball zu machen – und plumps, liegt er im Schnee! Aber der Schnee rieselt wie Mehl. Gestern hat er noch gehalten, heute nicht. Warum hält der Schneeball nicht?\n\n"
                 "Drei Ideen: Der Schnee ist über Nacht kaputtgegangen (Ron), man muss fester drücken (Topa), heute ist es zu kalt (Filya). Unter der Lupe: Die Schneeflocken sind ganz, alle Zacken sind da – "
                 "sie sind nur trocken und stachelig wie Zucker (aber Schnee darf man nicht essen!). Ron haucht den Schnee an – zu wenig. Topa drückt mit aller Kraft – der Schnee rieselt, aber in der Mitte klebt er: Die Pfoten sind warm. "
                 "In der Küche taut der Schnee ein bisschen an – und klebt! Wasser ist wie Kleber. Null Grad ist die Grenze: etwas kälter – Frost, etwas wärmer – es taut. "
                 "Wir erinnern uns an den Strand: Trockener Sand zerfällt, aus nassem gibt es einen Sandkuchen und eine Sandburg. Pik malt Schneeflocken: Bei Tauwetter hat jede eine dünne Wasserschicht. "
                 "Mittags wärmt die Sonne – der Schnee wird klebrig, und die Freunde bauen einen großen Schneemann. Das Spiel „Klebt es oder nicht?“ und Tipps: Bei Frost Handschuhe anziehen, "
                 "keine Schneebälle ins Gesicht werfen und keinen Schnee essen. Und wie überwintern Fische unter dem Eis?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Winter, den Schnee und Schneemänner.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "⛄ POURQUOI LA NEIGE NE COLLE PAS ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 52",
        'desc': ("⛄ Topa court faire une boule de neige… et plouf, dans la neige ! Mais la neige coule comme de la farine. Hier, ça tenait, et aujourd'hui, non. Pourquoi la boule de neige ne tient pas ?\n\n"
                 "Trois idées : la neige s'est cassée pendant la nuit (Ron), il faut serrer plus fort (Topa), il fait trop froid aujourd'hui (Filya). À la loupe : les flocons sont entiers, toutes leurs branches sont là, "
                 "ils sont juste secs et piquants, comme du sucre (mais la neige, ça ne se mange pas !). Ron souffle sur la neige : pas assez. Topa serre de toutes ses forces : la neige tombe, mais au milieu, ça colle, "
                 "car ses pattes sont chaudes. Dans la cuisine, la neige fond un peu… et elle colle ! L'eau, c'est comme de la colle. Zéro degré, c'est la frontière : un peu plus froid, il gèle ; un peu plus chaud, ça fond. "
                 "On se souvient de la plage : le sable sec s'effrite, et avec le mouillé, on fait un pâté de sable et un château. Pik dessine les flocons : quand il fait doux, chacun a une fine couche d'eau. "
                 "À midi, le soleil chauffe : la neige devient collante, et les amis font un grand bonhomme de neige. Le jeu « ça colle ou pas ? » et des conseils : quand il gèle, mettez des moufles, "
                 "ne lancez pas de boules de neige au visage et ne mangez pas la neige. Et comment les poissons passent l'hiver sous la glace ?\n\n"
                 "Un dessin animé éducatif pour enfants sur l'hiver, la neige et les bonshommes de neige.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "⛄ لماذا لا تتماسك كرة الثلج؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 52",
        'desc': ("⛄ توبا يركض ليصنع كرة ثلج… ويقع في الثلج! لكن الثلج يتناثر مثل الدقيق. أمس كان يتماسك، واليوم لا. لماذا لا تتماسك كرة الثلج؟\n\n"
                 "ثلاث أفكار: الثلج انكسر في الليل (رون)، يجب أن نضغط أقوى (توبا)، اليوم بارد جدا (فيليا). بالعدسة: الندفات سليمة وكل أطرافها في مكانها، "
                 "لكنها جافة وشائكة مثل السكر (والثلج لا يؤكل!). رون ينفخ على الثلج، لكن هذا لا يكفي. توبا يضغط بكل قوته، فيتناثر الثلج، لكنه يتماسك في الوسط لأن يديه دافئتان. "
                 "في المطبخ يذوب الثلج قليلا… فيتماسك! الماء مثل الغراء. الصفر هو الحد: أبرد قليلا فيتجمد الماء، وأدفأ قليلا فيذوب الثلج. "
                 "نتذكر الشاطئ: الرمل الجاف يتفتت، ومن الرمل المبلل نصنع كعكة رمل وقلعة. بيك يرسم الندفات: حين يدفأ الجو يصير على كل ندفة ماء رقيق. "
                 "في النهار تدفئ الشمس الجو، فيصير الثلج لزجا، ويصنع الأصدقاء رجل ثلج كبيرا. لعبة «يتماسك أم لا؟» ونصائح: في الصقيع البسوا القفازات، "
                 "ولا ترموا كرات الثلج على الوجه، ولا تأكلوا الثلج. وكيف تقضي الأسماك الشتاء تحت الجليد؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الشتاء والثلج ورجل الثلج، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "⛄ どうして雪がかたまらないの？！ | ねこのバルシク | 子供向けアニメ | 第52話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "⛄ トパがゆきだまをつくろうと走ってきて、雪にドスン！でも、雪はこなみたいにサラサラ。きのうはかたまったのに、きょうはだめ。どうして、雪がかたまらないのでしょう？ "
                 "考えは三つ：雪が夜のあいだにこわれた（ロン）、もっとぎゅっとにぎればいい（トパ）、きょうはさむすぎる（フィーリャ）。虫めがねで見ると、雪のけっしょうはそのまま、えだもちゃんとある。"
                 "でも、おさとうみたいにカサカサで、チクチク（雪はたべちゃだめ！）。ロンが雪に、はーっ…でも、たりません。トパがちからいっぱいにぎると、雪はこぼれるけど、まんなかはかたまった。手があったかいからです。"
                 "だいどころで雪がちょっととけると…かたまった！水は、のりみたい。れいどは、さかいめ。ちょっとさむいとこおって、ちょっとあったかいと、とけます。"
                 "うみを思い出そう：かわいたすなはくずれるけど、ぬれたすなで、すなのプリンやおしろができる。ピクがけっしょうをかきます：あったかい日は、ひとつひとつに、うすい水がつくの。"
                 "ひるにお日さまがあたためると、雪がベタベタになって、みんなで大きなゆきだるまをつくりました。「かたまる？かたまらない？」ゲーム。"
                 "子どもたちへのアドバイス：さむい日は手ぶくろをしよう。かおにゆきだまをなげない。雪はたべない。では、おさかなは、こおりの下で、どうしているのでしょう？\n\n"
                 "冬と、雪と、ゆきだるまについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "⛄ KARTOPU NEDEN OLMUYOR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 52",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "⛄ Topa kartopu yapmaya koşuyor ve pat, karın içine düşüyor! Ama kar un gibi dökülüyor. Dün oluyordu, bugün olmuyor. Kartopu neden olmuyor?\n\n"
                 "Üç tahmin: kar gece bozulmuş (Ron), daha sıkı sıkmak lazım (Topa), bugün hava çok soğuk (Filya). Büyüteçle bakınca kar taneleri sağlam, bütün kolları yerinde — "
                 "sadece şeker gibi kuru ve dikenli (ama kar yenmez!). Ron kara nefes veriyor ama yetmiyor. Topa bütün gücüyle sıkıyor; kar dökülüyor ama ortası yapışıyor, çünkü patileri sıcak. "
                 "Mutfakta kar biraz eriyor ve yapışıyor! Su tutkal gibi. Sıfır derece bir sınır: biraz soğuyunca su donar, biraz ısınınca kar erir. "
                 "Plajı hatırlıyoruz: kuru kum dağılır, ıslak kumdan kum pastası ve kale yapılır. Pik kar tanelerini çiziyor: hava ısınınca her tanede ince bir su olur. "
                 "Gündüz güneş ısıtıyor, kar yapışkan oluyor ve arkadaşlar kocaman bir kardan adam yapıyor. “Yapışır mı, yapışmaz mı?” oyunu ve öneriler: soğukta eldiven takın, "
                 "yüze kartopu atmayın, kar yemeyin. Peki balıklar buz altında nasıl yaşar?\n\n"
                 "Kış, kar ve kardan adam hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış #kardanadam")},
 'id': {'title': "⛄ KENAPA BOLA SALJU TAK MAU JADI?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 52",
        'desc': ("⛄ Topa berlari mau bikin bola salju — dan bruk, jatuh ke salju! Tapi saljunya buyar seperti tepung. Kemarin bisa, hari ini tidak. Kenapa bola salju tak mau jadi?\n\n"
                 "Tiga tebakan: saljunya rusak semalam (Ron), harus ditekan lebih kuat (Topa), hari ini terlalu dingin (Filya). Dengan kaca pembesar: kepingan salju utuh, semua ujungnya ada — "
                 "hanya kering dan tajam, seperti gula (tapi salju tidak boleh dimakan!). Ron meniup salju — tidak cukup. Topa meremas sekuat tenaga — saljunya jatuh, tapi bagian tengahnya menempel, karena tangannya hangat. "
                 "Di dapur salju sedikit meleleh — dan menempel! Air itu seperti lem. Nol derajat adalah batas: sedikit lebih dingin, air membeku; sedikit lebih hangat, salju mencair. "
                 "Kita ingat pantai: pasir kering buyar, tapi dari pasir basah bisa jadi kue pasir dan istana pasir. Pik menggambar kepingan salju: saat hangat, setiap kepingan punya lapisan air tipis. "
                 "Siang hari matahari menghangatkan — salju jadi lengket, dan teman-teman membuat boneka salju yang besar. Permainan “menempel atau tidak?” dan pesan: saat dingin sekali pakai sarung tangan, "
                 "jangan lempar bola salju ke wajah, dan jangan makan salju. Lalu bagaimana ikan melewati musim dingin di bawah es?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang musim dingin, salju, dan boneka salju.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
