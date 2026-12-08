# Названия и описания серии 53 «Как рыбки зимуют подо льдом?!» на 10 языках для YouTube (08.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🐟 КАК РЫБКИ ЗИМУЮТ ПОДО ЛЬДОМ?! Секрет ледяной крышки | Кот Барсик | Новая серия 53» (подзаголовок «Секрет ледяной крышки» в названия других языков не входит — вид как в yt52).
# Вид — как yt52.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 52 (tr52.py) и в начале 53 (tr53.py): How do fish spend the winter under the ice? /
#   ¿Cómo viven los peces bajo el hielo? / Como os peixes vivem sob o gelo? / मछलियाँ बर्फ़ के नीचे सर्दी कैसे बिताती हैं? / Wie überwintern Fische unter dem Eis? /
#   Comment les poissons passent l'hiver sous la glace ? / كيف تقضي الأسماك الشتاء تحت الجليد؟ / おさかなは、こおりの下で、どうしてるの？ / Balıklar buz altında nasıl yaşar? /
#   Bagaimana ikan melewati musim dingin di bawah es?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — «jendela» без «é» (знак нужен только голосу).
# Слова — как в tr53.py: лёд-КРЫШКА = lid / tapa / tampa / ढक्कन / Deckel / couvercle / غطاء / ふた / kapak / tutup; снег-ОДЕЯЛО = blanket / manta / cobertor / कंबल / Decke /
#   couverture / بطانية / おふとん / yorgan / selimut; рыбки ДРЕМЛЮТ = doze / dormitan / cochilam / झपकी लेती हैं / dösen / sommeillent / تغفو / うとうと / uyuklar / mengantuk;
#   ОКОШКО ВО ЛЬДУ = window in the ice / ventanita en el hielo / janelinha no gelo / बर्फ़ में खिड़की / Fenster im Eis / fenêtre dans la glace / نافذة في الجليد / こおりのまど /
#   buzda pencere / jendela di es; рыбки-ледышки = little ice fish / pececitos de hielo / peixinhos de gelo / बर्फ़ की मछलियाँ / Eisfischlein / poissons-glaçons / أسماك من الجليد /
#   こおりのおさかな / buz balık / ikan es; hi: лёд — बर्फ़, снег — स्नो. Игра «Замёрзнет или не замёрзнет?» — как в tr53.py.
# Безопасность — дословно, как в репликах: на лёд прудов и рек не выходить, смотреть только с берега и только со взрослыми.
# Последний вопрос — название 54-й: Why do cheeks turn red in the cold? / ¿Por qué el frío pone rojas las mejillas? / Por que as bochechas ficam vermelhas no frio? / ठंड में गाल लाल क्यों हो जाते हैं? /
#   Warum werden die Wangen bei Frost rot? / Pourquoi les joues rougissent quand il gèle ? / لماذا تحمر الخدود في البرد؟ / さむいと、どうして、ほっぺがあかくなるの？ /
#   Soğukta yanaklar neden kızarır? / Kenapa pipi jadi merah saat dingin?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt53.py печатает обе длины; 🐟 в UTF-16 — 2 знака).
#   Полный вопрос не влез: es → «¿CÓMO VIVE EL PEZ BAJO EL HIELO?!» (с «VIVEN LOS PECES» — 100, в UTF-16 101), de → «… UNTERM EIS?!» (с «UNTER DEM» — 101, в UTF-16 102),
#   fr → «COMMENT VIT LE POISSON SOUS LA GLACE ?!» (полный — 112), hi → «बर्फ़ के नीचे मछलियाँ कैसे?!» (полный — 116), id → «BAGAIMANA IKAN HIDUP DI BAWAH ES?!» (полный — 112).
#   В описаниях вопрос полный, как в репликах.
YT = {
 'en': {'title': "🐟 HOW DO FISH SPEND THE WINTER UNDER THE ICE?! | Barsik the Cat | Cartoon for Kids | Episode 53",
        'desc': ("🐟 Filya runs to the pond to call the fish — and falls down! The pond is white, the ice is thick, and the fish are nowhere to be seen. How do fish spend the winter under the ice?\n\n"
                 "Three guesses: the fish froze and turned into little ice fish (Ron), they flew away south like birds (Topa), they're sleeping at the bottom, like Topa in his den (Filya). "
                 "In the kitchen there's a bowl of water that stood out in the cold all night: ice on top, water underneath — a pond freezes only from the top. "
                 "Ice is lighter than water and floats like a lid, and the snow on the ice is like a fluffy blanket. Fish have no wings, and they can't swim out of the pond. "
                 "Pik draws the pond: in winter the water at the bottom is the warmest — that's where the fish spend the winter. They don't sleep, they doze: they swim slowly and hardly eat. "
                 "Fish breathe air from the water — grown-ups make windows in the ice. Frogs sleep in the mud, and the sea rarely freezes. "
                 "The game “Will it freeze or not?” and the most important rule: don't go out on the ice of ponds and rivers — look only from the shore, and only with grown-ups. "
                 "And why do cheeks turn red in the cold?\n\n"
                 "A kind educational cartoon for kids about winter, ice and fish.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #fish #learningforkids")},
 'es': {'title': "🐟 ¿CÓMO VIVE EL PEZ BAJO EL HIELO?! | Barsik el Gato | Dibujos animados para niños | Episodio 53",
        'desc': ("🐟 Filya corre al estanque a llamar a los peces… ¡y se cae! El estanque está blanco, el hielo es grueso y no se ven los peces. ¿Cómo viven los peces bajo el hielo?\n\n"
                 "Tres ideas: los peces se congelaron y son pececitos de hielo (Ron), se fueron volando al sur como los pájaros (Topa), duermen en el fondo, como Topa en su cueva (Filya). "
                 "En la cocina hay un tazón con agua que pasó toda la noche afuera, con helada: arriba hay hielo y abajo, agua; el estanque solo se congela por arriba. "
                 "El hielo pesa menos que el agua y flota como una tapa, y la nieve sobre el hielo es como una manta suave. Los peces no tienen alas y no pueden salir del estanque. "
                 "Pik dibuja el estanque: en invierno, el agua más tibia está en el fondo, y allí pasan el invierno los peces. No duermen, dormitan: nadan despacio y casi no comen. "
                 "Los peces respiran el aire del agua, y los adultos hacen ventanitas en el hielo. Las ranas duermen en el lodo, y el mar casi nunca se congela. "
                 "El juego «¿Se congela o no se congela?» y la regla más importante: no salgan al hielo de estanques y ríos; miren solo desde la orilla y solo con adultos. "
                 "¿Y por qué el frío pone rojas las mejillas?\n\n"
                 "Dibujos animados educativos para niños sobre el invierno, el hielo y los peces.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "🐟 COMO OS PEIXES VIVEM SOB O GELO?! | Barsik o Gato | Desenho animado infantil | Episódio 53",
        'desc': ("🐟 O Filya corre pro lago pra chamar os peixes — e cai! O lago está branco, o gelo é grosso, e não dá pra ver os peixes. Como os peixes vivem sob o gelo?\n\n"
                 "Três palpites: os peixes congelaram e viraram peixinhos de gelo (Ron), voaram pro sul como os passarinhos (Topa), dormem no fundo, como o Topa na toca (Filya). "
                 "Na cozinha tem uma tigela de água que ficou a noite toda no frio: em cima, gelo; embaixo, água — o lago só congela por cima. "
                 "O gelo é mais leve que a água e boia como uma tampa, e a neve no gelo é como um cobertor fofinho. Peixe não tem asa, e do lago não dá pra sair. "
                 "O Pik desenha o lago: no inverno, a água do fundo é a mais quentinha — é lá que os peixes passam o inverno. Eles não dormem, cochilam: nadam devagar e quase não comem. "
                 "Os peixes respiram o ar da água — os adultos fazem janelinhas no gelo. As rãs dormem no lodo, e o mar quase nunca congela. "
                 "Brincadeira “Congela ou não congela?” e a regra mais importante: não pisem no gelo de lagos e rios; olhem só da margem e só com adultos. "
                 "E por que as bochechas ficam vermelhas no frio?\n\n"
                 "Desenho educativo para crianças sobre o inverno, o gelo e os peixes.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "🐟 बर्फ़ के नीचे मछलियाँ कैसे?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 53",
        'desc': ("🐟 फ़िल्या मछलियों को बुलाने तालाब की ओर दौड़ता है — और गिर जाता है! तालाब सफ़ेद है, बर्फ़ मोटी है, और मछलियाँ दिखती ही नहीं। मछलियाँ बर्फ़ के नीचे सर्दी कैसे बिताती हैं?\n\n"
                 "तीन अंदाज़े: मछलियाँ जमकर बर्फ़ की मछलियाँ बन गईं (रॉन), चिड़ियों की तरह दक्षिण उड़ गईं (टोपा), माँद में टोपा की तरह तले में सो रही हैं (फ़िल्या)। "
                 "रसोई में पानी का कटोरा है, जो पूरी रात बाहर ठंड में रखा था: ऊपर बर्फ़, नीचे पानी — तालाब सिर्फ़ ऊपर से जमता है। "
                 "बर्फ़ पानी से हल्की है और ढक्कन जैसी तैरती है, और बर्फ़ पर पड़ी स्नो नरम कंबल जैसी है। मछलियाँ उड़ नहीं सकतीं, और तालाब से बाहर भी नहीं जा सकतीं। "
                 "पिक तालाब बनाता है: सर्दी में तले का पानी सबसे गरम होता है — वहीं मछलियाँ सर्दी बिताती हैं। वो सोती नहीं, बस झपकी लेती हैं: धीरे-धीरे तैरती हैं और लगभग नहीं खातीं। "
                 "मछलियाँ पानी में घुली हवा से साँस लेती हैं — बड़े लोग बर्फ़ में खिड़कियाँ बनाते हैं। मेंढक कीचड़ में सोते हैं, और समुद्र कम ही जमता है। "
                 "खेल “जमेगा या नहीं जमेगा?” और सबसे ज़रूरी नियम: तालाब और नदी की बर्फ़ पर मत जाना, सिर्फ़ किनारे से और सिर्फ़ बड़ों के साथ देखना। "
                 "और ठंड में गाल लाल क्यों हो जाते हैं?\n\n"
                 "सर्दी, बर्फ़ और मछलियों के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "🐟 WIE ÜBERWINTERN FISCHE UNTERM EIS?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 53",
        'desc': ("🐟 Filya rennt zum Teich, um die Fische zu rufen – und plumps, fällt er hin! Der Teich ist weiß, das Eis ist dick, und die Fische sind nicht zu sehen. Wie überwintern Fische unter dem Eis?\n\n"
                 "Drei Ideen: Die Fische sind gefroren und jetzt Eisfischlein (Ron), sie sind wie die Vögel in den Süden geflogen (Topa), sie schlafen am Grund wie Topa in seiner Höhle (Filya). "
                 "In der Küche steht eine Schüssel Wasser, die die ganze Nacht draußen im Frost stand: oben Eis, unten Wasser – ein Teich friert nur von oben zu. "
                 "Eis ist leichter als Wasser und schwimmt wie ein Deckel, und der Schnee auf dem Eis ist wie eine flauschige Decke. Fische haben keine Flügel und kommen aus dem Teich nicht heraus. "
                 "Pik malt den Teich: Im Winter ist das Wasser am Grund am wärmsten – dort überwintern die Fische. Sie schlafen nicht, sie dösen: Sie schwimmen langsam und fressen fast nichts. "
                 "Fische atmen die Luft aus dem Wasser – Erwachsene machen Fenster ins Eis. Frösche schlafen im Schlamm, und das Meer friert selten zu. "
                 "Das Spiel „Friert es oder friert es nicht?“ und die wichtigste Regel: Geht nicht aufs Eis von Teichen und Flüssen – schaut nur vom Ufer aus und nur mit Erwachsenen. "
                 "Und warum werden die Wangen bei Frost rot?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Winter, das Eis und die Fische.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "🐟 COMMENT VIT LE POISSON SOUS LA GLACE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 53",
        'desc': ("🐟 Filya court à l'étang appeler les poissons… et il tombe ! L'étang est tout blanc, la glace est épaisse, et on ne voit pas les poissons. Comment les poissons passent l'hiver sous la glace ?\n\n"
                 "Trois idées : les poissons ont gelé et sont devenus des poissons-glaçons (Ron), ils se sont envolés vers le sud comme les oiseaux (Topa), ils dorment au fond, comme Topa dans sa tanière (Filya). "
                 "Dans la cuisine, un bol d'eau est resté toute la nuit dehors, dans le froid : en haut, de la glace, en bas, de l'eau ; l'étang ne gèle que par le haut. "
                 "La glace est plus légère que l'eau et flotte comme un couvercle, et la neige sur la glace est comme une couverture toute douce. Les poissons n'ont pas d'ailes et ne peuvent pas sortir de l'étang. "
                 "Pik dessine l'étang : en hiver, l'eau du fond est la plus chaude ; c'est là que les poissons passent l'hiver. Ils ne dorment pas, ils sommeillent : ils nagent lentement et ne mangent presque rien. "
                 "Les poissons respirent l'air qui est dans l'eau, et les adultes font des fenêtres dans la glace. Les grenouilles dorment dans la vase, et la mer gèle rarement. "
                 "Le jeu « Ça gèle ou ça ne gèle pas ? » et la règle la plus importante : n'allez pas sur la glace des étangs et des rivières, regardez seulement depuis le bord, et seulement avec des adultes. "
                 "Et pourquoi les joues rougissent quand il gèle ?\n\n"
                 "Un dessin animé éducatif pour enfants sur l'hiver, la glace et les poissons.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "🐟 كيف تقضي الأسماك الشتاء تحت الجليد؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 53",
        'desc': ("🐟 فيليا يركض إلى البركة لينادي الأسماك… ويقع! البركة بيضاء، والجليد سميك، والأسماك لا تظهر. كيف تقضي الأسماك الشتاء تحت الجليد؟\n\n"
                 "ثلاث أفكار: الأسماك تجمدت وصارت أسماكا من الجليد (رون)، طارت إلى الجنوب مثل الطيور (توبا)، تنام في القاع مثل توبا في كهفه (فيليا). "
                 "في المطبخ وعاء ماء بقي طوال الليل في الصقيع: في الأعلى جليد وفي الأسفل ماء، فالبركة تتجمد من الأعلى فقط. "
                 "الجليد أخف من الماء ويطفو مثل الغطاء، والثلج على الجليد مثل بطانية ناعمة. ليس للأسماك أجنحة، ولا تستطيع الخروج من البركة. "
                 "بيك يرسم البركة: في الشتاء يكون الماء في القاع هو الأدفأ، وهناك تقضي الأسماك الشتاء. لا تنام بل تغفو: تسبح ببطء ولا تأكل تقريبا. "
                 "الأسماك تتنفس الهواء من الماء، والكبار يصنعون نوافذ في الجليد. الضفادع تنام في الطين، والبحر نادرا ما يتجمد. "
                 "لعبة «يتجمد أم لا يتجمد؟» وأهم قاعدة: لا تمشوا على جليد البرك والأنهار، وانظروا إليه من الضفة فقط ومع الكبار فقط. "
                 "ولماذا تحمر الخدود في البرد؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الشتاء والجليد والأسماك، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "🐟 おさかなは、こおりの下でどうしてるの？！ | ねこのバルシク | 子供向けアニメ | 第53話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🐟 フィーリャが、おさかなをよぼうと、いけへ走ってきて、ころんじゃった！いけはまっしろ、こおりはあつくて、おさかなは見えません。おさかなは、こおりの下で、どうしているのでしょう？ "
                 "考えは三つ：おさかなはこおって、こおりのおさかなになった（ロン）、ことりみたいに、みなみへとんでいった（トパ）、あなの中のトパみたいに、そこでねている（フィーリャ）。"
                 "だいどころには、ひとばん、さむいおそとにおいた水のボウル。上はこおり、下は水 — いけは、上だけこおるのです。"
                 "こおりは水よりかるくて、ふたみたいにうかび、こおりの上の雪は、ふわふわのおふとん。おさかなには、はねがないし、いけから出られません。"
                 "ピクがいけをかきます：冬は、そこの水がいちばんあったかい。おさかなは、そこで冬をすごします。ねむっているのではなく、うとうとして、ゆっくりおよぎ、ほとんどたべません。"
                 "おさかなは、水の中のくうきでいきをします — おとなが、こおりにまどをあけます。カエルはどろの中でねむり、うみは、なかなかこおりません。"
                 "「こおる？こおらない？」ゲーム。そして、いちばんだいじなおやくそく：いけや川のこおりにのらないこと。見るのは、きしからだけ、おとなといっしょのときだけ。"
                 "では、さむいと、どうして、ほっぺがあかくなるのでしょう？\n\n"
                 "冬と、こおりと、おさかなについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "🐟 BALIKLAR BUZ ALTINDA NASIL YAŞAR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 53",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🐟 Filya balıkları çağırmak için gölete koşuyor ve düşüyor! Gölet bembeyaz, buz kalın, balıklar hiç görünmüyor. Balıklar buz altında nasıl yaşar?\n\n"
                 "Üç tahmin: balıklar donmuş, buz balık olmuşlar (Ron), kuşlar gibi güneye uçmuşlar (Topa), inindeki Topa gibi dipte uyuyorlar (Filya). "
                 "Mutfakta bütün gece soğukta kalmış bir kase su var: üstte buz, altta su — gölet sadece üstten donar. "
                 "Buz sudan hafiftir ve kapak gibi yüzer, buzun üstündeki kar ise yumuşak bir yorgan gibidir. Balıkların kanadı yoktur, göletten de çıkamazlar. "
                 "Pik göleti çiziyor: kışın en sıcak su dipte olur — balıklar kışı orada geçirir. Uyumazlar, uyuklarlar: yavaş yüzerler ve neredeyse hiç yemezler. "
                 "Balıklar sudaki havayı solur — büyükler buzda pencere açar. Kurbağalar çamurda uyur, deniz ise nadiren donar. "
                 "“Donar mı, donmaz mı?” oyunu ve en önemli kural: gölet ve dere buzuna çıkmayın, sadece kıyıdan ve sadece büyüklerle bakın. "
                 "Peki soğukta yanaklar neden kızarır?\n\n"
                 "Kış, buz ve balıklar hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış #balık")},
 'id': {'title': "🐟 BAGAIMANA IKAN HIDUP DI BAWAH ES?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 53",
        'desc': ("🐟 Filya berlari ke kolam mau memanggil ikan — dan jatuh! Kolamnya putih, esnya tebal, dan ikannya tidak kelihatan. Bagaimana ikan melewati musim dingin di bawah es?\n\n"
                 "Tiga tebakan: ikannya membeku dan jadi ikan es (Ron), terbang ke selatan seperti burung (Topa), tidur di dasar seperti Topa di sarangnya (Filya). "
                 "Di dapur ada mangkuk air yang semalaman ditaruh di luar yang dingin: di atas es, di bawah air — kolam hanya membeku dari atas. "
                 "Es lebih ringan dari air dan mengapung seperti tutup, dan salju di atas es seperti selimut lembut. Ikan tidak punya sayap dan tidak bisa keluar dari kolam. "
                 "Pik menggambar kolam: di musim dingin air di dasar paling hangat — di sanalah ikan melewati musim dingin. Mereka tidak tidur, hanya mengantuk: berenang pelan dan hampir tidak makan. "
                 "Ikan bernapas dengan udara dari air — orang dewasa membuat jendela di es. Katak tidur di lumpur, dan laut jarang membeku. "
                 "Permainan “Membeku atau tidak?” dan aturan paling penting: jangan naik ke es kolam dan sungai, lihat hanya dari tepi dan hanya bersama orang dewasa. "
                 "Lalu kenapa pipi jadi merah saat dingin?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang musim dingin, es, dan ikan.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
