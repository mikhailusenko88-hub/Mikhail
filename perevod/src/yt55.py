# Названия и описания серии 55 «Почему зимой так рано темнеет?!» на 10 языках для YouTube (09.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🌙 ПОЧЕМУ ЗИМОЙ ТАК РАНО ТЕМНЕЕТ?! Секрет короткого дня | Кот Барсик | Новая серия 55» (подзаголовок «Секрет короткого дня» в названия других языков не входит — вид как в yt54).
# Вид — как yt54.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 54 (tr54.py) и в начале 55 (tr55.py): Why does it get dark so early in winter? /
#   ¿Por qué en invierno oscurece tan pronto? / Por que no inverno escurece tão cedo? / सर्दी में इतनी जल्दी अँधेरा क्यों हो जाता है? / Warum wird es im Winter so früh dunkel? /
#   Pourquoi il fait nuit si tôt en hiver ? / لماذا يأتي الظلام مبكرا في الشتاء؟ / 冬は、どうして、はやく、くらくなるの？ / Kışın hava neden erken kararır? / Kenapa musim dingin cepat gelap?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (senter, pendek, reflektor: знак нужен только голосу).
# Слова — как в tr55.py: фонарь = flashlight / linterna / lanterna / टॉर्च / Taschenlampe / lampe / مصباح / ライト / fener / senter; Земля = Earth / Tierra / Terra / धरती / Erde / Terre / الأرض /
#   ちきゅう / Dünya / Bumi; ёлка в загадке = fir tree / abeto / pinheiro / देवदार / Tanne / sapin / الصنوبرة / もみの木 / çam / pohon cemara; светоотражатель = reflector / reflectante / refletor /
#   रिफ़्लेक्टर / Reflektor / bande réfléchissante / العاكس / はんしゃざい / reflektör / reflektor. Игра «Длинный день или короткий?» — как в tr55.py.
# Безопасность — как в репликах: зимой гуляем со взрослыми и носим светоотражатель.
# Последний вопрос — название 56-й: Why does the little bell ring? / ¿Por qué suena la campanita? / Por que o sininho toca? / घंटी क्यों बजती है? / Warum klingelt das Glöckchen? /
#   Pourquoi la clochette sonne ? / لماذا يرن الجرس؟ / ベルは、どうして、なるの？ / Zil neden çalar? / Kenapa lonceng berbunyi?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt55.py печатает обе длины; 🌙 в UTF-16 — 2 знака).
#   Полный вопрос влез в en, pt, fr (99/100), ar, ja, tr, id. Не влез — сокращено: es «¿POR QUÉ OSCURECE TAN PRONTO?!» (полный «¿POR QUÉ EN INVIERNO OSCURECE TAN PRONTO?!» — 105/106);
#   de «WARUM IM WINTER SO FRÜH DUNKEL?!» (полный «WARUM WIRD ES IM WINTER SO FRÜH DUNKEL?!» — 103/104); hi «ठंड में जल्दी अँधेरा क्यों?!» (полный «सर्दी में इतनी जल्दी अँधेरा क्यों हो जाता है?!» —
#   117/118; «सर्दी में जल्दी अँधेरा क्यों?!» — 101/102, поэтому ठंड).
#   В описаниях вопрос полный, как в репликах.
YT = {
 'en': {'title': "🌙 WHY DOES IT GET DARK SO EARLY IN WINTER?! | Barsik the Cat | Cartoon for Kids | Episode 55",
        'desc': ("🌙 Topa runs to his friends — and trips: it's completely dark! And they only just had lunch. Why does it get dark so early in winter?\n\n"
                 "Three guesses: the sun froze and went to sleep (Ron), clouds covered the sun (Topa), in winter the sun's walk across the sky is very short (Filya). "
                 "At home Pik takes a flashlight — that's the sun — and a ball is the Earth: the Earth spins, where the flashlight shines it's day, and on the other side it's night; the sun doesn't freeze and always shines. "
                 "Clouds make the day gray, but it gets dark early even without clouds. "
                 "Riddles about the sun and a fir tree — Ron answers “Topa” and “my collar”. "
                 "Pik draws the sun in summer and in winter: in summer its path across the sky is high and long, in winter it's low and short — the Earth is tilted, and in winter our part of it turns away from the sun. "
                 "The shortest day is at the end of December, and then the days grow; in the north there are cities where the sun doesn't come up for more than a month in winter, and in Australia it's summer now. "
                 "In winter we go out with grown-ups and wear a reflector; the game “Long day or short day?”. "
                 "And why does the little bell ring?\n\n"
                 "A kind educational cartoon for kids about winter, short days and the sun.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #learningforkids")},
 'es': {'title': "🌙 ¿POR QUÉ OSCURECE TAN PRONTO?! | Barsik el Gato | Dibujos animados para niños | Episodio 55",
        'desc': ("🌙 Topa corre hacia sus amigos… ¡y tropieza: está todo oscuro! Y eso que acaban de almorzar. ¿Por qué en invierno oscurece tan pronto?\n\n"
                 "Tres ideas: el sol se heló y se fue a dormir (Ron), las nubes taparon el sol (Topa), en invierno el sol camina poco por el cielo (Filya). "
                 "En casa, Pik toma una linterna —es el sol— y una pelota es la Tierra: la Tierra gira; donde da la luz es de día, y del otro lado, de noche; el sol no se hiela y siempre brilla. "
                 "Las nubes hacen gris el día, pero oscurece pronto aunque no haya nubes. "
                 "Adivinanzas sobre el sol y el abeto: Ron responde «Topa» y «mi collar». "
                 "Pik dibuja el sol en verano y en invierno: en verano su camino por el cielo es alto y largo; en invierno, bajo y corto. La Tierra está inclinada, y en invierno nuestro lado no mira al sol. "
                 "El día más corto es a fines de diciembre, y luego los días crecen; en el norte hay ciudades donde el sol no sale en invierno durante más de un mes, y en Australia ahora es verano. "
                 "En invierno salimos con adultos y llevamos reflectante; el juego «¿Día largo o día corto?». "
                 "¿Y por qué suena la campanita?\n\n"
                 "Dibujos animados educativos para niños sobre el invierno, los días cortos y el sol.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "🌙 POR QUE NO INVERNO ESCURECE TÃO CEDO?! | Barsik o Gato | Desenho animado infantil | Episódio 55",
        'desc': ("🌙 O Topa corre até os amigos — e tropeça: tá tudo escuro! E eles mal almoçaram. Por que no inverno escurece tão cedo?\n\n"
                 "Três palpites: o sol gelou e foi dormir (Ron), as nuvens taparam o sol (Topa), no inverno o sol anda pouquinho no céu (Filya). "
                 "Em casa, o Pik pega uma lanterna — é o sol — e uma bola é a Terra: a Terra gira; onde a luz bate é dia, e do outro lado é noite; o sol não gela e sempre brilha. "
                 "As nuvens deixam o dia cinza, mas escurece cedo mesmo sem nuvem. "
                 "Adivinhas sobre o sol e o pinheiro: o Ron responde “o Topa” e “minha coleira”. "
                 "O Pik desenha o sol no verão e no inverno: no verão o caminho dele no céu é alto e longo; no inverno, baixo e curto. A Terra é inclinada, e no inverno o nosso lado se afasta do sol. "
                 "O dia mais curto é no fim de dezembro, e depois os dias crescem; no norte há cidades onde o sol não nasce por mais de um mês no inverno, e na Austrália agora é verão. "
                 "No inverno a gente passeia com adultos e usa refletor; brincadeira “Dia longo ou dia curto?”. "
                 "E por que o sininho toca?\n\n"
                 "Desenho educativo para crianças sobre o inverno, os dias curtos e o sol.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "🌙 ठंड में जल्दी अँधेरा क्यों?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 55",
        'desc': ("🌙 टोपा दौड़कर दोस्तों के पास आता है — और लड़खड़ा जाता है: बिल्कुल अँधेरा है! और अभी तो खाना खाया था। सर्दी में इतनी जल्दी अँधेरा क्यों हो जाता है?\n\n"
                 "तीन अंदाज़े: सूरज ठंड से जम गया और सोने चला गया (रॉन), बादलों ने सूरज ढक दिया (टोपा), सर्दी में सूरज आसमान में कम देर चलता है (फ़िल्या)। "
                 "घर में पिक टॉर्च लेता है — ये सूरज है — और गेंद धरती है: धरती घूमती है, जहाँ टॉर्च चमकती है वहाँ दिन, दूसरी तरफ़ रात; सूरज न जमता है और हमेशा चमकता है। "
                 "बादल दिन को स्लेटी बनाते हैं, पर बादलों के बिना भी जल्दी अँधेरा होता है। "
                 "सूरज और देवदार की पहेलियाँ — रॉन जवाब देता है “टोपा” और “मेरा पट्टा”। "
                 "पिक गर्मी और सर्दी का सूरज बनाता है: गर्मी में आसमान में उसका रास्ता ऊँचा और लंबा, सर्दी में नीचा और छोटा — धरती झुकी हुई है, और सर्दी में हमारा हिस्सा सूरज से मुँह फेर लेता है। "
                 "सबसे छोटा दिन दिसंबर के आख़िर में होता है, फिर दिन बढ़ते हैं; उत्तर में ऐसे शहर हैं जहाँ सर्दी में एक महीने से ज़्यादा सूरज नहीं उगता, और ऑस्ट्रेलिया में अभी गर्मी है। "
                 "सर्दी में हम बड़ों के साथ घूमते हैं और रिफ़्लेक्टर पहनते हैं; खेल “लंबा दिन या छोटा दिन?”। "
                 "और घंटी क्यों बजती है?\n\n"
                 "सर्दी, छोटे दिनों और सूरज के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "🌙 WARUM IM WINTER SO FRÜH DUNKEL?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 55",
        'desc': ("🌙 Topa rennt zu seinen Freunden – und stolpert: Es ist ganz dunkel! Dabei haben sie gerade erst zu Mittag gegessen. Warum wird es im Winter so früh dunkel?\n\n"
                 "Drei Ideen: Die Sonne ist gefroren und schlafen gegangen (Ron), Wolken haben die Sonne zugedeckt (Topa), im Winter geht die Sonne nur kurz über den Himmel (Filya). "
                 "Zu Hause nimmt Pik eine Taschenlampe – das ist die Sonne – und ein Ball ist die Erde: Die Erde dreht sich, wo die Lampe hinscheint, ist Tag, auf der anderen Seite Nacht; die Sonne friert nicht und scheint immer. "
                 "Wolken machen den Tag grau, aber es wird auch ohne Wolken früh dunkel. "
                 "Rätsel über die Sonne und die Tanne – Ron antwortet „Topa“ und „mein Halsband“. "
                 "Pik malt die Sonne im Sommer und im Winter: Im Sommer ist ihr Weg am Himmel hoch und lang, im Winter tief und kurz – die Erde steht schief, und im Winter dreht sich unser Teil von der Sonne weg. "
                 "Der kürzeste Tag ist Ende Dezember, danach werden die Tage länger; im Norden gibt es Städte, wo die Sonne im Winter über einen Monat lang nicht aufgeht, und in Australien ist jetzt Sommer. "
                 "Im Winter gehen wir mit Erwachsenen raus und tragen einen Reflektor; das Spiel „Langer Tag oder kurzer Tag?“. "
                 "Und warum klingelt das Glöckchen?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Winter, kurze Tage und die Sonne.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "🌙 POURQUOI IL FAIT NUIT SI TÔT EN HIVER ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 55",
        'desc': ("🌙 Topa court vers ses amis… et trébuche : il fait tout noir ! Et pourtant, ils viennent juste de déjeuner. Pourquoi il fait nuit si tôt en hiver ?\n\n"
                 "Trois idées : le soleil a gelé et il est allé dormir (Ron), les nuages ont caché le soleil (Topa), en hiver, le soleil se promène très peu dans le ciel (Filya). "
                 "À la maison, Pik prend une lampe – c'est le soleil – et un ballon, c'est la Terre : la Terre tourne ; là où la lampe éclaire, c'est le jour, et de l'autre côté, la nuit ; le soleil ne gèle pas et brille toujours. "
                 "Les nuages rendent le jour gris, mais il fait nuit tôt même sans nuages. "
                 "Des devinettes sur le soleil et le sapin : Ron répond « Topa » et « mon collier ». "
                 "Pik dessine le soleil en été et en hiver : l'été, son chemin dans le ciel est haut et long ; l'hiver, bas et court. La Terre est penchée, et l'hiver, notre côté se détourne du soleil. "
                 "Le jour le plus court, c'est fin décembre, puis les jours grandissent ; dans le Nord, il y a des villes où le soleil ne se lève pas pendant plus d'un mois en hiver, et en Australie, c'est l'été. "
                 "L'hiver, on sort avec les adultes et on porte une bande réfléchissante ; le jeu « Jour long, ou jour court ? ». "
                 "Et pourquoi la clochette sonne ?\n\n"
                 "Un dessin animé éducatif pour enfants sur l'hiver, les jours courts et le soleil.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "🌙 لماذا يأتي الظلام مبكرا في الشتاء؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 55",
        'desc': ("🌙 توبا يركض نحو أصدقائه… ويتعثر: الظلام شديد! مع أنهم تغدوا للتو. لماذا يأتي الظلام مبكرا في الشتاء؟\n\n"
                 "ثلاث أفكار: الشمس تجمدت وذهبت لتنام (رون)، الغيوم غطت الشمس (توبا)، في الشتاء تمشي الشمس في السماء قليلا (فيليا). "
                 "في البيت يأخذ بيك مصباحا، فهو الشمس، والكرة هي الأرض: الأرض تدور، وحيث يضيء المصباح نهار، وفي الجهة الأخرى ليل؛ والشمس لا تتجمد وتضيء دائما. "
                 "الغيوم تجعل النهار رماديا، لكن الظلام يأتي مبكرا حتى بلا غيوم. "
                 "ألغاز عن الشمس والصنوبرة، ورون يجيب «توبا» و«طوقي». "
                 "بيك يرسم الشمس في الصيف والشتاء: في الصيف طريقها في السماء عال وطويل، وفي الشتاء منخفض وقصير، فالأرض مائلة، وفي الشتاء تبتعد جهتنا عن الشمس. "
                 "أقصر يوم في آخر ديسمبر، ثم تطول الأيام؛ وفي الشمال مدن لا تشرق فيها الشمس شتاء أكثر من شهر، وفي أستراليا الآن صيف. "
                 "في الشتاء نتمشى مع الكبار ونضع العاكس؛ ولعبة «يوم طويل أم قصير؟». "
                 "ولماذا يرن الجرس؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الشتاء والأيام القصيرة والشمس، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "🌙 冬は、どうして、はやく、くらくなるの？！ | ねこのバルシク | 子供向けアニメ | 第55話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🌙 トパが、ともだちのところへ走ってきて、つまずいちゃった。まっくら！おひるごはんを、たべたばかりなのに。冬は、どうして、はやく、くらくなるのでしょう？ "
                 "考えは三つ：お日さまがこおって、ねちゃった（ロン）、くもが、お日さまをかくした（トパ）、冬のお日さまは、おそらをちょっとしかあるかない（フィーリャ）。"
                 "おうちで、ピクがライトをもってきます。ライトはお日さま、ボールはちきゅう。ちきゅうはまわっていて、ライトがてらすところは昼、はんたいがわは夜。お日さまは、こおらないし、いつもひかっています。"
                 "くもがあると、昼がはいいろになるけれど、くもがなくても、はやくくらくなります。"
                 "お日さまと、もみの木のなぞなぞ。ロンのこたえは「トパ」と「ぼくのくびわ」。"
                 "ピクが、夏と冬のお日さまをかきます：夏は、おそらの道がたかくてながい。冬は、ひくくてみじかい。ちきゅうはかたむいていて、冬は、ぼくらのところが、お日さまからそっぽをむくのです。"
                 "いちばんみじかい昼は十二月のおわり。そのあと、昼がのびていきます。北には、冬にお日さまがひとつきいじょう出ない町があり、オーストラリアは、いま夏。"
                 "冬は、おとなといっしょにあそんで、はんしゃざいをつけよう。「昼はながい？みじかい？」ゲーム。"
                 "では、ベルは、どうして、なるのでしょう？\n\n"
                 "冬と、みじかい昼と、お日さまについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "🌙 KIŞIN HAVA NEDEN ERKEN KARARIR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 55",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🌙 Topa arkadaşlarına koşuyor ve tökezliyor: her yer karanlık! Daha yeni öğle yemeği yediler. Kışın hava neden erken kararır?\n\n"
                 "Üç tahmin: güneş dondu ve uyumaya gitti (Ron), bulutlar güneşi kapattı (Topa), kışın güneş gökte az yürür (Filya). "
                 "Evde Pik bir fener alıyor — bu güneş — top da Dünya: Dünya döner, fenerin vurduğu yer gündüz, öbür yan gece; güneş donmaz ve hep parlar. "
                 "Bulutlar günü gri yapar, ama bulut olmasa da hava erken kararır. "
                 "Güneş ve çam bilmeceleri — Ron “Topa” ve “benim tasmam” diye cevap veriyor. "
                 "Pik yazın ve kışın güneşi çiziyor: yazın gökteki yolu yüksek ve uzun, kışın alçak ve kısa — Dünya eğik durur, kışın bizim taraf güneşten uzaklaşır. "
                 "En kısa gün aralık sonunda, sonra günler uzar; kuzeyde kışın bir aydan fazla güneşin doğmadığı şehirler var, Avustralya'da ise şimdi yaz. "
                 "Kışın büyüklerle geziyoruz ve reflektör takıyoruz; “Gün uzun mu, kısa mı?” oyunu. "
                 "Peki zil neden çalar?\n\n"
                 "Kış, kısa günler ve güneş hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış")},
 'id': {'title': "🌙 KENAPA MUSIM DINGIN CEPAT GELAP?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 55",
        'desc': ("🌙 Topa berlari ke teman-temannya — dan tersandung: gelap sekali! Padahal mereka baru makan siang. Kenapa musim dingin cepat gelap?\n\n"
                 "Tiga tebakan: matahari membeku dan pergi tidur (Ron), awan menutupi matahari (Topa), di musim dingin matahari cuma sebentar di langit (Filya). "
                 "Di rumah Pik mengambil senter — itu mataharinya — dan bola adalah Bumi: Bumi berputar, yang kena sinar senter itu siang, sisi lainnya malam; matahari tidak membeku dan selalu bersinar. "
                 "Awan membuat siang jadi kelabu, tapi tanpa awan pun tetap cepat gelap. "
                 "Teka-teki tentang matahari dan pohon cemara — Ron menjawab “Topa” dan “kalungku”. "
                 "Pik menggambar matahari di musim panas dan musim dingin: di musim panas jalannya di langit tinggi dan panjang, di musim dingin rendah dan pendek — Bumi agak miring, dan di musim dingin bagian kita membelakangi matahari. "
                 "Hari paling pendek ada di akhir Desember, lalu siang bertambah panjang; di utara ada kota yang mataharinya tidak terbit lebih dari sebulan di musim dingin, dan di Australia sekarang musim panas. "
                 "Di musim dingin kita jalan-jalan bersama orang dewasa dan memakai reflektor; permainan “Siang panjang atau pendek?”. "
                 "Lalu kenapa lonceng berbunyi?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang musim dingin, siang yang pendek, dan matahari.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
