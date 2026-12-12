# Названия и описания серии 60 «Почему птички зимой круглые?!» на 10 языках для YouTube (12.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🐦 ПОЧЕМУ ПТИЧКИ ЗИМОЙ КРУГЛЫЕ?! Секрет пушистых пёрышек | Кот Барсик | Новая серия 60» (подзаголовок «Секрет пушистых пёрышек» в названия других языков не входит — вид как в yt54–59).
# Вид — как yt59.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 59 (tr59.py) и в начале 60 (tr60.py): Why are birds round in winter? /
#   ¿Por qué los pajaritos son redondos en invierno? / Por que os passarinhos ficam redondos no inverno? / सर्दी में चिड़ियाँ गोल क्यों होती हैं? / Warum sind Vögel im Winter rund? /
#   Pourquoi les oiseaux sont ronds en hiver ? / لماذا تكون العصافير مستديرة في الشتاء؟ / とりは、どうして、冬に、まるいの？ / Kuşlar kışın neden yuvarlak? / Kenapa burung bulat di musim dingin?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr60.py: воробей = sparrow / gorrión / pardal / गौरैया / Spatz / moineau / العصفور الدوري / スズメ / serçe / burung gereja (Чирик — Chirik, チリク, تشيريك, चिरिक);
#   пёрышки = feathers / plumitas / peninhas / पंख / Federn / plumes / الريش / はね / tüyler / bulu; пух = down / plumón / pluma / रोएँ / Daunen / duvet / الزغب / うもう / kuş tüyü / bulu halus;
#   распушиться = fluff up / esponjarse / estufar as peninhas / पंख फुलाना / sich aufplustern / gonfler ses plumes / نفش ريشه / ふくらむ / tüylerini kabartmak / mengembangkan bulu;
#   воздух = air / aire / ar / हवा / Luft / air / الهواء / くうき / hava / udara; «держит тепло» = keeps the warmth in / guarda el calor / guarda o calor / गरमी रोके रखती है / hält die Wärme /
#   garde la chaleur / يحفظ الدفء / あったかさを ためる / sıcaklığı tutar / menahan hangat; шубка = fur coat / abrigo / casaco / कोट / Pelz / manteau / فرو / コート / kürk / mantel;
#   пуховая подушка = down pillow / almohada de plumón / travesseiro de pluma / रोएँ वाला तकिया / Daunenkissen / oreiller en duvet / وسادة الريش / うもうの まくら / kuş tüyü yastık / bantal bulu;
#   пуховая куртка = down jacket / abrigo de plumón / jaqueta de pluma / रोएँ वाली जैकेट / Daunenjacke / doudoune / سترة الريش / うもうの ジャケット / kuş tüyü mont / jaket bulu;
#   кормушка = bird feeder / comedero / comedouro / दाना-घर / Futterhäuschen / mangeoire / مغذية العصافير / えさ台 / kuş yemliği / tempat makan burung;
#   семечки = seeds / semillas / sementes / बीज / Sonnenblumenkerne / graines de tournesol / البذور / ひまわりの たね / çekirdek / biji bunga matahari. Игра «Греет или не греет?» — как в tr60.py.
# Забота и безопасность — как в репликах: птичек зимой не пугаем, смотрим тихо, издалека; кормушку делаем вместе с мамой или папой; семечки — не жареные и не солёные; хлеб птичкам вреден
#   (живот болит); кашу нельзя (замёрзнет); на морозе железо не лижут.
# Последний вопрос — название 61-й: Why does your tongue stick to metal in the frost? / ¿Por qué la lengua se pega al metal cuando hiela? / Por que a língua gruda no metal no frio? /
#   ठंड में जीभ लोहे से क्यों चिपक जाती है? / Warum bleibt die Zunge bei Frost am Metall kleben? / Pourquoi la langue colle au métal quand il gèle ? / لماذا يلتصق اللسان بالحديد في الصقيع؟ /
#   べろは、どうして、さむいと、てつに、くっつくの？ / Ayazda dil neden demire yapışır? / Kenapa lidah menempel di besi saat dingin?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt60.py печатает обе длины; 🐦 — 1 знак по len() и 2 в UTF-16). Полный вопрос с номером влез в en, de, ar, ja, tr, id (id — ровно 100).
#   es, pt, hi, fr — полный вопрос с номером не влезает (113, 110, 111, 103 в UTF-16): по правилу навыка дубляжа «не влезает — без номера» (так же делает trTitle) номер убран,
#   вопрос оставлен целиком, слово в слово как в репликах и в конце 59.
YT = {
 'en': {'title': "🐦 WHY ARE BIRDS ROUND IN WINTER?! | Barsik the Cat | Cartoon for Kids | Episode 60",
        'desc': ("🐦 Topa runs to Barsik — and falls right into a snowdrift! Boom! And who's sitting there? Chirik the sparrow — so, so round, like a little ball. Why are birds round in winter?\n\n"
                 "Three guesses: Chirik ate too much porridge (Ron), birds get fat for winter like bears (Topa), Chirik fluffed up like a fur coat (Filya). "
                 "Chirik hops as lightly as a bit of fluff — so it's not the porridge; in winter it's hard for birds to find food. And birds don't sleep through winter like bears: they fly and look for food every day. "
                 "Filya finds a soft, fluffy feather. At home, Pik draws a bird in summer and in winter: the dotted line inside shows the same little bird — in winter it puts on its feathers like a fur coat. "
                 "In the frost a bird fluffs up its feathers, and air gathers between them. The air keeps the warmth in, like a blanket — just like Filya's fluffy fur, Topa's blanket and mom's down jacket. "
                 "The experiment: two cups of warm tea, one under a down pillow. Half an hour later the open cup has cooled down, and the one under the pillow is still warm! Riddles about the sparrow and about feathers. "
                 "In the evening Chirik is even rounder: a bird hides its feet and beak in its feathers, and birds sit close together — it's warmer together. "
                 "We never scare birds in winter — we watch quietly, from far away. We make a bird feeder together with mom or dad: seeds, just not roasted and not salted; no bread (it gives birds a tummy ache) and no porridge (it freezes). The game “Warm or not warm?”. "
                 "Ron wants to lick a shiny metal shovel — stop! We never lick metal in the frost. "
                 "And why does your tongue stick to metal in the frost?\n\n"
                 "A kind educational cartoon for kids about birds in winter, feathers, down and warm air, and how to help birds.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #learningforkids")},
 'es': {'title': "🐦 ¿POR QUÉ LOS PAJARITOS SON REDONDOS EN INVIERNO?! | Barsik el Gato | Dibujos animados para niños",
        'desc': ("🐦 Topa corre hacia Barsik… ¡y cae en un montón de nieve! ¡Pum! ¿Y quién está ahí? El gorrión Chirik, redondito como una bolita. ¿Por qué los pajaritos son redondos en invierno?\n\n"
                 "Tres ideas: Chirik comió mucha avena (Ron), los pajaritos engordan para el invierno como los osos (Topa), Chirik se esponjó como un abrigo (Filya). "
                 "Chirik salta ligerito, como una pelusa: no es por la avena; en invierno, a los pajaritos les cuesta encontrar comida. Y no hibernan como los osos: vuelan y buscan comida cada día. "
                 "Filya encuentra una plumita suave. En casa, Pik dibuja un pajarito en verano y en invierno: la línea de puntos muestra el mismo pajarito chiquito; en invierno se pone las plumitas como un abrigo. "
                 "Con la helada, el pajarito esponja las plumitas, y entre ellas se junta aire. El aire guarda el calor, como una manta, igual que el pelo de Filya, la manta de Topa y el abrigo de plumón de mamá. "
                 "El experimento: dos tazas de té tibio, una bajo una almohada de plumón. Media hora después, la taza sin almohada se enfrió, ¡y la de la almohada sigue tibia! Adivinanzas sobre el gorrión y las plumitas. "
                 "Por la tarde, Chirik está aún más redondo: el pajarito esconde las patitas y el piquito en las plumitas, y los pajaritos se sientan juntitos para tener calor. "
                 "En invierno no asustamos a los pajaritos: miramos callados, de lejos. El comedero lo hacemos con mamá o papá: semillas, pero sin tostar y sin sal; nada de pan (les duele la pancita) ni de avena (se congela). El juego «¿Abriga o no abriga?». "
                 "Ron quiere lamer una pala de metal brillante: ¡quieto! El metal no se lame cuando hiela. "
                 "¿Y por qué la lengua se pega al metal cuando hiela?\n\n"
                 "Dibujos animados educativos para niños sobre los pajaritos en invierno, las plumitas, el plumón y el aire que guarda el calor, y cómo ayudar a los pajaritos.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "🐦 POR QUE OS PASSARINHOS FICAM REDONDOS NO INVERNO?! | Barsik o Gato | Desenho animado infantil",
        'desc': ("🐦 O Topa corre até o Barsik — e cai num monte de neve! Bum! E quem tá ali? O pardal Chirik, redondinho que nem bolinha. Por que os passarinhos ficam redondos no inverno?\n\n"
                 "Três palpites: o Chirik comeu mingau demais (Ron), os passarinhos engordam pro inverno que nem urso (Topa), o Chirik estufou as peninhas que nem um casaco (Filya). "
                 "O Chirik pula levinho que nem pluminha: não é o mingau; no inverno é difícil achar comida. E os passarinhos não dormem no inverno que nem urso: voam e buscam comida todo dia. "
                 "O Filya acha uma peninha macia. Em casa, o Pik desenha o passarinho no verão e no inverno: o pontilhado mostra o mesmo passarinho pequeno; no inverno ele veste as peninhas que nem casaco. "
                 "No frio, o passarinho estufa as peninhas, e entre elas junta ar. O ar guarda o calor, que nem cobertor — igual ao pelo do Filya, ao cobertor do Topa e à jaqueta de pluma da mamãe. "
                 "A experiência: duas xícaras de chá quentinho, uma embaixo de um travesseiro de pluma. Meia hora depois, a xícara sem travesseiro esfriou, e a do travesseiro ainda tá quentinha! Adivinhas sobre o pardal e as peninhas. "
                 "De noitinha, o Chirik tá ainda mais redondo: o passarinho esconde as perninhas e o biquinho nas peninhas, e os passarinhos ficam juntinhos — juntos é mais quente. "
                 "No inverno, não se assusta passarinho: a gente olha quietinho, de longe. O comedouro a gente faz junto com a mamãe ou o papai: sementes sem torrar e sem sal; pão, não (dá dor de barriga), e mingau também não (congela). Brincadeira “Esquenta ou não esquenta?”. "
                 "O Ron quer lamber uma pazinha de metal brilhante: para! No frio, metal não se lambe. "
                 "E por que a língua gruda no metal no frio?\n\n"
                 "Desenho educativo para crianças sobre os passarinhos no inverno, as peninhas, a pluma e o ar que guarda o calor, e como ajudar os passarinhos.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "🐦 सर्दी में चिड़ियाँ गोल क्यों होती हैं?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून",
        'desc': ("🐦 टोपा बार्सिक की ओर दौड़ता है — और बर्फ़ के ढेर में गिर जाता है! धप! वहाँ कौन बैठा है? गौरैया चिरिक, गेंद जैसा गोल-मटोल। सर्दी में चिड़ियाँ गोल क्यों होती हैं?\n\n"
                 "तीन अंदाज़े: चिरिक ने ढेर सारा दलिया खा लिया (रॉन), चिड़ियाँ भालुओं की तरह सर्दी तक मोटी हो जाती हैं (टोपा), चिरिक ने कोट की तरह पंख फुला लिए (फ़िल्या)। "
                 "चिरिक रुई की तरह हल्के-हल्के फुदकता है — मतलब बात दलिये की नहीं; सर्दी में चिड़ियों को खाना ढूँढना मुश्किल होता है। और चिड़ियाँ भालुओं की तरह सर्दी में सोती नहीं: वो रोज़ उड़ती हैं और खाना ढूँढती हैं। "
                 "फ़िल्या को मुलायम, रोएँदार पंख मिलता है। घर पर पिक गर्मी और सर्दी वाली चिड़िया बनाता है: अंदर बिंदुओं वाली रेखा वही छोटी चिड़िया है — सर्दी में वो पंखों को कोट की तरह पहन लेती है। "
                 "ठंड में चिड़िया पंख फुला लेती है, और पंखों के बीच हवा भर जाती है। हवा कंबल की तरह गरमी रोके रखती है — जैसे फ़िल्या के रोएँदार बाल, टोपा का कंबल और मम्मी की रोएँ वाली जैकेट। "
                 "प्रयोग: गरम चाय के दो कप, एक रोएँ वाले तकिये के नीचे। आधे घंटे बाद खुला कप ठंडा हो गया, और तकिये के नीचे वाला अभी भी गरम है! गौरैया और पंखों की पहेलियाँ। "
                 "शाम को चिरिक और भी गोल है: चिड़िया पंजे और चोंच पंखों में छिपा लेती है, और चिड़ियाँ पास-पास बैठती हैं — साथ में ज़्यादा गरमी रहती है। "
                 "सर्दी में चिड़ियों को नहीं डराते — चुपचाप, दूर से देखते हैं। दाना-घर मम्मी या पापा के साथ मिलकर बनाते हैं: बीज — पर भुने हुए नहीं और नमक वाले नहीं; ब्रेड नहीं (पेट दुखता है), दलिया भी नहीं (जम जाता है)। खेल “गरम है या नहीं?”। "
                 "रॉन लोहे का चमकता फावड़ा चाटना चाहता है — रुको! ठंड में लोहे को नहीं चाटते। "
                 "और ठंड में जीभ लोहे से क्यों चिपक जाती है?\n\n"
                 "सर्दी में चिड़ियों, पंखों, रोएँ और गरम हवा के बारे में, और चिड़ियों की मदद के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "🐦 WARUM SIND VÖGEL IM WINTER RUND?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 60",
        'desc': ("🐦 Topa rennt zu Barsik – und fällt mitten in einen Schneehaufen! Plumps! Und wer sitzt da? Chirik, der Spatz – kugelrund wie ein Ball. Warum sind Vögel im Winter rund?\n\n"
                 "Drei Ideen: Chirik hat zu viel Brei gefuttert (Ron), Vögel werden zum Winter dick wie Bären (Topa), Chirik hat sich aufgeplustert wie ein Pelz (Filya). "
                 "Chirik hüpft ganz leicht wie eine kleine Daune – am Brei liegt es also nicht; im Winter finden Vögel nur schwer Futter. Und Vögel schlafen im Winter nicht wie Bären: Sie fliegen und suchen jeden Tag Futter. "
                 "Filya findet eine weiche, flauschige Feder. Zu Hause malt Pik einen Vogel im Sommer und im Winter: Die gestrichelte Linie innen zeigt denselben kleinen Vogel – im Winter zieht er seine Federn an wie einen Pelz. "
                 "Bei Frost plustert der Vogel seine Federn auf, und dazwischen sammelt sich Luft. Die Luft hält die Wärme wie eine Decke – genau wie Filyas flauschiger Pelz, Topas Decke und Mamas Daunenjacke. "
                 "Das Experiment: zwei Tassen warmer Tee, eine unter einem Daunenkissen. Nach einer halben Stunde ist die offene Tasse abgekühlt, die unter dem Kissen ist noch warm! Rätsel über den Spatz und die Federn. "
                 "Am Abend ist Chirik noch runder: Der Vogel versteckt Füßchen und Schnabel in den Federn, und die Vögel sitzen dicht nebeneinander – zusammen ist es wärmer. "
                 "Im Winter erschrecken wir keine Vögel – wir schauen leise zu, von weitem. Das Futterhäuschen bauen wir zusammen mit Mama oder Papa: Sonnenblumenkerne, aber nicht geröstet und nicht gesalzen; kein Brot (davon tut der Bauch weh) und kein Brei (der friert). Das Spiel „Wärmt es oder nicht?“. "
                 "Ron will an einer glänzenden Metallschaufel lecken – halt! Bei Frost leckt man nicht an Metall. "
                 "Und warum bleibt die Zunge bei Frost am Metall kleben?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Vögel im Winter, Federn, Daunen und warme Luft – und wie man Vögeln hilft.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "🐦 POURQUOI LES OISEAUX SONT RONDS EN HIVER ?! | Barsik le Chat | Dessin animé pour enfant",
        'desc': ("🐦 Topa court vers Barsik… et tombe dans la neige ! Boum ! Et qui est assis là ? Chirik, le moineau, tout rond comme une petite boule. Pourquoi les oiseaux sont ronds en hiver ?\n\n"
                 "Trois idées : Chirik a trop mangé de bouillie (Ron), les oiseaux grossissent pour l'hiver comme les ours (Topa), Chirik a gonflé ses plumes comme un manteau (Filya). "
                 "Chirik saute tout léger, comme un petit duvet : ce n'est donc pas la bouillie ; en hiver, les oiseaux ont du mal à trouver à manger. Et ils ne dorment pas l'hiver comme les ours : ils volent et cherchent à manger tous les jours. "
                 "Filya trouve une plume toute douce. À la maison, Pik dessine un oiseau en été et en hiver : les pointillés montrent le même petit oiseau ; en hiver, il met ses plumes comme un manteau. "
                 "Quand il gèle, l'oiseau gonfle ses plumes, et l'air se glisse entre elles. L'air garde la chaleur, comme une couverture, tout comme le poil de Filya, la couverture de Topa et la doudoune de maman. "
                 "L'expérience : deux tasses de thé chaud, dont une sous un oreiller en duvet. Une demi-heure plus tard, la tasse sans oreiller a refroidi, et celle sous l'oreiller est encore chaude ! Des devinettes sur le moineau et les plumes. "
                 "Le soir, Chirik est encore plus rond : l'oiseau cache ses pattes et son bec dans ses plumes, et les oiseaux se serrent les uns contre les autres pour avoir plus chaud. "
                 "L'hiver, on ne fait pas peur aux oiseaux : on regarde doucement, de loin. La mangeoire, on la fait avec maman ou papa : des graines de tournesol, mais pas grillées et pas salées ; pas de pain (ça donne mal au ventre) et pas de bouillie (elle gèle). Le jeu « Ça tient chaud, ou pas ? ». "
                 "Ron veut lécher une pelle en métal qui brille : stop ! Quand il gèle, on ne lèche pas le métal. "
                 "Et pourquoi la langue colle au métal quand il gèle ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les oiseaux en hiver, les plumes, le duvet et l'air qui garde la chaleur, et comment aider les oiseaux.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "🐦 لماذا تكون العصافير مستديرة في الشتاء؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 60",
        'desc': ("🐦 توبا يركض إلى بارسيك… ويقع في كومة الثلج! بوم! ومن يجلس هناك؟ العصفور الدوري تشيريك، مستدير مثل الكرة. لماذا تكون العصافير مستديرة في الشتاء؟\n\n"
                 "ثلاث أفكار: تشيريك شبع عصيدة (رون)، العصافير تسمن في الشتاء مثل الدببة (توبا)، تشيريك نفش ريشه مثل الفرو (فيليا). "
                 "تشيريك يقفز بخفة مثل الريشة، فالعصيدة ليست السبب، وفي الشتاء يصعب على العصافير إيجاد الطعام. والعصافير لا تنام في الشتاء مثل الدببة: تطير وتبحث عن الطعام كل يوم. "
                 "فيليا يجد ريشة ناعمة. في البيت يرسم بيك العصفور في الصيف وفي الشتاء: الخط المنقط في الداخل هو العصفور الصغير نفسه، وفي الشتاء يلبس ريشه مثل الفرو. "
                 "في الصقيع ينفش العصفور ريشه، فيتجمع الهواء بينه. والهواء يحفظ الدفء مثل البطانية، تماما كفرو فيليا وبطانية توبا وسترة الريش عند الأم. "
                 "التجربة: كوبان من الشاي الدافئ، أحدهما تحت وسادة الريش. بعد نصف ساعة برد الكوب المكشوف، وبقي الكوب تحت الوسادة دافئا! وألغاز عن العصفور الدوري والريش. "
                 "في المساء صار تشيريك أكثر استدارة: العصفور يخبئ قدميه ومنقاره في الريش، والعصافير تجلس متلاصقة، فمعا تكون أدفأ. "
                 "لا نخيف العصافير في الشتاء، بل ننظر إليها بهدوء من بعيد. ونصنع مغذية العصافير مع الأم أو الأب: البذور غير محمصة وغير مملحة، ولا خبز (يؤلم بطونها)، ولا عصيدة (تتجمد). ولعبة «يدفئ أم لا يدفئ؟». "
                 "رون يريد أن يلعق مجرفة حديد لامعة: قف! لا نلعق الحديد في الصقيع. "
                 "ولماذا يلتصق اللسان بالحديد في الصقيع؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن العصافير في الشتاء والريش والزغب والهواء الدافئ، وكيف نساعد العصافير، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "🐦 とりは、どうして、冬に、まるいの？！ | ねこのバルシク | 子供向けアニメ | 第60話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🐦 トパが、バルシクのところへ走ってきて、雪の山に、ドスン！そこにいたのは、スズメのチリク。ボールみたいに、まんまるです。とりは、どうして、冬に、まるいのでしょう？ "
                 "考えは三つ：チリクは、おかゆを、たべすぎた（ロン）、とりは、クマみたいに、冬に、ふとる（トパ）、チリクは、コートみたいに、ふくらんだ（フィーリャ）。"
                 "チリクは、わたげみたいに、かるく、ジャンプ。おかゆの、せいじゃありません。冬は、えさが、なかなか見つからないの。それに、とりは、クマみたいに、冬に、ねむりません。まいにち、とんで、えさを、さがします。"
                 "フィーリャは、やわらかい、はねを、見つけました。おうちで、ピクが、夏と冬の、とりを、かきます。中の、てんてんの、せんは、おなじ、ちいさな、とり。冬は、はねを、コートみたいに、きるのです。"
                 "さむいと、とりは、はねを、ふくらませて、あいだに、くうきが、たまります。くうきは、ふとんみたいに、あったかさを、ためるの。フィーリャの、ふわふわの毛や、トパの、ふとんや、ママの、うもうの、ジャケットと、おなじ。"
                 "じっけん：あったかい、おちゃの、カップを、ふたつ。ひとつを、うもうの、まくらで、つつみます。さんじゅっぷん、たつと、まくらの、ないほうは、さめて、まくらの下のは、まだ、あったかい！スズメと、はねの、なぞなぞも。"
                 "ゆうがた、チリクは、もっと、まるい。とりは、あしと、くちばしを、はねに、かくして、くっついて、すわります。みんなで、いると、あったかいね。"
                 "冬の、とりは、おどかさないで、とおくから、そっと、見ようね。えさ台は、ママか、パパと、いっしょに、つくろう。ひまわりの、たねは、いったのや、しおあじは、だめ。パンも、だめ（おなかが、いたくなる）、おかゆも、だめ（こおっちゃう）。「あったかい？あったかくない？」ゲーム。"
                 "ロンが、ぴかぴかの、てつの、スコップを、なめようとして……まって！さむい日に、てつを、なめちゃ、だめ。"
                 "では、べろは、どうして、さむいと、てつに、くっつくのでしょう？\n\n"
                 "冬の、とりと、はねと、うもうと、あったかい、くうき、そして、とりの、たすけかたを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "🐦 KUŞLAR KIŞIN NEDEN YUVARLAK?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 60",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🐦 Topa, Barsik'e koşuyor ve kar yığınına düşüyor! Güm! Orada kim oturuyor? Serçe Chirik, top gibi yusyuvarlak. Kuşlar kışın neden yuvarlak?\n\n"
                 "Üç tahmin: Chirik çok lapa yedi (Ron), kuşlar kışa doğru ayılar gibi şişmanlar (Topa), Chirik kürk gibi tüylerini kabarttı (Filya). "
                 "Chirik tüy gibi hafifçe zıplıyor, demek sebep lapa değil; kışın kuşlar zor yiyecek bulur. Kuşlar kışın ayılar gibi uyumaz da: her gün uçup yiyecek ararlar. "
                 "Filya yumuşacık bir tüy buluyor. Evde Pik yazın ve kışın bir kuş çiziyor: içteki noktalı çizgi aynı minik kuş; kışın tüylerini kürk gibi giyer. "
                 "Ayazda kuş tüylerini kabartır, aralarında hava toplanır. Hava yorgan gibi sıcaklığı tutar; tıpkı Filya'nın pofuduk kürkü, Topa'nın yorganı ve annenin kuş tüyü montu gibi. "
                 "Deney: iki fincan sıcak çay, biri kuş tüyü yastığın altında. Yarım saat sonra açıktaki fincan soğumuş, yastığın altındaki hâlâ sıcak! Serçe ve tüy bilmeceleri. "
                 "Akşam Chirik daha da yuvarlak: kuş bacaklarını ve gagasını tüylerine saklar, kuşlar yan yana sokulup oturur, birlikte daha sıcak. "
                 "Kışın kuşları korkutmayız, sessizce, uzaktan bakarız. Kuş yemliğini anne ya da babayla yaparız: çekirdek olur ama kavrulmamış ve tuzsuz; ekmek olmaz (karın ağrıtır), lapa da olmaz (donar). “Isıtır mı, ısıtmaz mı?” oyunu. "
                 "Ron parlak demir küreği yalamak istiyor: dur! Ayazda demir yalanmaz. "
                 "Peki ayazda dil neden demire yapışır?\n\n"
                 "Kışın kuşlar, tüyler, kuş tüyü, sıcak hava ve kuşlara yardım etmek hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış")},
 'id': {'title': "🐦 KENAPA BURUNG BULAT DI MUSIM DINGIN?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 60",
        'desc': ("🐦 Topa berlari ke Barsik — dan jatuh ke tumpukan salju! Buk! Siapa yang duduk di situ? Burung gereja Chirik, bulat seperti bola. Kenapa burung bulat di musim dingin?\n\n"
                 "Tiga tebakan: Chirik kebanyakan makan bubur (Ron), burung jadi gemuk di musim dingin seperti beruang (Topa), Chirik mengembangkan bulunya seperti mantel (Filya). "
                 "Chirik melompat ringan seperti kapas, jadi bukan karena bubur; di musim dingin burung susah cari makan. Burung juga tidak tidur sepanjang musim dingin seperti beruang: mereka terbang dan cari makan setiap hari. "
                 "Filya menemukan bulu yang lembut. Di rumah, Pik menggambar burung di musim panas dan di musim dingin: garis putus-putus di dalam adalah burung kecil yang sama; di musim dingin dia memakai bulunya seperti mantel. "
                 "Saat dingin, burung mengembangkan bulunya, dan udara berkumpul di antara bulu. Udara itu menahan hangat seperti selimut — sama seperti mantel bulu Filya, selimut Topa, dan jaket bulu ibu. "
                 "Percobaan: dua cangkir teh hangat, satu ditutup bantal bulu. Setengah jam kemudian, cangkir tanpa bantal sudah dingin, dan yang di bawah bantal masih hangat! Teka-teki tentang burung gereja dan bulu. "
                 "Sore hari Chirik makin bulat: burung menyembunyikan kaki dan paruh di dalam bulu, dan burung-burung duduk berdekatan — bersama lebih hangat. "
                 "Di musim dingin, burung jangan dikagetkan — lihat diam-diam dari jauh. Tempat makan burung dibuat bersama ibu atau ayah: biji bunga matahari, tapi jangan yang disangrai dan jangan yang asin; jangan roti (perutnya bisa sakit) dan jangan bubur (bisa membeku). Permainan “Hangat atau tidak?”. "
                 "Ron mau menjilat sekop besi yang berkilau: berhenti! Saat dingin, besi jangan dijilat. "
                 "Lalu kenapa lidah menempel di besi saat dingin?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang burung di musim dingin, bulu, bulu halus dan udara hangat, serta cara membantu burung.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
