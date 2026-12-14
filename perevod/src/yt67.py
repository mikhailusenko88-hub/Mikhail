# Названия и описания серии 67 «Почему луна за нами ходит?!» на 10 языках для YouTube (14.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское (схема из заметки 12.12 «названия и запас»): «🌙 ЛУНА ЗА НАМИ ХОДИТ?! Почему луна за нами ходит | Кот Барсик | Новая серия 67».
#   В названиях на языках — картинка-удивление «ЛУНА ИДЁТ ЗА НАМИ?!» на языке, дальше как в yt66.py (бренд | главный запрос | «серия» N), как делает trTitle (lang_lib.js):
#   пояснение «Почему луна за нами ходит» в названия других языков не входит. ja — «？！», ar — «؟!», fr — пробел перед «?!», es — «¿…?!».
#   Картинка — те же слова, что «идёт за» в tr67.py (follow / seguir / पीछे-पीछे आना / folgen / suivre / يتبع / ついてくる / peşinden gelmek / mengikuti):
#   THE MOON IS FOLLOWING US?! / ¿LA LUNA NOS SIGUE?! / A LUA SEGUE A GENTE?! / चाँद पीछे-पीछे आ रहा है?! (hi — без «हमारे»: с ним 102 знака) / DER MOND FOLGT UNS?! / LA LUNE NOUS SUIT ?! /
#   القمر يتبعنا؟! / おつきさまが、ついてくる？！ / AY PEŞİMİZDEN GELİYOR?! / BULAN MENGIKUTI KITA?!
#   (tr — заглавная «İ» с точкой по-турецки: peşimizden → PEŞİMİZDEN, geliyor → GELİYOR; бренд «Kedi Barsik» как в lang_lib.js.)
# Вид — как yt66.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос серии — как «Новый вопрос (конец серии)» в tr66.py и вопрос в tr67.py, в первом абзаце описания:
#   Why does the moon follow us? / ¿Por qué la luna nos sigue? / Por que a lua segue a gente? / चाँद हमारे पीछे-पीछे क्यों आता है? / Warum folgt uns der Mond? / Pourquoi la lune nous suit ? /
#   لماذا يتبعنا القمر؟ / おつきさまは、どうして、ついてくるの？ (в описании — …ついてくるのでしょう？, как в yt66) / Ay neden peşimizden gelir? / Kenapa bulan mengikuti kita?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; завязка с вопросом — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, завязка, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr67.py: луна = moon / luna / lua / चाँद / Mond / lune / القمر / おつきさま / ay / bulan; догонялки = tag / jugar a atraparnos / pega-pega / पकड़म-पकड़ाई / Fangen /
#   jouer à chat / المطاردة / おにごっこ / kovalamaca / kejar-kejaran; ветер = wind / viento / vento / हवा / Wind / vent / الريح / かぜ / rüzgar / angin; близко / далеко, «убегает назад»,
#   девиз «Близкое бежит, далёкое стоит!» и игра «Бежит или стоит?» — как в tr67.py; столбы у дороги, фонарь, забор, поезд, бабушка — как в tr67.py.
#   Пятый хэштег в 60–66 — тема серии (зима, эхо, кошки, живот), здесь — луна (#moon, #luna, #lua, #चाँद, #mond, #lune, #القمر, #おつきさま, #ay).
# Безопасность — как в репликах: вечером гуляем только со взрослыми и далеко не убегаем; в темноте не носимся (можно споткнуться); на солнце не смотрим — глазкам больно.
# Факты — как в репликах: луна больше всех гор на свете; поезд ехал бы до луны почти полгода, днём и ночью; солнце намного дальше луны, звёзды — дальше солнца.
# Последний вопрос — название 68-й (как «Новый вопрос (конец серии)» в tr67.py): Why do dogs have wet noses? / ¿Por qué los perros tienen la nariz mojada? /
#   Por que o nariz do cachorro é molhado? / कुत्तों की नाक गीली क्यों होती है? / Warum haben Hunde eine nasse Nase? / Pourquoi les chiens ont le nez mouillé ? / لماذا أنف الكلب مبلل؟ /
#   いぬの、はなは、どうして、ぬれてるの？ (в описании — …ぬれてるのでしょう？) / Köpeklerin burnu neden ıslak? / Kenapa hidung anjing basah?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt67.py печатает обе длины; 🌙 — 1 знак по len() и 2 в UTF-16). Номер серии влез во всех 10 языках.
YT = {
 'en': {'title': "🌙 THE MOON IS FOLLOWING US?! | Barsik the Cat | Cartoon for Kids | Episode 67",
        'desc': ("🌙 Night in the yard. Topa runs to Barsik — and falls! Boom! Ron looks up: “Look! The moon is following me again!” Why does the moon follow us?\n\n"
                 "Three guesses: the moon is Ron's friend and wants to play tag (Ron), the wind pushes the moon like a little cloud (Topa), the moon is just very, very far away (Filya). "
                 "Ron and Topa walk in different directions — and each of them thinks the moon is following him! One moon can't go two ways at once, so it isn't playing tag with anyone. “Moon, you're it!” "
                 "Is it the wind? Filya listens with his long ears: his ears aren't moving, and his scarf is hanging still — there's no wind at all. Ron runs there and back, and the moon runs with him there and back. The wind can't turn back and forth after Ron, and clouds float even when we stand still. Ron even hides from the moon — but it's still there! "
                 "Filya was right: you can walk to the tree in ten steps, but you can't walk to the moon. The moon is farther than the forest, the mountains, the clouds. It only looks small — really, it's bigger than all the mountains in the world! A train would take almost half a year to get there, day and night. "
                 "The experiment: Filya walks forward, and the tree runs back, but the moon stays right where it was. Close things quickly run back, and faraway things almost stand still. Trees and fences stay behind, but the moon is with us all the time — that's why it seems to follow us. Try it at home: put your finger in front of your nose and look at it with one eye, then with the other — the finger jumps! The moon doesn't. Close things run, faraway things stand still! "
                 "Topa remembers taking a train to Grandma's: the poles flashed by, the faraway mountains floated by slowly, and the moon peeked into his window all night. It's the same on a bus. The sun seems to follow us too — it's even farther than the moon. "
                 "Safety: in the evening, we only go out with grown-ups and don't run far away; we don't run around in the dark — you can trip (Ron falls!); and we never look at the sun — it hurts our eyes. "
                 "Riddles and the game “Does it run or stand still?”: a fence, a faraway mountain, a tree by the road, the moon, a little house, a streetlight, the sun, a faraway forest, the little stars (Ron gets it wrong and crows like a rooster!), the poles — and Ron when someone calls him to go play. "
                 "At night, Ron sniffs for the moon's footprints and hugs Filya: “Ron, your nose is cold! And wet!” "
                 "And why do dogs have wet noses?\n\n"
                 "A kind educational cartoon for kids about the moon, why it seems to follow us, what's close and what's far away, and safety: going out with grown-ups in the evening and never looking at the sun.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #moon #learningforkids")},
 'es': {'title': "🌙 ¿LA LUNA NOS SIGUE?! | Barsik el Gato | Dibujos animados para niños | Episodio 67",
        'desc': ("🌙 De noche, en el patio. Topa corre hacia Barsik… ¡y se cae! ¡Pum! Ron mira al cielo: «¡Miren! ¡La luna me sigue otra vez!». ¿Por qué la luna nos sigue?\n\n"
                 "Tres ideas: la luna es amiga de Ron y quiere jugar a atraparnos (Ron), el viento empuja la luna como a una nubecita (Topa), la luna está muy, muy lejos (Filya). "
                 "Ron y Topa caminan para lados distintos, ¡y a cada uno le parece que la luna lo sigue! Una luna no puede ir a dos lados a la vez, así que no juega a atrapar a nadie. «¡Luna, te toca a ti!». "
                 "¿Será el viento? Filya escucha con sus orejitas largas: no se mueven y la bufanda cuelga, no hay nada de viento. Ron corre para allá y de vuelta, y la luna corre con él para allá y de vuelta. El viento no gira con Ron de aquí para allá, y las nubes se mueven aunque estemos quietos. Ron hasta se esconde de la luna… ¡pero sigue ahí! "
                 "Filya acertó: al árbol llegas en diez pasos, pero a la luna no se llega. La luna está más lejos que el bosque, que las montañas, que las nubes. Solo parece chiquita: ¡en realidad es más grande que todas las montañas del mundo! Un tren tardaría casi medio año en llegar, de día y de noche. "
                 "El experimento: Filya camina hacia adelante, y el árbol se va para atrás, pero la luna se queda donde estaba. Lo cercano se va rápido para atrás, y lo lejano casi no se mueve. Los árboles y las cercas se quedan atrás, pero la luna siempre está con nosotros: por eso parece que nos sigue. Pruébalo en casa: pon un dedito frente a la naricita y míralo con un ojito y luego con el otro… ¡el dedito salta! La luna, no. ¡Lo cercano corre, lo lejano se queda quieto! "
                 "Topa recuerda su viaje en tren a casa de la abuelita: los postes pasaban volando, las montañas lejanas pasaban despacito y la luna se asomó a su ventanita toda la noche. En el autobús es igual. El sol también parece seguirnos: está todavía más lejos que la luna. "
                 "Seguridad: de noche salimos solo con adultos y no nos alejamos; en la oscuridad no se corre, te puedes tropezar (¡Ron se cae!); y al sol nunca lo miramos, les duele a los ojitos. "
                 "Adivinanzas y el juego «¿Corre o se queda quieto?»: una cerca, una montaña lejana, un árbol junto al camino, la luna, una casita, un farol, el sol, un bosque lejano, las estrellitas (¡Ron se equivoca y canta como gallo!), los postes… y Ron cuando lo llaman a jugar. "
                 "De noche, Ron busca huellas de la luna y abraza a Filya: «¡Ron, tienes la nariz fría! ¡Y mojada!». "
                 "¿Y por qué los perros tienen la nariz mojada?\n\n"
                 "Dibujos animados educativos para niños sobre la luna, por qué parece seguirnos, lo cercano y lo lejano, y la seguridad: salir de noche con adultos y no mirar el sol.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #luna #niños")},
 'pt': {'title': "🌙 A LUA SEGUE A GENTE?! | Barsik o Gato | Desenho animado infantil | Episódio 67",
        'desc': ("🌙 De noite, no quintal. O Topa corre até o Barsik — e cai! Bum! O Ron olha para o céu: “Olhem! A lua me segue de novo!” Por que a lua segue a gente?\n\n"
                 "Três palpites: a lua é amiga do Ron e quer brincar de pega-pega (Ron), o vento empurra a lua que nem uma nuvenzinha (Topa), a lua só está muito, muito longe (Filya). "
                 "O Ron e o Topa andam para lados diferentes — e cada um acha que a lua está seguindo ele! Uma lua não vai para dois lados de uma vez, então ela não brinca de pega-pega com ninguém. “Lua, agora é com você!” "
                 "Será o vento? O Filya escuta com as orelhinhas compridas: elas não mexem, e o cachecol está parado — não tem vento nenhum. O Ron corre para lá e de volta, e a lua corre com ele para lá e de volta. O vento não vira atrás do Ron para lá e para cá, e as nuvens andam mesmo quando a gente fica parado. O Ron até se esconde da lua — mas ela continua lá! "
                 "O Filya acertou: até a árvore dá para chegar em dez passos, mas até a lua, não. A lua está mais longe que a floresta, as montanhas, as nuvens. Ela só parece pequena — na verdade, é maior que todas as montanhas do mundo! Um trem levaria quase meio ano para chegar lá, de dia e de noite. "
                 "A experiência: o Filya anda para a frente, e a árvore corre para trás, mas a lua fica no mesmo lugar. O que está perto corre rápido para trás, e o que está longe quase fica parado. As árvores e as cercas ficam para trás, mas a lua está sempre com a gente — por isso parece que ela segue a gente. Tente em casa: coloque o dedinho na frente do narizinho e olhe com um olhinho, depois com o outro — o dedinho pula! A lua, não. Perto corre, longe fica parado! "
                 "O Topa lembra da viagem de trem para a casa da vovó: os postes passavam voando, as montanhas longe passavam devagarinho, e a lua espiou pela janelinha a noite toda. No ônibus é igual. O sol também parece seguir a gente — ele está ainda mais longe que a lua. "
                 "Segurança: de noite, a gente só passeia com adultos e não vai para longe; no escuro a gente não corre — dá para tropeçar (o Ron cai!); e para o sol a gente nunca olha — dói nos olhinhos. "
                 "Adivinhas e a brincadeira “Corre ou fica parado?”: a cerca, a montanha longe, a árvore na beira da estrada, a lua, a casinha, o poste de luz, o sol, a floresta longe, as estrelinhas (o Ron erra e faz cocoricó!), os postes — e o Ron quando chamam para brincar. "
                 "De noite, o Ron procura pegadas da lua e abraça o Filya: “Ron, o seu nariz está gelado! E molhado!” "
                 "E por que o nariz do cachorro é molhado?\n\n"
                 "Desenho educativo para crianças sobre a lua, por que ela parece seguir a gente, o perto e o longe, e segurança: passear de noite com adultos e não olhar para o sol.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #lua")},
 'hi': {'title': "🌙 चाँद पीछे-पीछे आ रहा है?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 67",
        'desc': ("🌙 रात को आँगन में टोपा बार्सिक की ओर दौड़ता है — और गिर जाता है! धप! रॉन चाँद को देखता है: “देखो! चाँद फिर मेरे पीछे-पीछे आ रहा है!” चाँद हमारे पीछे-पीछे क्यों आता है?\n\n"
                 "तीन अंदाज़े: चाँद रॉन का दोस्त है और पकड़म-पकड़ाई खेलना चाहता है (रॉन), हवा चाँद को बादल की तरह धकेलती है (टोपा), चाँद बस बहुत-बहुत दूर है (फ़िल्या)। "
                 "रॉन और टोपा अलग-अलग तरफ़ जाते हैं — और हर किसी को लगता है कि चाँद उसी के पीछे आ रहा है! एक चाँद एक साथ दो तरफ़ नहीं जा सकता, यानी वो किसी के साथ पकड़म-पकड़ाई नहीं खेलता। “चाँद, अब तुम्हारी बारी!” "
                 "क्या ये हवा है? फ़िल्या अपने लंबे कानों से सुनता है: कान नहीं हिलते, मफ़लर लटका है — हवा बिल्कुल नहीं है। रॉन उधर दौड़ता है और वापस आता है, और चाँद भी उसके साथ उधर जाता है और वापस आता है। हवा रॉन के पीछे इधर-उधर नहीं मुड़ती, और बादल तब भी तैरते हैं, जब हम रुके हों। रॉन चाँद से छिप भी जाता है — पर चाँद वहीं है! "
                 "फ़िल्या सही था: पेड़ तक दस क़दम में पहुँच सकते हैं, पर चाँद तक नहीं। चाँद जंगल से, पहाड़ों से, बादलों से भी दूर है। वो बस छोटा दिखता है — असल में वो दुनिया के सारे पहाड़ों से बड़ा है! रेलगाड़ी को वहाँ पहुँचने में लगभग छह महीने लगते, दिन-रात चलकर। "
                 "प्रयोग: फ़िल्या आगे चलता है, और पेड़ पीछे भाग जाता है, पर चाँद अपनी जगह रहता है। पास वाली चीज़ें जल्दी पीछे भागती हैं, और दूर वाली लगभग रुकी रहती हैं। पेड़ और बाड़ें पीछे छूट जाते हैं, पर चाँद हर समय हमारे साथ है — इसलिए लगता है कि वो हमारे पीछे-पीछे आता है। घर पर करके देखो: उँगली नाक के सामने रखो और एक आँख से, फिर दूसरी से देखो — उँगली कूदती है! चाँद नहीं कूदता। पास वाला भागता है, दूर वाला रुका रहता है! "
                 "टोपा को दादी के पास रेलगाड़ी का सफ़र याद आता है: खंभे झट-झट निकल रहे थे, दूर के पहाड़ धीरे-धीरे सरक रहे थे, और चाँद पूरी रात उसकी खिड़की में झाँकता रहा। बस में भी ऐसा ही होता है। सूरज भी हमारे पीछे आता लगता है — वो चाँद से भी बहुत दूर है। "
                 "सुरक्षा: शाम को सिर्फ़ बड़ों के साथ घूमते हैं और दूर नहीं भागते; अँधेरे में नहीं दौड़ते — ठोकर लग सकती है (रॉन गिर जाता है!); और सूरज की तरफ़ कभी नहीं देखते — आँखों को दर्द होता है। "
                 "पहेलियाँ और खेल “भागता है या रुका रहता है?”: बाड़, दूर का पहाड़, सड़क किनारे पेड़, चाँद, घर, रास्ते की बत्ती, सूरज, दूर का जंगल, तारे (रॉन ग़लती करता है और मुर्गे जैसे बोलता है!), खंभे — और रॉन, जब उसे घूमने बुलाते हैं। "
                 "रात को रॉन चाँद के पैरों के निशान सूँघता है और फ़िल्या को गले लगाता है: “रॉन, तुम्हारी नाक ठंडी है! और गीली भी!” "
                 "पर कुत्तों की नाक गीली क्यों होती है?\n\n"
                 "चाँद के बारे में, वो हमारे पीछे क्यों आता लगता है, पास और दूर के बारे में, और सुरक्षा के बारे में — शाम को बड़ों के साथ घूमना, सूरज की तरफ़ न देखना — बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #चाँद")},
 'de': {'title': "🌙 DER MOND FOLGT UNS?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 67",
        'desc': ("🌙 Nachts im Hof. Topa rennt zu Barsik – und fällt hin! Plumps! Ron schaut nach oben: „Schaut mal! Der Mond folgt mir wieder!“ Warum folgt uns der Mond?\n\n"
                 "Drei Ideen: Der Mond ist Rons Freund und will Fangen spielen (Ron), der Wind schiebt den Mond wie ein Wölkchen (Topa), der Mond ist einfach sehr, sehr weit weg (Filya). "
                 "Ron und Topa gehen in verschiedene Richtungen – und jeder denkt, der Mond folgt ihm! Ein Mond kann nicht in zwei Richtungen zugleich gehen, also spielt er mit niemandem Fangen. „Mond, du bist dran!“ "
                 "Ist es der Wind? Filya horcht mit seinen langen Ohren: Die Ohren wackeln nicht, der Schal hängt still – gar kein Wind. Ron rennt hin und zurück, und der Mond rennt mit ihm hin und zurück. Der Wind dreht nicht mit Ron hin und her, und Wolken ziehen, auch wenn wir stehen. Ron versteckt sich sogar vor dem Mond – aber der ist immer noch da! "
                 "Filya hatte recht: Zum Baum kommt man mit zehn Schritten, aber zum Mond kommt man nicht. Der Mond ist weiter als der Wald, die Berge, die Wolken. Er sieht nur klein aus – in Wirklichkeit ist er größer als alle Berge der Welt! Ein Zug bräuchte fast ein halbes Jahr bis dorthin, Tag und Nacht. "
                 "Der Versuch: Filya geht nach vorn, und der Baum rennt nach hinten, aber der Mond bleibt, wo er war. Was nah ist, rennt schnell nach hinten, was weit weg ist, steht fast still. Bäume und Zäune bleiben hinter uns, aber der Mond ist die ganze Zeit bei uns – darum sieht es aus, als ob er uns folgt. Probier es zu Hause: Halte einen Finger vor die Nase und schau ihn mit einem Auge an, dann mit dem anderen – der Finger hüpft! Der Mond nicht. Was nah ist, rennt, was fern ist, steht! "
                 "Topa erinnert sich an die Zugfahrt zu Oma: Die Masten flitzten vorbei, die fernen Berge zogen ganz langsam, und der Mond guckte die ganze Nacht in sein Fenster. Im Bus ist es genauso. Auch die Sonne scheint uns zu folgen – sie ist noch viel weiter weg als der Mond. "
                 "Sicherheit: Abends gehen wir nur mit Erwachsenen raus und laufen nicht weit weg; im Dunkeln rennen wir nicht – man kann stolpern (Ron fällt hin!); und in die Sonne schauen wir nie – das tut den Augen weh. "
                 "Rätsel und das Spiel „Rennt es oder steht es still?“: ein Zaun, ein ferner Berg, ein Baum an der Straße, der Mond, ein Häuschen, eine Laterne, die Sonne, ein ferner Wald, die Sternchen (Ron irrt sich und kräht wie ein Hahn!), die Masten – und Ron, wenn man ihn zum Spielen ruft. "
                 "In der Nacht schnuppert Ron nach Mondspuren und umarmt Filya: „Ron, deine Nase ist kalt! Und nass!“ "
                 "Und warum haben Hunde eine nasse Nase?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Mond, warum er uns zu folgen scheint, über nah und fern und über Sicherheit: abends nur mit Erwachsenen raus und nie in die Sonne schauen.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #mond")},
 'fr': {'title': "🌙 LA LUNE NOUS SUIT ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 67",
        'desc': ("🌙 La nuit, dans la cour. Topa court vers Barsik… et il tombe ! Boum ! Ron lève les yeux : « Regardez ! La lune me suit encore ! » Pourquoi la lune nous suit ?\n\n"
                 "Trois idées : la lune est l'amie de Ron et veut jouer à chat (Ron), le vent emporte la lune comme un petit nuage (Topa), la lune est juste très, très loin (Filya). "
                 "Ron et Topa partent chacun de son côté… et chacun croit que la lune le suit ! Une seule lune ne peut pas aller de deux côtés à la fois : elle ne joue à chat avec personne. « Lune, c'est toi le chat ! » "
                 "Et le vent ? Filya écoute avec ses longues oreilles : elles ne bougent pas, son écharpe pend, pas de vent du tout. Ron court par là, puis revient, et la lune court avec lui, puis revient aussi. Le vent ne tourne pas avec Ron dans tous les sens, et les nuages avancent même quand on ne bouge pas. Ron se cache même de la lune… mais elle est toujours là ! "
                 "Filya avait raison : on arrive à l'arbre en dix pas, mais pas à la lune. La lune est plus loin que la forêt, les montagnes, les nuages. Elle a juste l'air petite : en vrai, elle est plus grande que toutes les montagnes du monde ! Un train mettrait presque six mois pour y arriver, jour et nuit. "
                 "L'expérience : Filya avance, et l'arbre part en arrière, mais la lune reste au même endroit. Ce qui est près part vite en arrière, ce qui est loin ne bouge presque pas. Les arbres et les barrières restent derrière, mais la lune est toujours avec nous : alors, on dirait qu'elle nous suit. Essaie à la maison : mets un doigt devant ton nez et regarde-le avec un œil, puis avec l'autre… le doigt saute ! La lune, non. Ce qui est près court, ce qui est loin reste ! "
                 "Topa se souvient du train pour aller chez mamie : les poteaux défilaient, les montagnes au loin glissaient tout doucement, et la lune a regardé par sa fenêtre toute la nuit. Dans le bus, c'est pareil. Le soleil aussi a l'air de nous suivre : il est encore bien plus loin que la lune. "
                 "Sécurité : le soir, on sort seulement avec les grands et on ne part pas loin ; on ne court pas dans le noir, on peut trébucher (Ron tombe !) ; et on ne regarde jamais le soleil, ça fait mal aux yeux. "
                 "Des devinettes, et le jeu « Ça court, ou ça reste ? » : une barrière, une montagne au loin, un arbre au bord de la route, la lune, une petite maison, un lampadaire, le soleil, une forêt au loin, les étoiles (Ron se trompe et fait le coq !), les poteaux… et Ron quand on l'appelle pour aller jouer. "
                 "La nuit, Ron cherche les traces de la lune et fait un câlin à Filya : « Ron, ton nez est froid ! Et mouillé ! » "
                 "Mais pourquoi les chiens ont le nez mouillé ?\n\n"
                 "Un dessin animé éducatif pour enfants sur la lune, pourquoi elle a l'air de nous suivre, sur ce qui est près et ce qui est loin, et sur la sécurité : sortir le soir avec les grands et ne jamais regarder le soleil.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #lune")},
 'ar': {'title': "🌙 القمر يتبعنا؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 67",
        'desc': ("🌙 في الليل في الفناء، يركض توبا إلى بارسيك… فيقع! بوم! وينظر رون إلى السماء: انظروا! القمر يتبعني ثانية! لماذا يتبعنا القمر؟\n\n"
                 "ثلاث أفكار: القمر صديق رون ويريد أن يلعب المطاردة (رون)، الريح تدفع القمر مثل غيمة (توبا)، القمر بعيد جدا جدا فقط (فيليا). "
                 "يذهب رون وتوبا في اتجاهين، ويظن كل منهما أن القمر يتبعه! قمر واحد لا يمشي في اتجاهين معا، إذن هو لا يلعب المطاردة مع أحد. يا قمر، دورك! "
                 "هل هي الريح؟ فيليا يستمع بأذنيه الطويلتين: أذناه لا تتحركان، والوشاح ساكن، لا ريح أبدا. يركض رون هناك ويعود، والقمر يركض معه هناك ويعود. الريح لا تدور خلف رون هنا وهناك، والغيوم تسير ونحن واقفون. حتى إن رون يختبئ من القمر… لكنه ما زال هنا! "
                 "فكرة فيليا صحيحة: نصل إلى الشجرة بعشر خطوات، ولا نصل إلى القمر. القمر أبعد من الغابة والجبال والغيوم. يبدو صغيرا فقط، لكنه أكبر من كل جبال الدنيا! والقطار يسير إليه نصف عام تقريبا، ليلا ونهارا. "
                 "التجربة: يمشي فيليا إلى الأمام، فتجري الشجرة إلى الوراء، أما القمر فيبقى في مكانه. القريب يجري سريعا للوراء، والبعيد يكاد يقف. الأشجار والأسوار تبقى خلفنا، والقمر معنا دائما، فيبدو أنه يتبعنا. جربوا في البيت: ضعوا إصبعا أمام الأنف، وانظروا إليه بعين ثم بالأخرى، فيقفز الإصبع! أما القمر فلا يقفز. القريب يجري، والبعيد يقف! "
                 "يتذكر توبا رحلة القطار إلى جدته: الأعمدة تمر بسرعة، والجبال البعيدة تسير ببطء، والقمر ينظر من نافذته طوال الليل. وفي الحافلة كذلك. والشمس أيضا تبدو كأنها تتبعنا، وهي أبعد من القمر بكثير. "
                 "السلامة: في المساء نخرج مع الكبار فقط ولا نبتعد، ولا نركض في الظلام فقد نتعثر (رون يقع!)، ولا ننظر إلى الشمس أبدا، فهذا يؤلم العيون. "
                 "ألغاز، ولعبة «يجري أم يقف؟»: سياج، جبل بعيد، شجرة بجانب الطريق، القمر، بيت، مصباح، الشمس، غابة بعيدة، النجوم (رون يخطئ ويصيح مثل الديك!)، الأعمدة، ورون حين ندعوه للعب. "
                 "في الليل يشم رون الأرض بحثا عن آثار القمر، ثم يعانق فيليا: يا رون، أنفك بارد! ومبلل! "
                 "ولماذا أنف الكلب مبلل؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن القمر، ولماذا يبدو أنه يتبعنا، وعن القريب والبعيد، وعن السلامة: الخروج مساء مع الكبار وعدم النظر إلى الشمس، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #القمر")},
 'ja': {'title': "🌙 おつきさまが、ついてくる？！ | ねこのバルシク | 子供向けアニメ | 第67話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🌙 よるの、にわ。トパが、バルシクの、ところへ、はしってきて、ドスン！ロンが、そらを、見て、「見て！おつきさまが、また、ついてくる！」おつきさまは、どうして、ついてくるのでしょう？ "
                 "考えは三つ：おつきさまは、ロンの、ともだちで、おにごっこが、したい（ロン）、かぜが、おつきさまを、くもみたいに、おしてる（トパ）、おつきさまは、すごく、すごく、とおいだけ（フィーリャ）。"
                 "ロンと、トパが、はんたいに、あるくと、ふたりとも、じぶんに、ついてくるって、思います！ひとつの、おつきさまは、りょうほうには、行けません。だから、だれとも、おにごっこは、してないのです。「おつきさま、つぎは、おにだよ！」"
                 "かぜかな？フィーリャが、ながい、みみで、きくと、みみは、うごかない、マフラーも、ぶらさがったまま。かぜは、ぜんぜん、ありません。ロンが、あっちへ、はしって、もどると、おつきさまも、いっしょに、行って、もどります。かぜは、ロンに、あわせて、あっちこっち、まがらないし、くもは、とまってても、ながれます。ロンが、かくれても、おつきさまは、まだ、いる！"
                 "フィーリャの、考えが、あたり。木までは、じゅっぽで、行けるけど、おつきさままでは、行けません。おつきさまは、もりより、やまより、くもより、とおい。ちいさく、見えるだけで、ほんとうは、せかいの、どの、やまよりも、大きいのです！でんしゃでも、ひるも、よるも、はしって、はんとし、ちかく、かかります。"
                 "じっけん：フィーリャが、まえへ、あるくと、木は、うしろへ、にげるけど、おつきさまは、おなじ、ところ。ちかい、ものは、はやく、うしろへ、にげて、とおい、ものは、ほとんど、とまってる。木や、フェンスは、うしろに、のこるけど、おつきさまは、いつも、いっしょ。だから、ついてくるように、見えるのです。おうちでも、やってみて。ゆびを、はなの、まえに、おいて、かたほうの、目で、見て、つぎに、もうかたほうで、見ると、ゆびが、ピョンって、とぶ！おつきさまは、とびません。ちかいものは、はしる、とおいものは、とまってる！"
                 "トパは、でんしゃで、おばあちゃんの、うちへ、行ったときを、思い出します。でんしんばしらは、ビュンビュン、とおくの、やまは、ゆっくり、ゆっくり、おつきさまは、ひとばんじゅう、まどを、のぞいていました。バスでも、おなじ。お日さまも、ついてくるように、見えるけど、おつきさまより、もっと、ずっと、とおいのです。"
                 "あんぜん：よるは、おとなと、いっしょに、あるいて、とおくへ、にげない。くらい、ところで、はしらない、つまずくから（ロンは、ドスン！）。お日さまは、ぜったい、見ない、目が、いたく、なるから。"
                 "なぞなぞと、「はしる？とまってる？」ゲーム。フェンス、とおくの、やま、みちの、そばの、木、おつきさま、おうち、がいとう、お日さま、とおくの、もり、おほしさま（ロンは、まちがえて、コケコッコー！）、でんしんばしら、そして、あそぼうって、よばれた、ロン。"
                 "よる、ロンは、おつきさまの、あしあとを、クンクン、さがして、フィーリャに、だきつきます。「ロン、はなが、つめたい！ぬれてる！」"
                 "では、いぬの、はなは、どうして、ぬれてるのでしょう？\n\n"
                 "おつきさまが、ついてくるように、見える、わけ、ちかいものと、とおいもの、そして、よるは、おとなと、あるく、お日さまを、見ない、あんぜんの、おやくそくを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #おつきさま")},
 'tr': {'title': "🌙 AY PEŞİMİZDEN GELİYOR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 67",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🌙 Gece bahçede Topa Barsik'e koşuyor ve düşüyor! Güm! Ron gökyüzüne bakıyor: “Bakın, ay yine peşimden geliyor!” Ay neden peşimizden gelir?\n\n"
                 "Üç tahmin: ay Ron'un arkadaşı ve kovalamaca oynamak istiyor (Ron), rüzgar ayı bulut gibi itiyor (Topa), ay sadece çok çok uzakta (Filya). "
                 "Ron ve Topa ayrı yönlere yürüyor ve ikisi de ayın kendi peşinden geldiğini sanıyor! Tek ay iki yöne birden gidemez, yani kimseyle kovalamaca oynamıyor. “Hey ay, ebe sensin!” "
                 "Rüzgar mı? Filya uzun kulaklarıyla dinliyor: kulakları kıpırdamıyor, atkısı sallanmıyor, hiç rüzgar yok. Ron oraya koşup geri dönüyor, ay da onunla birlikte gidip geliyor. Rüzgar Ron'la bir oraya bir buraya dönmez, bulutlar da biz dururken kayar. Ron aydan saklanıyor bile, ama ay hâlâ orada! "
                 "Filya haklıymış: ağaca on adımda gidilir, aya gidilmez. Ay ormandan, dağlardan, bulutlardan daha uzak. Sadece küçük görünüyor, aslında dünyadaki bütün dağlardan büyük! Tren gece gündüz gitse, aya varması neredeyse altı ay sürerdi. "
                 "Deney: Filya ileri yürüyor, ağaç geriye kaçıyor, ama ay olduğu yerde duruyor. Yakındaki hızla geriye kaçar, uzaktaki neredeyse durur. Ağaçlar ve çitler geride kalır, ay ise hep bizimle, o yüzden peşimizden geliyor gibi görünür. Evde deneyin: parmağınızı burnunuzun önüne koyun, bir gözle, sonra öbür gözle bakın, parmak zıplıyor! Ay zıplamıyor. Yakındaki koşar, uzaktaki durur! "
                 "Topa büyükannesine trenle gittiğini hatırlıyor: direkler hızla geçiyordu, uzaktaki dağlar yavaş yavaş kayıyordu, ay da bütün gece penceresinden baktı. Otobüste de böyle. Güneş de peşimizden geliyor gibi görünür, o aydan da çok daha uzak. "
                 "Güvenlik: akşamları sadece büyüklerle geziniriz, uzağa kaçmayız; karanlıkta koşmayız, ayağımız takılabilir (Ron düşüyor!); güneşe asla bakmayız, gözlerimiz acır. "
                 "Bilmeceler ve “Koşar mı, durur mu?” oyunu: çit, uzaktaki dağ, yol kenarındaki ağaç, ay, ev, lamba, güneş, uzaktaki orman, yıldızlar (Ron yanılıyor ve horoz gibi ötüyor!), direkler ve oyuna çağrılan Ron. "
                 "Gece Ron ayın izlerini kokluyor ve Filya'ya sarılıyor: “Ron, burnun soğuk, hem de ıslak!” "
                 "Peki köpeklerin burnu neden ıslak?\n\n"
                 "Ay, neden peşimizden geliyor gibi göründüğü, yakın ve uzak, ve güvenlik (akşam büyüklerle gezmek, güneşe bakmamak) hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #ay")},
 'id': {'title': "🌙 BULAN MENGIKUTI KITA?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 67",
        'desc': ("🌙 Malam hari di halaman. Topa berlari ke Barsik — lalu jatuh! Buk! Ron melihat ke langit: “Lihat! Bulan mengikutiku lagi!” Kenapa bulan mengikuti kita?\n\n"
                 "Tiga tebakan: bulan itu teman Ron dan mau main kejar-kejaran (Ron), bulan didorong angin seperti awan kecil (Topa), bulan cuma jauh, jauh sekali (Filya). "
                 "Ron dan Topa berjalan ke arah berbeda — dan masing-masing merasa bulan mengikutinya! Satu bulan tidak bisa ke dua arah sekaligus, jadi bulan tidak main kejar-kejaran dengan siapa pun. “Bulan, sekarang kamu yang jaga!” "
                 "Apa karena angin? Filya mendengarkan dengan telinganya yang panjang: telinganya tidak bergerak, syalnya diam — tidak ada angin sama sekali. Ron lari ke sana dan balik lagi, dan bulan ikut ke sana dan balik lagi. Angin tidak berbelok ikut Ron ke sana kemari, dan awan tetap bergerak walaupun kita diam. Ron bahkan sembunyi dari bulan — tapi bulan masih ada! "
                 "Tebakan Filya betul: ke pohon bisa jalan sepuluh langkah, tapi ke bulan tidak bisa. Bulan lebih jauh dari hutan, dari gunung, dari awan. Bulan cuma kelihatan kecil — sebenarnya bulan lebih besar dari semua gunung di dunia! Kereta butuh hampir setengah tahun untuk sampai ke sana, siang dan malam. "
                 "Percobaan: Filya berjalan ke depan, pohon lari ke belakang, tapi bulan tetap di tempatnya. Yang dekat cepat lari ke belakang, yang jauh hampir diam. Pohon dan pagar tertinggal di belakang, tapi bulan selalu bersama kita — makanya bulan seperti mengikuti kita. Coba di rumah: taruh jari di depan hidung, lihat dengan satu mata, lalu dengan mata yang lain — jarinya melompat! Bulan tidak. Yang dekat lari, yang jauh diam! "
                 "Topa ingat naik kereta ke rumah nenek: tiang-tiang lewat cepat, gunung yang jauh bergerak pelan-pelan, dan bulan mengintip jendelanya semalaman. Naik bus juga begitu. Matahari juga seperti mengikuti kita — matahari jauh lebih jauh dari bulan. "
                 "Keamanan: kalau malam, jalan-jalan hanya dengan orang dewasa dan jangan lari jauh-jauh; jangan lari-lari di tempat gelap, bisa tersandung (Ron jatuh!); dan jangan pernah melihat matahari, matanya sakit. "
                 "Teka-teki dan permainan “Lari atau diam?”: pagar, gunung yang jauh, pohon di pinggir jalan, bulan, rumah, lampu jalan, matahari, hutan yang jauh, bintang (Ron salah dan harus berkokok!), tiang — dan Ron kalau dipanggil main. "
                 "Malam hari Ron mengendus mencari jejak bulan, lalu memeluk Filya: “Ron, hidungmu dingin! Basah juga!” "
                 "Lalu kenapa hidung anjing basah?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang bulan, kenapa bulan seperti mengikuti kita, tentang dekat dan jauh, dan keamanan: jalan malam bersama orang dewasa dan tidak melihat matahari.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
