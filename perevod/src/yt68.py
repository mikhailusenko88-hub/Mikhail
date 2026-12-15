# Названия и описания серии 68 «Почему у собак нос мокрый?!» на 10 языках для YouTube (14.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское (схема из заметки 12.12 «названия и запас»): «🐶 НОС МОКРЫЙ?! Почему у собак нос мокрый | Кот Барсик | Новая серия 68».
#   В названиях на языках — картинка-удивление «МОКРЫЙ НОС?!» на языке, дальше как в yt67.py (бренд | главный запрос | «серия» N), как делает trTitle (lang_lib.js):
#   пояснение «Почему у собак нос мокрый» в названия других языков не входит. ja — «？！», ar — «؟!», fr — пробел перед «?!», es — «¿…?!».
#   Картинка — те же слова, что «нос мокрый» в tr68.py (wet nose / nariz mojada / nariz molhado / गीली नाक / nasse Nase / nez mouillé / أنف مبلل / はなが、ぬれてる / ıslak burun / hidung basah):
#   WET NOSE?! / ¿NARIZ MOJADA?! / NARIZ MOLHADO?! / गीली नाक?! / NASSE NASE?! / NEZ MOUILLÉ ?! / أنف مبلل؟! / はなが、ぬれてる？！ / ISLAK BURUN?! / HIDUNG BASAH?!
#   (tr — заглавная от «ı» — «I» без точки: ıslak → ISLAK; бренд «Kedi Barsik» как в lang_lib.js.)
# Вид — как yt67.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос серии — как «Новый вопрос (конец серии)» в tr67.py и вопрос в tr68.py, в первом абзаце описания:
#   Why do dogs have wet noses? / ¿Por qué los perros tienen la nariz mojada? / Por que o nariz do cachorro é molhado? / कुत्तों की नाक गीली क्यों होती है? / Warum haben Hunde eine nasse Nase? /
#   Pourquoi les chiens ont le nez mouillé ? / لماذا أنف الكلب مبلل؟ / いぬの、はなは、どうして、ぬれてるの？ (в описании — …ぬれてるのでしょう？, как в yt67) / Köpeklerin burnu neden ıslak? /
#   Kenapa hidung anjing basah?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; завязка с вопросом — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, завязка, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr68.py: нос мокрый / сухой / влажный / холодный; нюхать (sniff / oler / farejar / सूँघना / schnuppern / renifler / يشم / かぐ / koku almak / mencium); миска, водичка, роса,
#   кухня, крошки от печенья, лапка, запахи — крошечные частички, прилипают; собаки не потеют, как мы, — остывают носом и языком, дышат с открытым ртом; щенок; хозяин собаки; с мылом;
#   игра «Мокрый или сухой?» и звуки («Нюх-нюх!», «Пых-пых-пых!», «Бух!») — как в tr68.py.
#   Пятый хэштег в 60–67 — тема серии (зима, эхо, кошки, живот, луна), здесь — собаки (#dogs, #perros, #cachorro, #कुत्ता, #hunde, #chien, #الكلب, #いぬ, #köpek).
# Наука — как в репликах: нос сам понемножку делает влагу, собака облизывает нос; к мокрому носу запахи прилипают, как крошки к мокрой лапке; сухой нос после сна — нормально.
# Безопасность — как в репликах: чужую собаку без спроса не трогаем, сначала спрашиваем взрослых и хозяина (собака может испугаться); после игры с собакой моем руки с мылом; не носимся.
# Последний вопрос — название 69-й (как «Новый вопрос (конец серии)» в tr68.py): Why does a balloon fly up? / ¿Por qué el globo vuela hacia arriba? / Por que o balão voa para cima? /
#   गुब्बारा ऊपर क्यों उड़ जाता है? / Warum fliegt der Luftballon nach oben? / Pourquoi le ballon s'envole vers le ciel ? / لماذا يصعد البالون؟ / ふうせんは、どうして、上へ、いくの？
#   (в описании — …いくのでしょう？) / Balon neden yukarı uçar? / Kenapa balon terbang ke atas?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt68.py печатает обе длины; 🐶 — 1 знак по len() и 2 в UTF-16). Номер серии влез во всех 10 языках.
YT = {
 'en': {'title': "🐶 WET NOSE?! | Barsik the Cat | Cartoon for Kids | Episode 68",
        'desc': ("🐶 Morning in the yard. Filya carries a bone to Ron — and falls! Boom! Ron sniffs: “Sniff, sniff! A bone!” Filya laughs: “Eek! Ron, your nose is wet! And cold!” Why do dogs have wet noses?\n\n"
                 "Three guesses: Ron's nose drinks water from his bowl (Ron), it's melted snow — Ron sniffed a snowdrift (Filya), a wet nose sniffs better (Topa). "
                 "Ron hasn't had a drink since morning. He wipes his nose with his paw, nice and dry, they wait — one, two, three — and it's wet again! The nose gets wet by itself: it makes its own water, a little bit, all the time. And Ron licks his nose with his tongue — he washes it like a kitten! "
                 "In the kitchen, it's warm and there's no snow, but Ron's nose is wet and cold again. So it isn't the snow. Sometimes Ron's nose is dry in the morning: while a puppy sleeps, he doesn't lick his nose. That's normal — a healthy puppy's nose can be dry and can be wet. "
                 "The guessing game: with his eyes closed, Ron finds everyone by smell — honey and Topa, a carrot and Filya, cheese and Pik, a ginger kitten who ate fish — Barsik! Dogs have the best sense of smell. The experiment: Filya dips one paw in a bowl of water, keeps the other dry, and touches cookie crumbs. The crumbs stick to the wet paw and fall off the dry one! Smells are tiny, tiny bits that fly in the air. They stick to a wet nose, like crumbs to a wet paw. Topa was right: a wet nose sniffs better! Try it at home: one hand wet, one hand dry — and touch some crumbs. "
                 "Why is the nose cold? Blow on a wet finger — it's cold right away! A little breeze cools a wet nose, and that helps a puppy cool down when it's hot. We sweat, but dogs don't sweat like we do: they cool down with their nose and tongue and breathe with their mouths open. Pant, pant, pant! Kittens, bunnies, and bear cubs have damp noses too — Topa can smell honey from far, far away! "
                 "In the yard, Filya hides the bone, and Ron finds it with his nose — but falls into a hole. Boom! Don't race around — watch where you step. "
                 "Safety: we don't touch someone else's dog without asking — first we ask the grown-ups and the dog's owner. If the owner says no, then no: the dog doesn't know you and might get scared. And after playing with a dog, we wash our hands with soap — even after playing with Ron! "
                 "Riddles (a rubber boot? No, a dog's nose!) and the game “Wet or dry?”: a puppy that runs and plays, a puppy that just woke up, a paw dipped in the bowl, a mitten on a warm radiator, Ron's tongue in the heat, a kitten's nose (Ron gets it wrong and wags his tail!), a bunny's nose — and Ron when he climbs out of a snowdrift. "
                 "In the evening, Topa's new balloon smells like rubber and pulls up to the sky: “Hold on tight, Topa!” "
                 "And why does a balloon fly up?\n\n"
                 "A kind educational cartoon for kids about dogs, why their noses are wet and cold, how smells work, and safety: asking before touching someone else's dog and washing your hands after playing.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #dogs #learningforkids")},
 'es': {'title': "🐶 ¿NARIZ MOJADA?! | Barsik el Gato | Dibujos animados para niños | Episodio 68",
        'desc': ("🐶 De mañana, en el patio. Filya le lleva un huesito a Ron… ¡y se cae! ¡Pum! Ron olfatea: «¡Snif, snif! ¡Un huesito!». Filya se ríe: «¡Ay! ¡Ron, tienes la nariz mojada! ¡Y fría!». ¿Por qué los perros tienen la nariz mojada?\n\n"
                 "Tres ideas: la nariz de Ron toma agüita del tazón (Ron), es nieve derretida: Ron olió la nieve (Filya), con la nariz mojada se huele mejor (Topa). "
                 "Ron no ha tomado nada desde la mañana. Se seca la nariz con la patita, esperan —uno, dos, tres— ¡y otra vez mojada! La nariz se moja sola: hace agüita solita, poquito, todo el tiempo. Y Ron se lame la nariz con la lengüita: ¡se la lava como un gatito! "
                 "En la cocina hace calorcito y no hay nieve, pero la nariz de Ron otra vez está mojada y fría. No es la nieve. A veces, en la mañana, Ron tiene la nariz seca: dormido, el cachorrito no se lame la nariz. Es normal: un cachorrito sano puede tener la nariz seca o mojada. "
                 "El juego de adivinar: con los ojitos cerrados, Ron encuentra a todos por el olor: la miel y Topa, la zanahoria y Filya, el queso y Pik, un gatito naranja que comió pescado… ¡Barsik! Los perros tienen el mejor olfato. El experimento: Filya moja una patita en el tazón, deja la otra seca y toca migas de galleta. ¡Las migas se pegan a la patita mojada y de la seca se caen! Los olores son partículas chiquititas que vuelan en el aire. Se pegan a la nariz mojada como las migas a la patita mojada. ¡Topa acertó: con la nariz mojada se huele mejor! Pruébalo en casa: una manita mojada, la otra seca, y toca unas migas. "
                 "¿Y por qué está fría? Sopla un dedito mojado: ¡enseguida da frío! El vientito enfría la nariz mojada, y eso refresca al cachorrito cuando hace calor. Nosotros sudamos, pero los perros no sudan como nosotros: se refrescan con la nariz y la lengüita, y respiran con la boca abierta. ¡Uf, uf, uf! Los gatitos, los conejitos y los ositos también tienen la nariz húmeda: ¡Topa huele la miel desde lejísimos! "
                 "En el patio, Filya esconde el huesito y Ron lo encuentra con la nariz… pero se cae en un hoyo. ¡Pum! No corras así: mira dónde pisas. "
                 "Seguridad: un perro ajeno no se toca sin permiso; primero preguntamos a los adultos y al dueño. Si el dueño dice que no, es que no: el perro no te conoce y se puede asustar. Y después de jugar con un perro, nos lavamos las manos con jabón… ¡hasta después de jugar con Ron! "
                 "Adivinanzas (¿una bota de goma? ¡No, la nariz del perro!) y el juego «¿Mojado o seco?»: un cachorrito que corre y juega, un cachorrito recién despierto, una patita mojada en el tazón, un guante sobre el radiador calentito, la lengüita de Ron cuando hace calor, la nariz de un gatito (¡Ron se equivoca y mueve la colita!), la nariz de un conejito… y Ron cuando sale de un montón de nieve. "
                 "Al atardecer, el globo nuevo de Topa huele a goma y tira hacia el cielo: «¡Agárralo fuerte, Topa!». "
                 "¿Y por qué el globo vuela hacia arriba?\n\n"
                 "Dibujos animados educativos para niños sobre los perros, por qué tienen la nariz mojada y fría, cómo funcionan los olores, y la seguridad: preguntar antes de tocar un perro ajeno y lavarse las manos después de jugar.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #perros #niños")},
 'pt': {'title': "🐶 NARIZ MOLHADO?! | Barsik o Gato | Desenho animado infantil | Episódio 68",
        'desc': ("🐶 De manhã, no quintal. O Filya leva um ossinho para o Ron — e cai! Bum! O Ron fareja: “Snif, snif! Um ossinho!” O Filya ri: “Ai! Ron, o seu nariz está molhado! E gelado!” Por que o nariz do cachorro é molhado?\n\n"
                 "Três palpites: o nariz do Ron bebe aguinha da tigela (Ron), é neve derretida — o Ron cheirou a neve (Filya), o nariz molhado fareja melhor (Topa). "
                 "O Ron não bebeu nada desde cedo. Ele seca o nariz com a patinha, todos esperam — um, dois, três — e o nariz molhou de novo! O nariz molha sozinho: faz aguinha sozinho, pouquinho, o tempo todo. E o Ron lambe o nariz com a linguinha — lava o nariz que nem um gatinho! "
                 "Na cozinha está quentinho e não tem neve, mas o nariz do Ron está molhado e gelado de novo. Então não é a neve. Às vezes, de manhã, o nariz do Ron fica seco: dormindo, o filhote não lambe o nariz. É normal — o filhote saudável pode ter o nariz seco ou molhado. "
                 "O jogo de adivinhar: de olhinhos fechados, o Ron acha todo mundo pelo cheiro — o mel e o Topa, a cenoura e o Filya, o queijo e o Pik, um gatinho laranja que comeu peixe — o Barsik! Os cachorros têm o melhor faro. A experiência: o Filya molha uma patinha na tigela, deixa a outra seca e encosta nos farelos de biscoito. Os farelos grudam na patinha molhada e caem da seca! Os cheiros são pedacinhos bem pequenininhos que voam no ar. Eles grudam no nariz molhado, como os farelos na patinha molhada. O Topa acertou: o nariz molhado fareja melhor! Tente em casa: uma mãozinha molhada, a outra seca — e toque nos farelos. "
                 "E por que o nariz é gelado? Sopre o dedinho molhado — logo dá frio! O ventinho esfria o nariz molhado, e isso refresca o filhote no calor. A gente sua, mas os cachorros não suam como a gente: eles se refrescam com o nariz e a linguinha e respiram de boca aberta. Uf, uf, uf! Os gatinhos, os coelhinhos e os ursinhos também têm o nariz úmido — o Topa sente o cheiro de mel de longe! "
                 "No quintal, o Filya esconde o ossinho, e o Ron acha com o nariz — mas cai num buraco. Bum! Não corra assim: olhe onde pisa. "
                 "Segurança: cachorro dos outros a gente não toca sem pedir — primeiro perguntamos aos adultos e ao dono. Se o dono disser que não, então não: o cachorro não te conhece e pode se assustar. E depois de brincar com um cachorro, lavamos as mãos com sabão — até depois de brincar com o Ron! "
                 "Adivinhas (uma galocha? Não, o nariz do cachorro!) e o jogo “Molhado ou seco?”: o filhote que corre e brinca, o filhote que acabou de acordar, a patinha molhada na tigela, a luvinha no aquecedor quentinho, a linguinha do Ron no calor, o nariz do gatinho (o Ron erra e balança o rabinho!), o nariz do coelhinho — e o Ron quando sai de um monte de neve. "
                 "À noitinha, o balão novo do Topa tem cheiro de borracha e puxa para o céu: “Segura firme, Topa!” "
                 "E por que o balão voa para cima?\n\n"
                 "Desenho educativo para crianças sobre os cachorros, por que o nariz deles é molhado e gelado, como funcionam os cheiros, e segurança: pedir antes de tocar no cachorro dos outros e lavar as mãos depois de brincar.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #cachorro")},
 'hi': {'title': "🐶 गीली नाक?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 68",
        'desc': ("🐶 सुबह आँगन में फ़िल्या रॉन के लिए हड्डी ले जाता है — और गिर जाता है! धप! रॉन सूँघता है: “सूँ-सूँ! हड्डी है!” फ़िल्या हँसता है: “आई! रॉन, तुम्हारी नाक गीली है! और ठंडी भी!” कुत्तों की नाक गीली क्यों होती है?\n\n"
                 "तीन अंदाज़े: रॉन की नाक कटोरे से पानी पीती है (रॉन), ये पिघली हुई बर्फ़ है — रॉन ने बर्फ़ सूँघी थी (फ़िल्या), गीली नाक अच्छा सूँघती है (टोपा)। "
                 "रॉन ने सुबह से पानी नहीं पिया। वो पंजे से नाक पोंछकर सूखी कर लेता है, सब इंतज़ार करते हैं — एक, दो, तीन — और नाक फिर गीली! नाक अपने आप गीली होती है: वो ख़ुद थोड़ा-थोड़ा पानी बनाती है, हर समय। और रॉन जीभ से नाक चाटता है — बिल्ली के बच्चे की तरह नाक धोता है! "
                 "रसोई में गर्मी है और बर्फ़ नहीं है, फिर भी रॉन की नाक गीली और ठंडी है। यानी ये बर्फ़ की वजह से नहीं है। कभी-कभी सुबह रॉन की नाक सूखी होती है: सोते समय पिल्ला नाक नहीं चाटता। ये ठीक है — स्वस्थ पिल्ले की नाक कभी सूखी होती है, कभी गीली। "
                 "पहचानने का खेल: बंद आँखों से रॉन सबको गंध से पहचान लेता है — शहद और टोपा, गाजर और फ़िल्या, चीज़ और पिक, मछली खाकर आया नारंगी बिल्ली का बच्चा — बार्सिक! कुत्ते सबसे अच्छा सूँघते हैं। प्रयोग: फ़िल्या एक पंजा पानी के कटोरे में गीला करता है, दूसरा सूखा रखता है, और बिस्कुट के चूरों को छूता है। गीले पंजे पर चूरे चिपक जाते हैं, सूखे से गिर जाते हैं! गंध बहुत-बहुत छोटे कण होते हैं, जो हवा में उड़ते हैं। वो गीली नाक पर चिपकते हैं, जैसे गीले पंजे पर चूरे। टोपा सही था: गीली नाक अच्छा सूँघती है! घर पर करके देखो: एक हथेली गीली, दूसरी सूखी — और चूरों को छुओ। "
                 "नाक ठंडी क्यों है? गीली उँगली पर फूँको — तुरंत ठंडा! हवा गीली नाक को ठंडा करती है, और गर्मी में इससे पिल्ले को ठंडक मिलती है। हमें पसीना आता है, पर कुत्तों को हमारी तरह पसीना नहीं आता: वो नाक और जीभ से ठंडे होते हैं और मुँह खोलकर साँस लेते हैं। हाँफ-हाँफ-हाँफ! बिल्लियों, ख़रगोशों और भालुओं की नाक भी नम होती है — टोपा शहद दूर से सूँघ लेता है! "
                 "आँगन में फ़िल्या हड्डी छिपाता है, और रॉन उसे नाक से ढूँढ लेता है — पर गड्ढे में गिर जाता है। धप! ऐसे मत दौड़ो — पंजों के नीचे देखो। "
                 "सुरक्षा: पराए कुत्ते को बिना पूछे नहीं छूते — पहले बड़ों से और कुत्ते के मालिक से पूछते हैं। मालिक मना करे, तो नहीं छूना: कुत्ता तुम्हें नहीं जानता, वो डर सकता है। और कुत्ते के साथ खेलने के बाद साबुन से हाथ धोते हैं — रॉन के साथ खेलने के बाद भी! "
                 "पहेलियाँ (बारिश के बाद रबर का जूता? नहीं, कुत्ते की नाक!) और खेल “गीला या सूखा?”: दौड़ते-खेलते पिल्ले की नाक, अभी-अभी जागे पिल्ले की नाक, कटोरे में गीला किया पंजा, गर्म हीटर पर रखा दस्ताना, गर्मी में रॉन की जीभ, बिल्ली के बच्चे की नाक (रॉन ग़लती करता है और पूँछ हिलाता है!), ख़रगोश के बच्चे की नाक — और बर्फ़ के ढेर से निकला रॉन। "
                 "शाम को टोपा के नए गुब्बारे से रबर की गंध आती है, और वो आसमान की ओर खिंचता है: “कसकर पकड़ो, टोपा!” "
                 "पर गुब्बारा ऊपर क्यों उड़ जाता है?\n\n"
                 "कुत्तों के बारे में, उनकी नाक गीली और ठंडी क्यों होती है, गंध कैसे काम करती है, और सुरक्षा के बारे में — पराए कुत्ते को छूने से पहले पूछना और खेलने के बाद हाथ धोना — बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #कुत्ता")},
 'de': {'title': "🐶 NASSE NASE?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 68",
        'desc': ("🐶 Morgens im Hof. Filya bringt Ron einen Knochen – und fällt hin! Plumps! Ron schnuppert: „Schnupper, schnupper! Ein Knochen!“ Filya lacht: „Iih! Ron, deine Nase ist nass! Und kalt!“ Warum haben Hunde eine nasse Nase?\n\n"
                 "Drei Ideen: Rons Nase trinkt Wasser aus dem Napf (Ron), es ist geschmolzener Schnee – Ron hat am Schnee geschnuppert (Filya), eine nasse Nase schnuppert besser (Topa). "
                 "Ron hat seit dem Morgen nichts getrunken. Er wischt sich die Nase mit der Pfote ganz trocken, alle warten – eins, zwei, drei – und die Nase ist wieder nass! Die Nase wird von selbst nass: Sie macht ihr Wasser selbst, ein bisschen, die ganze Zeit. Und Ron leckt sich die Nase mit der Zunge – er wäscht sie wie ein Kätzchen! "
                 "In der Küche ist es warm und es gibt keinen Schnee, aber Rons Nase ist wieder nass und kalt. Es ist also nicht der Schnee. Morgens ist Rons Nase manchmal trocken: Im Schlaf leckt der Welpe die Nase nicht. Das ist normal – ein gesunder Welpe hat mal eine trockene, mal eine nasse Nase. "
                 "Das Ratespiel: Mit geschlossenen Augen erkennt Ron alle am Geruch – Honig und Topa, eine Möhre und Filya, Käse und Pik, ein rotes Kätzchen, das Fisch gegessen hat – Barsik! Hunde riechen am allerbesten. Der Versuch: Filya macht eine Pfote im Wassernapf nass, lässt die andere trocken und berührt Kekskrümel. An der nassen Pfote kleben die Krümel, von der trockenen fallen sie ab! Gerüche sind winzig kleine Teilchen, die in der Luft fliegen. Sie kleben an der nassen Nase wie Krümel an der nassen Pfote. Topa hatte recht: Eine nasse Nase schnuppert besser! Probier es zu Hause: eine Hand nass, eine trocken – und fass ein paar Krümel an. "
                 "Und warum ist die Nase kalt? Puste auf einen nassen Finger – sofort wird's kalt! Ein Lüftchen kühlt die nasse Nase, und das hilft dem Welpen, sich bei Hitze abzukühlen. Wir schwitzen, aber Hunde schwitzen nicht so wie wir: Sie kühlen sich mit Nase und Zunge ab und atmen mit offenem Mund. Hechel, hechel, hechel! Auch Kätzchen, Häschen und Bärchen haben eine feuchte Nase – Topa riecht Honig meilenweit! "
                 "Im Hof versteckt Filya den Knochen, und Ron findet ihn mit der Nase – aber er fällt in ein Loch. Plumps! Nicht so rennen – schau, wo du hintrittst. "
                 "Sicherheit: Einen fremden Hund fassen wir nicht ohne Fragen an – zuerst fragen wir die Erwachsenen und den Besitzer. Sagt der Besitzer Nein, dann nicht: Der Hund kennt dich nicht und kann sich erschrecken. Und nach dem Spielen mit einem Hund waschen wir die Hände mit Seife – sogar nach dem Spielen mit Ron! "
                 "Rätsel (ein Gummistiefel? Nein, eine Hundenase!) und das Spiel „Nass oder trocken?“: ein Welpe, der rennt und spielt, ein Welpe, der gerade aufwacht, eine Pfote aus dem Napf, ein Handschuh auf der warmen Heizung, Rons Zunge bei Hitze, die Nase von einem Kätzchen (Ron irrt sich und wedelt mit dem Schwanz!), die Nase von einem Häschen – und Ron, wenn er aus dem Schneehaufen kommt. "
                 "Am Abend riecht Topas neuer Luftballon nach Gummi und zieht nach oben: „Halt ihn fest, Topa!“ "
                 "Und warum fliegt der Luftballon nach oben?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Hunde, warum ihre Nase nass und kalt ist, wie Riechen funktioniert und über Sicherheit: vor dem Anfassen eines fremden Hundes fragen und nach dem Spielen Hände waschen.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #hunde")},
 'fr': {'title': "🐶 NEZ MOUILLÉ ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 68",
        'desc': ("🐶 Le matin, dans la cour. Filya apporte un os à Ron… et il tombe ! Boum ! Ron renifle : « Renifle, renifle ! Un os ! » Filya rit : « Aïe ! Ron, ton nez est mouillé ! Et froid ! » Pourquoi les chiens ont le nez mouillé ?\n\n"
                 "Trois idées : le nez de Ron boit de l'eau dans sa gamelle (Ron), c'est la neige fondue – Ron a reniflé la neige (Filya), un nez mouillé renifle mieux (Topa). "
                 "Ron n'a rien bu depuis ce matin. Il essuie son nez avec sa patte, bien sec, on attend – un, deux, trois – et il est encore mouillé ! Le nez se mouille tout seul : il fabrique son eau, un petit peu, tout le temps. Et Ron se lèche le nez avec sa langue : il se lave le nez comme un chaton ! "
                 "Dans la cuisine, il fait chaud et il n'y a pas de neige, mais le nez de Ron est encore mouillé et froid. Ce n'est donc pas la neige. Le matin, le nez de Ron est parfois sec : en dormant, le chiot ne se lèche pas le nez. C'est normal : un chiot en bonne santé a le nez parfois sec, parfois mouillé. "
                 "Le jeu des devinettes : les yeux fermés, Ron reconnaît tout le monde à l'odeur – le miel et Topa, une carotte et Filya, le fromage et Pik, un chaton roux qui a mangé du poisson… Barsik ! Les chiens ont le meilleur flair. L'expérience : Filya mouille une patte dans la gamelle d'eau, garde l'autre sèche et touche des miettes de biscuit. Les miettes collent à la patte mouillée et tombent de la patte sèche ! Les odeurs, ce sont de minuscules petits morceaux qui volent dans l'air. Ils collent au nez mouillé, comme les miettes à la patte mouillée. Topa avait raison : un nez mouillé renifle mieux ! Essaie à la maison : une main mouillée, l'autre sèche, et touche des miettes. "
                 "Et pourquoi le nez est froid ? Souffle sur un doigt mouillé : tout de suite, c'est froid ! Un petit vent refroidit le nez mouillé, et ça aide le chiot à se rafraîchir quand il fait chaud. Nous, on transpire, mais les chiens ne transpirent pas comme nous : ils se rafraîchissent avec le nez et la langue, et respirent la bouche ouverte. Pff, pff, pff ! Les chatons, les petits lapins et les oursons ont aussi le nez humide – Topa sent le miel de très loin ! "
                 "Dans la cour, Filya cache l'os, et Ron le trouve avec son nez… mais il tombe dans un trou. Boum ! On ne fonce pas : on regarde où on marche. "
                 "Sécurité : on ne touche pas le chien des autres sans demander ; d'abord, on demande aux grands et au maître du chien. Si le maître dit non, c'est non : le chien ne te connaît pas, il peut avoir peur. Et après avoir joué avec un chien, on se lave les mains avec du savon… même après avoir joué avec Ron ! "
                 "Des devinettes (une botte de pluie ? Non, le nez du chien !) et le jeu « Mouillé ou sec ? » : un chiot qui court et qui joue, un chiot qui vient de se réveiller, une patte mouillée dans la gamelle, une moufle sur le radiateur chaud, la langue de Ron quand il fait chaud, le nez d'un chaton (Ron se trompe et remue la queue !), le nez d'un petit lapin… et Ron quand il sort d'un tas de neige. "
                 "Le soir, le nouveau ballon de Topa sent le caoutchouc et tire vers le ciel : « Topa, tiens-le bien ! » "
                 "Mais pourquoi le ballon s'envole vers le ciel ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les chiens, pourquoi leur nez est mouillé et froid, comment marchent les odeurs, et sur la sécurité : demander avant de toucher le chien des autres et se laver les mains après avoir joué.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #chien")},
 'ar': {'title': "🐶 أنف مبلل؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 68",
        'desc': ("🐶 في الصباح في الفناء، يحمل فيليا عظمة إلى رون… فيقع! بوم! يشم رون: شم، شم! عظمة! ويضحك فيليا: يا رون، أنفك مبلل! وبارد! لماذا أنف الكلب مبلل؟\n\n"
                 "ثلاث أفكار: أنف رون يشرب الماء من الوعاء (رون)، إنه ثلج ذائب، فرون شم الثلج (فيليا)، الأنف المبلل يشم أفضل (توبا). "
                 "رون لم يشرب منذ الصباح. يمسح أنفه بيده حتى يجف، وينتظرون: واحد، اثنان، ثلاثة، فيبتل أنفه ثانية! الأنف يصنع الماء وحده، قليلا دائما. ورون يلعق أنفه بلسانه، ويغسله مثل القطة! "
                 "المطبخ دافئ ولا ثلج فيه، وأنف رون مبلل وبارد. إذن ليس الثلج. أحيانا يجف أنف رون في الصباح: الجرو النائم لا يلعق أنفه. هذا طبيعي، فأنف الجرو السليم يكون جافا ومبللا. "
                 "لعبة التخمين: يغمض رون عينيه ويعرف الجميع بالرائحة: العسل وتوبا، الجزر وفيليا، الجبن وبيك، وقط برتقالي أكل سمكا: بارسيك! للكلاب أقوى حاسة شم. التجربة: يبلل فيليا يدا في وعاء الماء، ويترك الأخرى جافة، ويلمس فتات البسكويت. فيلتصق الفتات باليد المبللة، ويسقط عن الجافة! الروائح ذرات صغيرة جدا تطير في الهواء، وتلتصق بالأنف المبلل كالفتات باليد المبللة. فكرة توبا صحيحة: الأنف المبلل يشم أفضل! جربوا في البيت: كف مبللة وأخرى جافة، والمسوا الفتات. "
                 "ولماذا الأنف بارد؟ انفخوا على إصبع مبلل، فيبرد فورا! النسيم يبرد الأنف المبلل، وهذا يبرد الجرو في الحر. نحن نعرق، والكلاب لا تعرق مثلنا: تبرد بالأنف واللسان، وتتنفس بفم مفتوح. لهث، لهث! والقطط والأرانب والدببة أنوفها رطبة أيضا، وتوبا يشم العسل من بعيد! "
                 "في الفناء يخبئ فيليا العظمة، فيجدها رون بأنفه، لكنه يقع في حفرة. بوم! لا نركض هكذا، وننتبه لأقدامنا. "
                 "السلامة: لا نلمس كلب غيرنا دون إذن، ونسأل الكبار وصاحب الكلب أولا. وإن قال صاحبه لا، فلا: الكلب لا يعرفك وقد يخاف. وبعد اللعب مع كلب نغسل أيدينا بالصابون، حتى بعد اللعب مع رون! "
                 "ألغاز (حذاء بعد المطر؟ لا، أنف الكلب!)، ولعبة «مبلل أم جاف؟»: أنف جرو يركض ويلعب، أنف جرو استيقظ للتو، يد بللناها في الوعاء، قفاز على المدفأة الدافئة، لسان رون في الحر، أنف القطة (رون يخطئ ويهز ذيله!)، أنف الأرنب، ورون حين يخرج من كومة الثلج. "
                 "وفي المساء، بالون توبا الجديد رائحته مطاط، ويشد إلى السماء: أمسكه جيدا يا توبا! "
                 "ولماذا يصعد البالون؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الكلاب، ولماذا أنوفها مبللة وباردة، وكيف نشم الروائح، وعن السلامة: الاستئذان قبل لمس كلب غيرنا وغسل اليدين بعد اللعب، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الكلب")},
 'ja': {'title': "🐶 はなが、ぬれてる？！ | ねこのバルシク | 子供向けアニメ | 第68話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🐶 あさの、にわ。フィーリャが、ロンに、ほねを、もっていって、ドスン！ロンが、クンクン、「ほねだ！」フィーリャが、わらって、「ロン、はなが、ぬれてる！つめたい！」いぬの、はなは、どうして、ぬれてるのでしょう？"
                 "考えは三つ：はなが、おさらの、おみずを、のむ（ロン）、ゆきを、かいだから、とけた、ゆき（フィーリャ）、ぬれた、はなは、よく、かげる（トパ）。"
                 "ロンは、あさから、なにも、のんでいません。はなを、ふいて、まつと、いち、に、さん、また、ぬれた！はなは、じぶんで、すこしずつ、おみずを、つくるのです。それに、ロンは、こねこみたいに、したで、はなを、なめます。"
                 "だいどころは、あたたかくて、ゆきも、ないのに、ロンの、はなは、ぬれてて、つめたい。ゆきでは、ありません。ねてる、あいだは、はなを、なめないので、おきた、ばかりの、はなは、かわいてる、ことも。げんきな、こいぬなら、ふつうです。"
                 "あてっこ：ロンは、目を、つぶって、においで、みんなを、あてます。はちみつと、トパ、にんじんと、フィーリャ、チーズと、ピク、おさかなを、たべた、オレンジの、こねこ、バルシク！いぬは、いちばん、はなが、いいのです。じっけん：フィーリャが、かたほうの、てを、ぬらして、クッキーの、くずに、さわると、ぬれた、てには、くずが、くっついて、かわいた、てからは、おちた！においは、くうきの、なかを、とぶ、ちいさな、つぶ。ぬれた、はなに、くっつくのです。トパの考えが、あたり！おうちでも、やってみて。"
                 "どうして、つめたいの？ぬれた、ゆびに、いきを、ふきかけると、すぐ、つめたい！かぜで、ぬれた、はなが、ひえて、あつい、ひに、こいぬを、すずしく、します。いぬは、ぼくたちみたいには、あせを、かかないので、はなと、したで、ひやして、くちを、あけて、いきを、します。ハッハッハッ！ねこも、うさぎも、くまも、はなが、しめってる。トパは、はちみつが、とおくからでも、わかる！"
                 "にわで、フィーリャが、ほねを、かくすと、ロンは、はなで、みつけるけど、あなに、ドスン！はしりまわらず、あしもとを、見てね。"
                 "あんぜん：よその、いぬは、きかないで、さわらない。まず、おとなと、かいぬしに、きこう。だめと、いわれたら、さわらない。いぬは、きみを、しらないから、こわがるかも。いぬと、あそんだら、せっけんで、てを、あらおう。ロンとでもね！"
                 "なぞなぞ（ながぐつ？いいえ、いぬの、はな！）と、「ぬれてる？かわいてる？」ゲーム。あそぶ、こいぬの、はな、おきた、ばかりの、こいぬの、はな、おさらで、ぬらした、て、あたたかい、ストーブの、うえの、てぶくろ、あつい、ときの、ロンの、した、こねこの、はな（ロンは、まちがえて、しっぽを、ふる！）、うさぎの、はな、そして、ゆきの、やまから、出てきた、ロン。"
                 "ゆうがた、トパの、あたらしい、ふうせんは、ゴムの、においで、そらへ、ひっぱります。「しっかり、もって、トパ！」"
                 "では、ふうせんは、どうして、上へ、いくのでしょう？\n\n"
                 "いぬの、はなが、ぬれてて、つめたい、わけ、においの、ふしぎ、そして、よその、いぬは、きいてから、あそんだら、てを、あらう、あんぜんの、おやくそくを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #いぬ")},
 'tr': {'title': "🐶 ISLAK BURUN?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 68",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🐶 Sabah bahçede Filya Ron'a kemik götürüyor ve düşüyor! Güm! Ron kokluyor: “Kokluyorum… bir kemik!” Filya gülüyor: “Aa, Ron, burnun ıslak, hem de soğuk!” Köpeklerin burnu neden ıslak?\n\n"
                 "Üç tahmin: Ron'un burnu kaptan su içiyor (Ron), bu erimiş kar, Ron karı kokladı (Filya), ıslak burun daha iyi koku alır (Topa). "
                 "Ron sabahtan beri su içmedi. Burnunu patisiyle kupkuru siliyor, bekliyorlar, bir, iki, üç, burnu yine ıslak! Burun kendiliğinden ıslanıyor: suyu azar azar, hep kendisi yapıyor. Ron da burnunu diliyle yalıyor, yavru kedi gibi yıkıyor! "
                 "Mutfak sıcacık, kar da yok, ama Ron'un burnu yine ıslak ve soğuk. Demek kar değil. Sabahları Ron'un burnu bazen kuru oluyor: yavru uykuda burnunu yalamaz. Bu normal, sağlıklı yavrunun burnu bazen kuru, bazen ıslak olur. "
                 "Tahmin oyunu: Ron gözleri kapalı herkesi kokusundan buluyor, bal ve Topa, havuç ve Filya, peynir ve Pik, balık yemiş turuncu bir kedicik, Barsik! Köpeklerin burnu en iyisi. Deney: Filya bir patisini su kabında ıslatıyor, öbürünü kuru bırakıyor ve kurabiye kırıntılarına dokunuyor. Kırıntılar ıslak patiye yapışıyor, kurudan düşüyor! Kokular havada uçan minicik parçacıklardır, ıslak patiye kırıntılar gibi ıslak buruna yapışırlar. Topa'nın tahmini doğru: ıslak burun daha iyi koku alır! Evde deneyin: bir eliniz ıslak, öbürü kuru olsun, kırıntılara dokunun. "
                 "Burun neden soğuk? Islak parmağınıza üfleyin, hemen soğuk olur! Rüzgar ıslak burnu serinletir, bu da sıcakta yavruyu serinletir. Biz terleriz, köpekler bizim gibi terlemez: burunları ve dilleriyle serinlerler, ağızları açık nefes alırlar. Pöf pöf pöf! Kedilerin, tavşanların ve ayıların burnu da nemli olur, Topa balı uzaktan koklar! "
                 "Bahçede Filya kemiği saklıyor, Ron onu burnuyla buluyor, ama bir çukura düşüyor. Güm! Böyle koşmayız, ayağımızın altına bakarız. "
                 "Güvenlik: başkasının köpeğine sormadan dokunmayız, önce büyüklere ve köpeğin sahibine sorarız. Sahibi olmaz derse olmaz: köpek seni tanımıyor, korkabilir. Köpekle oynadıktan sonra ellerimizi sabunla yıkarız, Ron'la oynadıktan sonra bile! "
                 "Bilmeceler (lastik çizme mi? Hayır, köpek burnu!) ve “Islak mı, kuru mu?” oyunu: koşup oynayan yavrunun burnu, yeni uyanan yavrunun burnu, kapta ıslatılan pati, sıcak kaloriferin üstündeki eldiven, sıcakta Ron'un dili, yavru kedinin burnu (Ron yanılıyor ve kuyruğunu sallıyor!), yavru tavşanın burnu ve kar yığınından çıkan Ron. "
                 "Akşam Topa'nın yeni balonu lastik kokuyor ve göğe çekiyor: “Sıkı tut Topa!” "
                 "Peki balon neden yukarı uçar?\n\n"
                 "Köpekler, burunlarının neden ıslak ve soğuk olduğu, kokular ve güvenlik (başkasının köpeğine sormadan dokunmamak, oyundan sonra elleri yıkamak) hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #köpek")},
 'id': {'title': "🐶 HIDUNG BASAH?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 68",
        'desc': ("🐶 Pagi hari di halaman. Filya membawa tulang untuk Ron — lalu jatuh! Buk! Ron mengendus: “Endus, endus! Tulang!” Filya tertawa: “Aih! Ron, hidungmu basah! Dingin juga!” Kenapa hidung anjing basah?\n\n"
                 "Tiga tebakan: hidung Ron minum air dari mangkuk (Ron), itu salju yang meleleh — Ron mencium salju (Filya), hidung basah lebih pintar mencium (Topa). "
                 "Ron belum minum sejak pagi. Dia lap hidungnya pakai kaki sampai kering, semua menunggu — satu, dua, tiga — hidungnya basah lagi! Hidung basah sendiri: hidung membuat air sendiri, sedikit-sedikit, terus. Ron juga menjilat hidungnya pakai lidah — seperti anak kucing mencuci hidung! "
                 "Di dapur hangat dan tidak ada salju, tapi hidung Ron tetap basah dan dingin. Jadi bukan karena salju. Kadang pagi-pagi hidung Ron kering: waktu tidur, anak anjing tidak menjilat hidung. Itu normal — hidung anak anjing yang sehat bisa kering, bisa basah. "
                 "Main tebak-tebakan: dengan mata tertutup, Ron menebak semua dari baunya — madu dan Topa, wortel dan Filya, keju dan Pik, anak kucing oranye yang makan ikan — Barsik! Penciuman anjing paling hebat. Percobaan: Filya mencelupkan satu kaki ke mangkuk air, yang satu lagi tetap kering, lalu menyentuh remah kue. Remahnya menempel di kaki basah dan jatuh dari kaki kering! Bau itu butiran kecil sekali yang terbang di udara. Bau menempel di hidung basah, seperti remah di kaki basah. Tebakan Topa betul: hidung basah lebih pintar mencium! Coba di rumah: satu tangan basah, satu lagi kering — lalu sentuh remah kue. "
                 "Kenapa hidungnya dingin? Tiup jari yang basah — langsung dingin! Angin membuat hidung basah jadi dingin, dan itu membantu anak anjing jadi sejuk waktu panas. Kita berkeringat, tapi anjing tidak berkeringat seperti kita: anjing jadi sejuk lewat hidung dan lidah, dan bernapas dengan mulut terbuka. Hosh, hosh, hosh! Anak kucing, anak kelinci, dan anak beruang juga punya hidung lembap — Topa bisa mencium madu dari jauh! "
                 "Di halaman, Filya menyembunyikan tulang, dan Ron menemukannya pakai hidung — tapi jatuh ke lubang. Buk! Jangan lari-lari begitu, lihat ke bawah. "
                 "Keamanan: anjing orang lain jangan dipegang tanpa izin — tanya dulu orang dewasa dan pemilik anjingnya. Kalau pemiliknya bilang tidak boleh, berarti tidak boleh: anjing itu tidak kenal kamu dan bisa takut. Setelah main dengan anjing, kita cuci tangan pakai sabun — habis main dengan Ron juga! "
                 "Teka-teki (sepatu bot? Bukan, hidung anjing!) dan permainan “Basah atau kering?”: hidung anak anjing yang lari dan main, hidung anak anjing yang baru bangun, kaki yang dicelup ke mangkuk, sarung tangan di atas pemanas yang hangat, lidah Ron waktu panas, hidung anak kucing (Ron salah dan harus goyang ekor!), hidung anak kelinci — dan Ron keluar dari kolam kecil. "
                 "Sore hari, balon baru Topa berbau karet dan menarik ke atas: “Pegang erat, Topa!” "
                 "Lalu kenapa balon terbang ke atas?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang anjing, kenapa hidungnya basah dan dingin, tentang bau, dan keamanan: minta izin sebelum memegang anjing orang lain dan cuci tangan setelah bermain.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
