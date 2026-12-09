# Названия и описания серии 54 «Почему на морозе краснеют щёки?!» на 10 языках для YouTube (09.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «😊 ПОЧЕМУ НА МОРОЗЕ КРАСНЕЮТ ЩЁКИ?! Секрет румянца | Кот Барсик | Новая серия 54» (подзаголовок «Секрет румянца» в названия других языков не входит — вид как в yt53).
# Вид — как yt53.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 53 (tr53.py) и в начале 54 (tr54.py): Why do cheeks turn red in the cold? /
#   ¿Por qué el frío pone rojas las mejillas? / Por que as bochechas ficam vermelhas no frio? / ठंड में गाल लाल क्यों हो जाते हैं? / Warum werden die Wangen bei Frost rot? /
#   Pourquoi les joues rougissent quand il gèle ? / لماذا تحمر الخدود في البرد؟ / さむいと、どうして、ほっぺがあかくなるの？ / Soğukta yanaklar neden kızarır? /
#   Kenapa pipi jadi merah saat dingin?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (boneka, teko, pendek: знак нужен только голосу).
# Слова — как в tr54.py: румянец = rosy glow / rubor / rosado / लाली / das Rot / le rose aux joues / الحمرة / あかい色 / kırmızılık / rona merah; мороз = the cold / el frío / o frio / ठंड /
#   der Frost / le froid (quand il gèle) / البرد / さむさ / soğuk / dingin; «мороз» в загадке = Jack Frost / la escarcha / a geada / पाला / der Frost / le givre / الصقيع / しも / kış soğuğu /
#   bunga es; сосудики = blood vessels / venitas / vasinhos / नसें / Adern / vaisseaux / الأوعية / けっかん / damarlar / pembuluh darah; зеркальце = little mirror / espejito / espelhinho /
#   शीशा / Spiegel / miroir / المرآة / かがみ / ayna / cermin; шарф = scarf / bufanda / cachecol / मफ़लर / Schal / écharpe / وشاح / マフラー / atkı / syal. Игра «Покраснеет или не покраснеет?» — как в tr54.py.
# Безопасность — дословно, как в репликах: щека побелела на морозе — сразу домой и к взрослым, снегом не тереть; лапки греть о тёплую чашку, не о горячий чайник.
# Последний вопрос — название 55-й: Why does it get dark so early in winter? / ¿Por qué en invierno oscurece tan pronto? / Por que no inverno escurece tão cedo? /
#   सर्दी में इतनी जल्दी अँधेरा क्यों हो जाता है? / Warum wird es im Winter so früh dunkel? / Pourquoi il fait nuit si tôt en hiver ? / لماذا يأتي الظلام مبكرا في الشتاء؟ /
#   冬は、どうして、はやく、くらくなるの？ / Kışın hava neden erken kararır? / Kenapa musim dingin cepat gelap?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt54.py печатает обе длины; 😊 в UTF-16 — 2 знака).
#   Полный вопрос не влез: es → «¿MEJILLAS ROJAS CON FRÍO? ¿POR QUÉ?!» (полный — 105, в UTF-16 106), pt → «BOCHECHA VERMELHA NO FRIO: POR QUÊ?!» (полный — 105),
#   hi → «ठंड में गाल लाल क्यों?!» (полный — 106), de → «WARUM WERDEN WANGEN BEI FROST ROT?!» (с «DIE» — 102, в UTF-16 103), fr → «POURQUOI LE FROID ROUGIT LES JOUES ?!» (полный — 105).
#   В описаниях вопрос полный, как в репликах.
YT = {
 'en': {'title': "😊 WHY DO CHEEKS TURN RED IN THE COLD?! | Barsik the Cat | Cartoon for Kids | Episode 54",
        'desc': ("😊 Ron runs to Barsik — and plop, into the snow! His cheeks are burning like two tomatoes, and Filya's cheeks are pink too. Why do cheeks turn red in the cold?\n\n"
                 "Three guesses: the cold painted the cheeks with red paint (Ron), it's because we ran (Topa), the cheeks froze (Filya). "
                 "Ron looks in the little mirror and rubs his cheek — the rosy glow doesn't rub off, it's under the skin. "
                 "Topa stands still like a snowman — and his cheeks are still pink: it's not only from running. "
                 "At home the cheeks first burn even more, and then they calm down; we warm our paws on a warm cup, not on a hot kettle. "
                 "Riddles about Jack Frost and a carrot. "
                 "Pik draws cheeks in the cold: the heart pumps warm blood through tiny blood vessels, the cheeks freeze and the body warms them, and the red shows through the thin skin — that's the rosy glow. "
                 "The nose, cheeks and ears freeze first; hares in the north have shorter ears. "
                 "Important: if a cheek turns white in the cold, go home right away and tell the grown-ups, and don't rub it with snow. "
                 "Scarf up high, a hat and mittens; the game “Will it turn red or not?”. "
                 "And why does it get dark so early in winter?\n\n"
                 "A kind educational cartoon for kids about winter, the cold and rosy cheeks.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #learningforkids")},
 'es': {'title': "😊 ¿MEJILLAS ROJAS CON FRÍO? ¿POR QUÉ?! | Barsik el Gato | Dibujos animados para niños | Episodio 54",
        'desc': ("😊 Ron corre hacia Barsik… ¡y plaf, cae en la nieve! Sus mejillas arden como dos tomates, y Filya también tiene las mejillas rosadas. ¿Por qué el frío pone rojas las mejillas?\n\n"
                 "Tres ideas: el frío pintó las mejillas con pintura roja (Ron), es porque corrimos (Topa), las mejillas se helaron (Filya). "
                 "Ron se mira en el espejito y se frota la mejilla: el rubor no se borra, está bajo la piel. "
                 "Topa se queda quieto como un muñeco de nieve, y sus mejillas siguen rosadas: no es solo por correr. "
                 "En casa, las mejillas primero arden todavía más y luego se calman; las patitas se calientan en una taza tibia, no en la tetera caliente. "
                 "Adivinanzas sobre la escarcha y la zanahoria. "
                 "Pik dibuja mejillas con frío: el corazón manda sangre tibia por venitas muy finas, las mejillas se hielan y el cuerpo las calienta, y bajo la piel fina se ve el rojo: ese es el rubor. "
                 "La nariz, las mejillas y las orejas se hielan primero; las liebres del norte tienen orejas más cortas. "
                 "Importante: si una mejilla se pone blanca con el frío, vayan a casa enseguida y avisen a los adultos, y no la froten con nieve. "
                 "Bufanda bien arriba, gorro y guantes; el juego «¿Se pone rojo o no se pone rojo?». "
                 "¿Y por qué en invierno oscurece tan pronto?\n\n"
                 "Dibujos animados educativos para niños sobre el invierno, el frío y las mejillas rosadas.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "😊 BOCHECHA VERMELHA NO FRIO: POR QUÊ?! | Barsik o Gato | Desenho animado infantil | Episódio 54",
        'desc': ("😊 O Ron corre até o Barsik — e tchibum, cai na neve! As bochechas dele ardem como dois tomates, e as do Filya também estão rosadas. Por que as bochechas ficam vermelhas no frio?\n\n"
                 "Três palpites: o frio pintou as bochechas de tinta vermelha (Ron), é porque a gente correu (Topa), as bochechas gelaram (Filya). "
                 "O Ron se olha no espelhinho e esfrega a bochecha — o rosado não sai, ele fica sob a pele. "
                 "O Topa fica parado como um boneco de neve — e as bochechas continuam rosadas: não é só da corrida. "
                 "Em casa, as bochechas primeiro ardem ainda mais e depois se acalmam; as patinhas a gente esquenta numa xícara morna, não na chaleira quente. "
                 "Adivinhas sobre a geada e a cenoura. "
                 "O Pik desenha bochechas no frio: o coração manda sangue quente por vasinhos bem fininhos, as bochechas gelam e o corpo esquenta elas, e sob a pele fina aparece o vermelho — é o rosado. "
                 "Nariz, bochechas e orelhas gelam primeiro; as lebres do norte têm orelhas mais curtas. "
                 "Importante: se a bochecha ficar branca no frio, vá pra casa na hora e avise os adultos, e não esfregue com neve. "
                 "Cachecol lá em cima, gorro e luvas; brincadeira “Fica vermelho ou não fica?”. "
                 "E por que no inverno escurece tão cedo?\n\n"
                 "Desenho educativo para crianças sobre o inverno, o frio e as bochechas rosadas.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "😊 ठंड में गाल लाल क्यों?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 54",
        'desc': ("😊 रॉन दौड़कर बार्सिक के पास आता है — और धप्प से बर्फ़ में! उसके गाल दो टमाटरों जैसे जल रहे हैं, और फ़िल्या के गाल भी गुलाबी हैं। ठंड में गाल लाल क्यों हो जाते हैं?\n\n"
                 "तीन अंदाज़े: ठंड ने गालों को लाल रंग से रंग दिया (रॉन), ये दौड़ने से है (टोपा), गाल जम गए (फ़िल्या)। "
                 "रॉन शीशे में देखता है और गाल रगड़ता है — लाली मिटती नहीं, वो त्वचा के नीचे है। "
                 "टोपा स्नोमैन की तरह चुपचाप खड़ा रहता है — फिर भी गाल गुलाबी हैं: सिर्फ़ दौड़ने से नहीं। "
                 "घर में गाल पहले और ज़्यादा जलते हैं, फिर शांत हो जाते हैं; पंजे गुनगुने कप से गरम करते हैं, गरम केतली से नहीं। "
                 "पाले और गाजर की पहेलियाँ। "
                 "पिक ठंड में गाल बनाता है: दिल पतली नसों में गरम ख़ून भेजता है, गाल ठंडे पड़ते हैं तो शरीर उन्हें गरम करता है, और पतली त्वचा के नीचे लाल रंग दिखता है — यही है लाली। "
                 "नाक, गाल और कान सबसे पहले ठंडे पड़ते हैं; उत्तर के ख़रगोशों के कान छोटे होते हैं। "
                 "ज़रूरी: अगर ठंड में गाल सफ़ेद पड़ जाए, तो तुरंत घर जाओ और बड़ों को बताओ, बर्फ़ से मत रगड़ो। "
                 "मफ़लर ऊपर तक, टोपी, दस्ताने; खेल “लाल होगा या नहीं होगा?”। "
                 "और सर्दी में इतनी जल्दी अँधेरा क्यों हो जाता है?\n\n"
                 "सर्दी, ठंड और गुलाबी गालों के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "😊 WARUM WERDEN WANGEN BEI FROST ROT?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 54",
        'desc': ("😊 Ron rennt zu Barsik – und plumps, liegt er im Schnee! Seine Wangen glühen wie zwei Tomaten, und Filyas Wangen sind auch rosa. Warum werden die Wangen bei Frost rot?\n\n"
                 "Drei Ideen: Der Frost hat die Wangen mit roter Farbe angemalt (Ron), das kommt vom Rennen (Topa), die Wangen sind gefroren (Filya). "
                 "Ron schaut in den Spiegel und reibt seine Wange – das Rot geht nicht ab, es ist unter der Haut. "
                 "Topa steht still wie ein Schneemann – und die Wangen sind trotzdem rosa: Es kommt nicht nur vom Rennen. "
                 "Zu Hause glühen die Wangen erst noch mehr, dann beruhigen sie sich; die Pfoten wärmen wir an einer warmen Tasse, nicht am heißen Teekessel. "
                 "Rätsel über den Frost und die Karotte. "
                 "Pik malt Wangen im Frost: Das Herz pumpt warmes Blut durch ganz dünne Adern, die Wangen frieren und der Körper wärmt sie, und unter der dünnen Haut sieht man das Rot. "
                 "Nase, Wangen und Ohren frieren zuerst; Hasen im Norden haben kürzere Ohren. "
                 "Wichtig: Wenn eine Wange im Frost weiß wird, sofort nach Hause und es den Erwachsenen sagen, und nicht mit Schnee reiben. "
                 "Den Schal hoch, Mütze und Handschuhe; das Spiel „Wird es rot oder wird es nicht rot?“. "
                 "Und warum wird es im Winter so früh dunkel?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Winter, den Frost und rote Wangen.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "😊 POURQUOI LE FROID ROUGIT LES JOUES ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 54",
        'desc': ("😊 Ron court vers Barsik… et plouf, dans la neige ! Ses joues brûlent comme deux tomates, et les joues de Filya sont roses aussi. Pourquoi les joues rougissent quand il gèle ?\n\n"
                 "Trois idées : le froid a peint les joues en rouge (Ron), c'est parce qu'on a couru (Topa), les joues ont gelé (Filya). "
                 "Ron se regarde dans le miroir et frotte sa joue : le rose ne s'efface pas, il est sous la peau. "
                 "Topa reste immobile comme un bonhomme de neige, et ses joues sont quand même roses : ce n'est pas seulement la course. "
                 "À la maison, les joues brûlent d'abord encore plus, puis elles se calment ; on réchauffe ses pattes sur une tasse tiède, pas sur la bouilloire brûlante. "
                 "Des devinettes sur le givre et la carotte. "
                 "Pik dessine des joues quand il gèle : le cœur envoie du sang chaud dans de tout petits vaisseaux, les joues gèlent et le corps les réchauffe, et sous la peau fine, on voit le rouge : voilà le rose aux joues. "
                 "Le nez, les joues et les oreilles gèlent en premier ; les lièvres du Nord ont des oreilles plus courtes. "
                 "Important : si une joue devient blanche dans le froid, vite à la maison, on prévient les adultes, et on ne frotte pas avec de la neige. "
                 "L'écharpe bien haut, le bonnet et les moufles ; le jeu « Ça rougit, ou ça ne rougit pas ? ». "
                 "Et pourquoi il fait nuit si tôt en hiver ?\n\n"
                 "Un dessin animé éducatif pour enfants sur l'hiver, le froid et les joues roses.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "😊 لماذا تحمر الخدود في البرد؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 54",
        'desc': ("😊 رون يركض نحو بارسيك… ويقع في الثلج! خداه يحترقان مثل طماطمتين، وخدا فيليا ورديان أيضا. لماذا تحمر الخدود في البرد؟\n\n"
                 "ثلاث أفكار: البرد لون الخدود بلون أحمر (رون)، هذا لأننا ركضنا (توبا)، الخدود تجمدت (فيليا). "
                 "رون ينظر في المرآة ويفرك خده، لكن الحمرة لا تمسح، فهي تحت الجلد. "
                 "توبا يقف بهدوء مثل رجل الثلج، وخداه ما زالا ورديين: ليس من الركض فقط. "
                 "في البيت تحترق الخدود أولا أكثر، ثم تهدأ؛ ندفئ الكفين على كوب دافئ، لا على إبريق ساخن. "
                 "ألغاز عن الصقيع والجزرة. "
                 "بيك يرسم الخدود في البرد: القلب يرسل الدم الدافئ في أوعية رفيعة، والخدود تبرد فيدفئها الجسم، وتحت الجلد الرقيق يظهر الأحمر، وهذه هي الحمرة. "
                 "الأنف والخدود والأذنان تبرد أولا؛ وأرانب الشمال آذانها أقصر. "
                 "مهم: إذا ابيض الخد في البرد، عودوا إلى البيت فورا وأخبروا الكبار، ولا تفركوه بالثلج. "
                 "الوشاح إلى أعلى، والقبعة والقفازات؛ ولعبة «يحمر أم لا يحمر؟». "
                 "ولماذا يأتي الظلام مبكرا في الشتاء؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الشتاء والبرد والخدود الحمراء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "😊 さむいと、どうして、ほっぺがあかくなるの？！ | ねこのバルシク | 子供向けアニメ | 第54話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "😊 ロンが、バルシクのところへ走ってきて、雪にドスン！ほっぺは、トマトふたつみたいにあつくて、フィーリャのほっぺもピンク。さむいと、どうして、ほっぺがあかくなるのでしょう？ "
                 "考えは三つ：さむさが、ほっぺをあかい色でぬった（ロン）、はしったから（トパ）、ほっぺがこおった（フィーリャ）。"
                 "ロンがかがみを見て、ほっぺをこすっても、あかい色はとれません。ひふの下にあるからです。"
                 "トパがゆきだるまみたいに、じっと立っていても、ほっぺはピンク。はしったからだけではありません。"
                 "おうちでは、ほっぺがはじめはもっとあつくなって、それから、おちつきます。手は、あったかいカップであたためます。あついやかんは、だめ。"
                 "しもと、にんじんのなぞなぞ。"
                 "ピクが、さむいときのほっぺをかきます：しんぞうが、ほそいけっかんに、あったかいちをおくります。ほっぺがひえると、からだがあたためて、うすいひふの下に、あかい色が見えるのです。"
                 "はなと、ほっぺと、みみが、いちばん先にひえます。北のウサギは、みみがみじかいの。"
                 "だいじなおやくそく：さむいとき、ほっぺがしろくなったら、すぐおうちにかえって、おとなにいうこと。雪でこすらないこと。"
                 "マフラーを上まで、ぼうしと手ぶくろも。「あかくなる？ならない？」ゲーム。"
                 "では、冬は、どうして、はやく、くらくなるのでしょう？\n\n"
                 "冬と、さむさと、あかいほっぺについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "😊 SOĞUKTA YANAKLAR NEDEN KIZARIR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 54",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "😊 Ron, Barsik'e koşuyor ve pat, karın içine düşüyor! Yanakları iki domates gibi yanıyor, Filya'nın yanakları da pembe. Soğukta yanaklar neden kızarır?\n\n"
                 "Üç tahmin: soğuk yanakları kırmızı boyayla boyamış (Ron), koştuğumuz için (Topa), yanaklar donmuş (Filya). "
                 "Ron aynaya bakıp yanağını ovuyor — kırmızılık silinmiyor, çünkü derinin altında. "
                 "Topa kardan adam gibi kıpırdamadan duruyor — yanakları yine pembe: sadece koşmaktan değil. "
                 "Evde yanaklar önce daha çok yanıyor, sonra sakinleşiyor; patileri sıcak çaydanlıkla değil, fincanla ısıtırız. "
                 "Kış soğuğu ve havuç bilmeceleri. "
                 "Pik soğukta yanakları çiziyor: kalp ince damarlardan sıcak kan gönderir, yanaklar üşüyünce vücut onları ısıtır, ince derinin altından kırmızı görünür — işte kırmızılık bu. "
                 "Burun, yanaklar ve kulaklar ilk üşür; kuzeydeki tavşanların kulakları daha kısadır. "
                 "Önemli: soğukta yanak beyazlarsa hemen eve gidin ve büyüklere söyleyin, karla ovmayın. "
                 "Atkı yukarı, bere, eldiven; “Kızarır mı, kızarmaz mı?” oyunu. "
                 "Peki kışın hava neden erken kararır?\n\n"
                 "Kış, soğuk ve kırmızı yanaklar hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış")},
 'id': {'title': "😊 KENAPA PIPI JADI MERAH SAAT DINGIN?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 54",
        'desc': ("😊 Ron berlari ke Barsik — dan bruk, jatuh ke salju! Pipinya panas seperti dua tomat, dan pipi Filya juga merah muda. Kenapa pipi jadi merah saat dingin?\n\n"
                 "Tiga tebakan: udara dingin mewarnai pipi dengan cat merah (Ron), karena kita berlari (Topa), pipinya membeku (Filya). "
                 "Ron melihat ke cermin dan menggosok pipinya — rona merah tidak bisa dihapus, karena ada di bawah kulit. "
                 "Topa berdiri diam seperti boneka salju — pipinya tetap merah muda: bukan cuma karena lari. "
                 "Di rumah, pipi awalnya makin panas, lalu tenang lagi; tangan dihangatkan di cangkir hangat, bukan di teko panas. "
                 "Teka-teki tentang bunga es dan wortel. "
                 "Pik menggambar pipi saat dingin: jantung mengalirkan darah hangat lewat pembuluh darah yang tipis, pipi membeku dan tubuh menghangatkannya, dan di bawah kulit yang tipis terlihat warna merah — itulah rona merah. "
                 "Hidung, pipi, dan telinga membeku duluan; kelinci di utara punya telinga lebih pendek. "
                 "Penting: kalau saat dingin pipi jadi putih, langsung pulang dan bilang ke orang dewasa, jangan digosok pakai salju. "
                 "Syal dinaikkan, topi, sarung tangan; permainan “Jadi merah atau tidak?”. "
                 "Lalu kenapa musim dingin cepat gelap?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang musim dingin, udara dingin, dan pipi merah.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
