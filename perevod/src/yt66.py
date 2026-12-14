# Названия и описания серии 66 «Почему в животе урчит?!» на 10 языках для YouTube (14.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское (схема из заметки 12.12 «названия и запас»): «🍞 ЖИВОТ БУРЧИТ?! Почему в животе урчит | Кот Барсик | Новая серия 66».
#   В названиях на языках — картинка-удивление «ЖИВОТ БУРЧИТ?!» на языке, дальше как в yt65.py (бренд | главный запрос | «серия» N), как делает trTitle (lang_lib.js):
#   пояснение «Почему в животе урчит» в названия других языков не входит. ja — «？！», ar — «؟!», fr — пробел перед «?!», es — «¿…?!».
#   Картинка — те же слова, что «урчит» в tr66.py (и вопрос Рона «Кто это бурчит?» в начале): WHAT'S RUMBLING IN MY TUMMY?! / ¿QUÉ RUGE EN MI PANCITA?! / A BARRIGA ESTÁ RONCANDO?! /
#   पेट गुड़गुड़ कर रहा है?! / DER BAUCH KNURRT?! / LE VENTRE GARGOUILLE ?! / البطن يقرقر؟! / おなかが、グーって、なった？！ / KARNIM GURULDIYOR?! / PERUT BERBUNYI?!
#   (tr — заглавная «I» без точки по-турецки: guruldıyor → GURULDIYOR; бренд «Kedi Barsik» как в lang_lib.js.)
# Вид — как yt65.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос серии — как «Новый вопрос (конец серии)» в tr65.py и в tr66.py, в первом абзаце описания:
#   Why does your tummy rumble? / ¿Por qué ruge la pancita? / Por que a barriga ronca? / पेट गुड़गुड़ क्यों करता है? / Warum knurrt der Bauch? / Pourquoi le ventre gargouille ? /
#   لماذا يقرقر البطن؟ / おなかは、どうして、グーって、なるの？ (в описании — …なるのでしょう？, как в yt65) / Karın neden guruldar? / Kenapa perut berbunyi?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; завязка с вопросом — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, завязка, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr66.py: живот = tummy / pancita / barriga / पेट / Bauch / ventre / البطن / おなか / karın / perut; урчит = rumbles / ruge / ronca / गुड़गुड़ करता है / knurrt / gargouille /
#   يقرقر / グーって なる / guruldar / berbunyi; звуки живота — rumble, grrr, ronc, गुड़-गुड़, knurr, grrr, قررر, グー, gurrr, kruuuk и blub, glu, glub, बुड़-बुड़, blubb, glou, بق, ポコッ, fokur, blup;
#   желудок / кишочки = stomach / intestines, estómago / intestinos, estômago / intestino, आमाशय / आँतें, Magen / Darm, estomac / intestins, المعدة / الأمعاء, いぶくろ / ちょう, mide / bağırsaklar,
#   lambung / usus; игра «Урчит или не урчит?» — как в tr66.py. id: «perut keroncongan» (так говорят про голодный живот) — один раз в описании, для поиска; в репликах — «berbunyi».
#   Пятый хэштег в 60–65 — тема серии (зима, эхо, кошки), здесь — живот (#tummy, #pancita, #barriga, #पेट, #bauch, #ventre, #البطن, #おなか, #karın).
# Здоровье и безопасность — как в репликах: перед едой всегда моем лапки с мылом (микробы крошечные, их не видно, животик может заболеть); не торопимся (кто глотает быстро, глотает и воздух),
#   маленький кусочек и жуём хорошо; на бегу не едим (можно поперхнуться), кушаем сидя и спокойно; к горячему чайнику не тянемся; урчать не стыдно, это нормально;
#   если животик сильно болит — сразу сказать маме или папе.
# Последний вопрос — название 67-й (как «Новый вопрос (конец серии)» в tr66.py): Why does the moon follow us? / ¿Por qué la luna nos sigue? / Por que a lua segue a gente? /
#   चाँद हमारे पीछे-पीछे क्यों आता है? / Warum folgt uns der Mond? / Pourquoi la lune nous suit ? / لماذا يتبعنا القمر؟ / おつきさまは、どうして、ついてくるの？ (в описании — …ついてくるのでしょう？) /
#   Ay neden peşimizden gelir? / Kenapa bulan mengikuti kita?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt66.py печатает обе длины; 🍞 — 1 знак по len() и 2 в UTF-16). Номер серии влез во всех 10 языках.
YT = {
 'en': {'title': "🍞 WHAT'S RUMBLING IN MY TUMMY?! | Barsik the Cat | Cartoon for Kids | Episode 66",
        'desc': ("🍞 Ron grabs a sandwich, runs to Barsik — and falls! Boom! And then something rumbles: “Rumble…” “Who's rumbling?” It's Ron's tummy! Why does your tummy rumble?\n\n"
                 "Three guesses: a kitten lives in Ron's tummy and purrs (Ron), it's an echo, like in an empty bucket (Filya), Ron is just hungry and his tummy is empty (Topa). "
                 "Barsik shows how kittens purr: “Purr, purr, purr…” — but Ron only goes “rumble” and “blub”! And a kitten wouldn't fit in a tummy anyway: cats purr with their throats, and a rumbling tummy is a totally different sound. "
                 "Filya calls into the bucket, and the echo answers; he calls to Ron's tummy — and the tummy answers: “Rumble!” Even when Ron is totally quiet, his tummy still rumbles. An echo needs a shout and hard walls, but the tummy is soft and rumbles by itself. "
                 "Ron didn't have breakfast — he's been running in the yard since morning! "
                 "What's inside the tummy? The stomach is like a soft little bag, and the intestines are like a long, soft tube. They're made of muscles that squeeze and relax all the time, all by themselves, pushing food, water, and air along. We swallow a little air when we eat and drink — and even more when we chatter with our mouth full. "
                 "The bottle experiment: a little milk at the bottom, air on top. Ron jumps with the bottle — “Rumble-rumble! Blub-blub!” The milk sloshes around with air bubbles, and the same thing happens in the tummy when it squeezes. "
                 "Topa was right: an empty tummy still squeezes and tidies up, gathering the last crumbs; there's little food and more air inside, so it rumbles louder. It's a signal: time to eat! Like an alarm clock for lunch. A full tummy rumbles too, but softly, while it works. Tummies rumble in people, dogs, and cats — it's normal and nothing to be embarrassed about. But if your tummy really hurts, tell Mom or Dad right away. "
                 "Healthy habits: before eating, always wash your paws with soap — germs are teeny-tiny, you can't see them, and they can make your tummy sick. Don't rush: whoever swallows fast swallows air too. Take small bites and chew well, slowly, like Filya with his carrot. Eat sitting down, calmly, and never on the run: you can choke — Ron falls with his apple! "
                 "Riddles about the tummy, and the game “Does it rumble or not?”: a hungry tummy, a tummy after lunch, a bottle of milk, a stone, a pillow, a kettle (we never reach for a hot kettle!), and Topa when he sees honey. "
                 "At night, Ron runs — and the moon runs after him! Maybe the moon is hungry too? "
                 "And why does the moon follow us?\n\n"
                 "A kind educational cartoon for kids about the tummy, why it rumbles, how food travels inside us, and healthy habits: washing hands, chewing well, and eating slowly.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #tummy #learningforkids")},
 'es': {'title': "🍞 ¿QUÉ RUGE EN MI PANCITA?! | Barsik el Gato | Dibujos animados para niños | Episodio 66",
        'desc': ("🍞 Ron toma un sándwich, corre hacia Barsik… ¡y se cae! ¡Pum! Y de pronto algo suena: «Grrr…». «¿Quién ruge así?». ¡Es la pancita de Ron! ¿Por qué ruge la pancita?\n\n"
                 "Tres ideas: en la pancita de Ron vive un gatito que ronronea (Ron), es el eco, como en un balde vacío (Filya), Ron solo tiene hambre y su pancita está vacía (Topa). "
                 "Barsik muestra cómo ronronean los gatitos: «Ronrón, ronrón…», pero Ron solo hace «grrr» y «glu». Además, un gatito no cabe en la pancita: los gatos ronronean con la garganta, y la pancita que ruge es otro sonido. "
                 "Filya llama al balde y el eco responde; llama a la pancita de Ron, y la pancita contesta: «¡Grrr!». Aunque Ron esté callado, su pancita ruge igual. El eco necesita un grito y paredes duras, pero la pancita es blandita y ruge sola. "
                 "Ron no desayunó: ¡estuvo corriendo en el patio desde temprano! "
                 "¿Qué hay dentro de la pancita? El estómago es como una bolsita blanda, y los intestinos, como un tubito largo. Están hechos de músculos que se aprietan y se sueltan todo el tiempo, solitos, y empujan la comida, el agüita y el aire. Al comer y tomar tragamos un poquito de aire, y más todavía si hablamos con la boca llena. "
                 "El experimento de la botella: abajo, un poquito de leche; arriba, aire. Ron salta con la botella: «¡Grrr-grrr! ¡Glu-glu!». La leche se mueve con burbujitas de aire, y en la pancita pasa lo mismo cuando se aprieta. "
                 "Topa acertó: la pancita vacía igual se aprieta y hace limpieza, junta las últimas migas; adentro hay poca comida y más aire, por eso ruge más fuerte. Es una señal: ¡hora de comer! Como un despertador. La pancita llena también ruge, pero bajito, mientras trabaja. A las personas, a los perros y a los gatos les ruge la pancita: es normal y no da vergüenza. Pero si la pancita duele mucho, hay que decirle enseguida a mamá o a papá. "
                 "Hábitos sanos: antes de comer, siempre nos lavamos las patitas con jabón; los microbios son chiquititos, no se ven y pueden enfermar la pancita. Sin prisa: el que traga rápido también traga aire. Mordemos pedacitos y masticamos bien, despacito, como Filya con su zanahoria. Comemos sentados y tranquilos, nunca corriendo, porque te puedes atragantar. ¡Ron se cae con su manzana! "
                 "Adivinanzas sobre la pancita y el juego «¿Ruge o no ruge?»: una pancita con hambre, una pancita después de comer, una botella con leche, una piedra, un cojín, la tetera (¡la tetera caliente no se toca!) y Topa cuando ve miel. "
                 "De noche, Ron corre… ¡y la luna corre detrás de él! ¿Será que la luna también tiene hambre? "
                 "¿Y por qué la luna nos sigue?\n\n"
                 "Dibujos animados educativos para niños sobre la pancita, por qué ruge, cómo viaja la comida y hábitos sanos: lavarse las manos, masticar bien y comer sin prisa.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #pancita #niños")},
 'pt': {'title': "🍞 A BARRIGA ESTÁ RONCANDO?! | Barsik o Gato | Desenho animado infantil | Episódio 66",
        'desc': ("🍞 O Ron pega um sanduíche, corre até o Barsik — e cai! Bum! E de repente alguma coisa faz: “Ronc, ronc…” “Quem está roncando?” É a barriga do Ron! Por que a barriga ronca?\n\n"
                 "Três palpites: tem um gatinho morando na barriga do Ron e ronronando (Ron), é eco, que nem no balde vazio (Filya), o Ron só está com fome e a barriga está vazia (Topa). "
                 "O Barsik mostra como os gatinhos ronronam: “Rom-rom-rom…” — mas o Ron só faz “ronc” e “glub”! E gatinho nem cabe na barriga: os gatos ronronam com a garganta, e a barriga roncando é outro som. "
                 "O Filya chama no balde, e o eco responde; chama a barriga do Ron — e a barriga responde: “Ronc!” Mesmo com o Ron quietinho, a barriga ronca. O eco precisa de um grito e de paredes duras, mas a barriga é macia e ronca sozinha. "
                 "O Ron não tomou café da manhã — correu no quintal desde cedo! "
                 "O que tem dentro da barriga? O estômago é como um saquinho macio, e o intestino, como um tubinho comprido. Eles são feitos de músculos que apertam e soltam o tempo todo, sozinhos, e empurram a comida, a aguinha e o ar. Quando a gente come e bebe, engole um pouquinho de ar — e mais ainda falando de boca cheia. "
                 "A experiência da garrafa: embaixo, um pouco de leite; em cima, ar. O Ron pula com a garrafa — “Ronc-ronc! Glub-glub!” O leite balança com bolhinhas de ar, e na barriga acontece a mesma coisa quando ela aperta. "
                 "O Topa acertou: a barriga vazia aperta mesmo assim e faz faxina, junta as últimas migalhas; dentro tem pouca comida e mais ar, por isso ela ronca mais alto. É um sinal: hora de comer! Que nem despertador do almoço. A barriga cheia também ronca, mas baixinho, enquanto trabalha. A barriga ronca nas pessoas, nos cachorros e nos gatos — é normal e não é vergonha. Mas se a barriga doer muito, tem que contar logo para a mamãe ou o papai. "
                 "Hábitos saudáveis: antes de comer, sempre lavamos as patinhas com sabonete — os micróbios são pequenininhos, ninguém vê, e podem deixar a barriga doente. Sem pressa: quem engole rápido engole ar também. A gente morde pedacinhos e mastiga bem, devagarinho, que nem o Filya com a cenoura. A gente come sentado, com calma, e nunca correndo: dá para engasgar — o Ron cai com a maçã! "
                 "Adivinhas sobre a barriga e a brincadeira “Ronca ou não ronca?”: a barriga com fome, a barriga depois do almoço, a garrafa de leite, a pedra, a almofada, a chaleira (na chaleira quente a gente não mexe!) e o Topa quando vê mel. "
                 "De noite, o Ron corre — e a lua corre atrás dele! Será que a lua também está com fome? "
                 "E por que a lua segue a gente?\n\n"
                 "Desenho educativo para crianças sobre a barriga, por que ela ronca, como a comida anda dentro da gente e hábitos saudáveis: lavar as mãos, mastigar bem e comer sem pressa.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #barriga")},
 'hi': {'title': "🍞 पेट गुड़गुड़ कर रहा है?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 66",
        'desc': ("🍞 रॉन सैंडविच उठाकर बार्सिक की ओर दौड़ता है — और गिर जाता है! धप! और तभी कुछ गुड़गुड़ाता है: “गुड़-गुड़…” “कौन गुड़गुड़ कर रहा है?” ये तो रॉन का पेट है! पेट गुड़गुड़ क्यों करता है?\n\n"
                 "तीन अंदाज़े: रॉन के पेट में बिल्ली का बच्चा रहता है और घुर-घुर करता है (रॉन), ये गूँज है, जैसे ख़ाली बाल्टी में (फ़िल्या), रॉन बस भूखा है और उसका पेट ख़ाली है (टोपा)। "
                 "बार्सिक दिखाता है कि बिल्ली के बच्चे कैसे घुर-घुर करते हैं: “घुर-घुर-घुर…” — पर रॉन से बस “गुड़-गुड़” और “बुड़-बुड़” निकलता है! और बिल्ली का बच्चा पेट में समाएगा भी नहीं: बिल्लियाँ गले से घुर-घुर करती हैं, और पेट की गुड़गुड़ बिल्कुल अलग आवाज़ है। "
                 "फ़िल्या बाल्टी में पुकारता है, और गूँज जवाब देती है; वो रॉन के पेट को पुकारता है — और पेट जवाब देता है: “गुड़-गुड़!” रॉन बिल्कुल चुप है, फिर भी पेट गुड़गुड़ करता है। गूँज को पुकार और सख़्त दीवारें चाहिए, पर पेट नरम है और ख़ुद गुड़गुड़ करता है। "
                 "रॉन ने नाश्ता नहीं किया — वो सुबह से आँगन में दौड़ रहा था! "
                 "पेट के अंदर क्या है? आमाशय नरम थैली जैसा है, और आँतें लंबी नरम नली जैसी। ये मांसपेशियों से बने हैं, जो हर समय ख़ुद-ब-ख़ुद सिकुड़ती और फैलती हैं और खाना, पानी और हवा आगे धकेलती हैं। खाते-पीते समय हम थोड़ी हवा निगल लेते हैं — और भरे मुँह से बातें करें, तो और भी ज़्यादा। "
                 "बोतल वाला प्रयोग: नीचे थोड़ा दूध, ऊपर हवा। रॉन बोतल लेकर कूदता है — “गुड़-गुड़! बुड़-बुड़!” दूध हवा के बुलबुलों के साथ हिलता-डुलता है, और पेट सिकुड़ता है, तो उसमें भी यही होता है। "
                 "टोपा सही था: ख़ाली पेट भी सिकुड़ता है और सफ़ाई करता है, आख़िरी टुकड़े इकट्ठा करता है; अंदर खाना कम और हवा ज़्यादा होती है, इसलिए वो ज़ोर से गुड़गुड़ करता है। ये संकेत है: खाने का समय! जैसे खाने की अलार्म घड़ी। भरा पेट भी गुड़गुड़ करता है, पर धीरे, जब वो काम करता है। इंसानों, कुत्तों और बिल्लियों — सबका पेट गुड़गुड़ करता है: ये आम बात है, शर्म की नहीं। पर अगर पेट में बहुत दर्द हो, तो फ़ौरन मम्मी या पापा को बताना। "
                 "अच्छी आदतें: खाने से पहले हमेशा साबुन से पंजे धोते हैं — कीटाणु बहुत छोटे होते हैं, दिखते नहीं, और पेट को बीमार कर सकते हैं। जल्दी मत करो: जो जल्दी निगलता है, वो हवा भी निगलता है। छोटे टुकड़े काटो और अच्छे से, धीरे-धीरे चबाओ, जैसे फ़िल्या गाजर चबाता है। बैठकर, आराम से खाओ, दौड़ते हुए कभी नहीं: खाना गले में अटक सकता है — रॉन सेब लेकर गिर जाता है! "
                 "पेट की पहेलियाँ और खेल “गुड़गुड़ होगी या नहीं?”: भूखा पेट, खाने के बाद पेट, दूध की बोतल, पत्थर, तकिया, केतली (गरम केतली को हाथ नहीं लगाते!) और शहद देखकर टोपा। "
                 "रात को रॉन दौड़ता है — और चाँद उसके पीछे-पीछे दौड़ता है! शायद चाँद भी भूखा है? "
                 "और चाँद हमारे पीछे-पीछे क्यों आता है?\n\n"
                 "पेट के बारे में, वो गुड़गुड़ क्यों करता है, खाना अंदर कैसे चलता है, और अच्छी आदतों के बारे में — हाथ धोना, अच्छे से चबाना, आराम से खाना — बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #पेट")},
 'de': {'title': "🍞 DER BAUCH KNURRT?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 66",
        'desc': ("🍞 Ron schnappt sich ein Butterbrot, rennt zu Barsik – und fällt hin! Plumps! Und plötzlich knurrt etwas: „Knurr …“ „Wer knurrt denn da?“ Das ist Rons Bauch! Warum knurrt der Bauch?\n\n"
                 "Drei Ideen: In Rons Bauch wohnt ein Kätzchen und schnurrt (Ron), es ist ein Echo, wie im leeren Eimer (Filya), Ron hat einfach Hunger, und sein Bauch ist leer (Topa). "
                 "Barsik zeigt, wie Kätzchen schnurren: „Schnurr, schnurr, schnurr …“ – aber bei Ron macht es nur „knurr“ und „blubb“! Und ein Kätzchen passt gar nicht in einen Bauch: Katzen schnurren mit dem Hals, und ein knurrender Bauch ist ein ganz anderes Geräusch. "
                 "Filya ruft in den Eimer, und das Echo antwortet; er ruft Rons Bauch – und der Bauch antwortet: „Knurr!“ Sogar wenn Ron ganz still ist, knurrt sein Bauch weiter. Ein Echo braucht einen Ruf und harte Wände, aber der Bauch ist weich und knurrt von selbst. "
                 "Ron hat nicht gefrühstückt – er ist seit dem Morgen im Hof gerannt! "
                 "Was ist im Bauch? Der Magen ist wie ein weiches Säckchen, und der Darm wie ein langes, weiches Röhrchen. Sie sind aus Muskeln, die sich die ganze Zeit von selbst anspannen und entspannen und Essen, Wasser und Luft weiterschieben. Beim Essen und Trinken schlucken wir ein bisschen Luft – und noch mehr, wenn wir mit vollem Mund quatschen. "
                 "Der Flaschen-Versuch: unten ein bisschen Milch, oben Luft. Ron hüpft mit der Flasche – „Knurr-knurr! Blubb-blubb!“ Die Milch schwappt mit Luftbläschen hin und her, und im Bauch passiert dasselbe, wenn er sich anspannt. "
                 "Topa hatte recht: Ein leerer Bauch spannt sich trotzdem an und räumt auf, er sammelt die letzten Krümel; drinnen ist wenig Essen und mehr Luft, darum knurrt er lauter. Das ist ein Zeichen: Zeit zum Essen! Wie ein Wecker fürs Mittagessen. Ein satter Bauch knurrt auch, aber leise, wenn er arbeitet. Der Bauch knurrt bei Menschen, Hunden und Katzen – das ist normal, dafür muss man sich nicht schämen. Aber wenn der Bauch sehr wehtut, sagt man es sofort Mama oder Papa. "
                 "Gesunde Gewohnheiten: Vor dem Essen waschen wir immer die Pfoten mit Seife – Keime sind winzig klein, man sieht sie nicht, und sie können den Bauch krank machen. Nicht hastig: Wer schnell schluckt, schluckt auch Luft. Kleine Bissen abbeißen und gut kauen, ganz langsam, wie Filya mit seiner Karotte. Im Sitzen essen, ruhig, und nie im Laufen: Man kann sich verschlucken – Ron fällt mit seinem Apfel hin! "
                 "Rätsel über den Bauch und das Spiel „Knurrt es oder nicht?“: ein hungriger Bauch, ein Bauch nach dem Mittagessen, eine Flasche Milch, ein Stein, ein Kissen, ein Wasserkessel (nach einem heißen Kessel greifen wir nicht!) und Topa, wenn er Honig sieht. "
                 "In der Nacht rennt Ron – und der Mond rennt mit! Hat der Mond vielleicht auch Hunger? "
                 "Und warum folgt uns der Mond?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Bauch, warum er knurrt, wie das Essen durch den Körper wandert, und über gesunde Gewohnheiten: Hände waschen, gut kauen, langsam essen.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #bauch")},
 'fr': {'title': "🍞 LE VENTRE GARGOUILLE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 66",
        'desc': ("🍞 Ron prend une tartine, court vers Barsik… et il tombe ! Boum ! Et soudain, quelque chose gargouille : « Grrr… » « Qui gargouille comme ça ? » C'est le ventre de Ron ! Pourquoi le ventre gargouille ?\n\n"
                 "Trois idées : un chaton habite dans le ventre de Ron et ronronne (Ron), c'est l'écho, comme dans un seau vide (Filya), Ron a juste faim, et son ventre est vide (Topa). "
                 "Barsik montre comment ronronnent les chatons : « Ron-ron-ron… », mais Ron, lui, fait seulement « grrr » et « glou » ! Et un chaton ne tiendrait pas dans un ventre : les chats ronronnent avec la gorge, et un ventre qui gargouille, c'est un tout autre bruit. "
                 "Filya appelle dans le seau, et l'écho répond ; il appelle le ventre de Ron… et le ventre répond : « Grrr ! » Même quand Ron se tait, son ventre gargouille quand même. L'écho a besoin d'un cri et de murs durs, mais le ventre est mou, et il gargouille tout seul. "
                 "Ron n'a pas pris de petit-déjeuner : il a couru dans la cour depuis ce matin ! "
                 "Qu'y a-t-il dans le ventre ? L'estomac, c'est comme un petit sac tout mou, et les intestins, comme un long tuyau tout mou. Ils sont faits de muscles qui se serrent et se desserrent tout le temps, tout seuls, pour faire avancer la nourriture, l'eau et l'air. Quand on mange et qu'on boit, on avale un peu d'air, et encore plus si on bavarde la bouche pleine. "
                 "L'expérience de la bouteille : en bas, un peu de lait ; en haut, de l'air. Ron saute avec la bouteille : « Grrr-grrr ! Glouglou ! » Le lait bouge avec des bulles d'air, et dans le ventre, c'est pareil quand il se serre. "
                 "Topa avait raison : un ventre vide se serre quand même et fait le ménage, il ramasse les dernières miettes ; dedans, il y a peu de nourriture et plus d'air, alors il gargouille plus fort. C'est un signal : c'est l'heure de manger ! Comme un réveil pour le déjeuner. Un ventre plein gargouille aussi, mais doucement, quand il travaille. Le ventre gargouille chez les gens, les chiens et les chats : c'est normal, ce n'est pas la honte. Mais si on a très mal au ventre, il faut tout de suite le dire à maman ou à papa. "
                 "De bonnes habitudes : avant de manger, on se lave toujours les pattes avec du savon ; les microbes sont tout petits, on ne les voit pas, et ils peuvent donner mal au ventre. On ne se presse pas : qui avale vite avale aussi de l'air. On croque de petits morceaux et on mâche bien, tout doucement, comme Filya avec sa carotte. On mange assis, calmement, et jamais en courant : on peut s'étouffer. Ron tombe avec sa pomme ! "
                 "Des devinettes sur le ventre, et le jeu « Ça gargouille, ou pas ? » : un ventre affamé, un ventre après le déjeuner, une bouteille de lait, un caillou, un coussin, une bouilloire (on ne touche pas une bouilloire chaude !) et Topa quand il voit du miel. "
                 "La nuit, Ron court… et la lune court avec lui ! Peut-être que la lune a faim, elle aussi ? "
                 "Et pourquoi la lune nous suit ?\n\n"
                 "Un dessin animé éducatif pour enfants sur le ventre, pourquoi il gargouille, comment la nourriture avance dans notre corps, et les bonnes habitudes : se laver les mains, bien mâcher, manger sans se presser.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #ventre")},
 'ar': {'title': "🍞 البطن يقرقر؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 66",
        'desc': ("🍞 رون يأخذ شطيرة ويركض إلى بارسيك… فيقع! بوم! وفجأة يقرقر شيء: قررر… من الذي يقرقر؟ إنه بطن رون! لماذا يقرقر البطن؟\n\n"
                 "ثلاث أفكار: في بطن رون قط صغير يخرخر (رون)، إنه الصدى مثل الدلو الفارغ (فيليا)، رون جائع فقط وبطنه فارغ (توبا). "
                 "بارسيك يرينا كيف تخرخر القطط الصغيرة: خر، خر، خر… لكن رون يقول فقط: قررر وبق! والقط الصغير لا يتسع له البطن: القطط تخرخر بالحلق، وقرقرة البطن صوت مختلف تماما. "
                 "فيليا ينادي في الدلو فيجيب الصدى، وينادي بطن رون فيجيب البطن: قررر! حتى حين يسكت رون يبقى بطنه يقرقر. الصدى يحتاج صراخا وجدرانا صلبة، أما البطن فطري ويقرقر وحده. "
                 "رون لم يفطر، فقد كان يركض في الفناء منذ الصباح! "
                 "ماذا يوجد داخل البطن؟ المعدة مثل كيس طري، والأمعاء مثل أنبوب طويل طري. إنها مصنوعة من عضلات تنقبض وتنبسط وحدها طوال الوقت، وتدفع الطعام والماء والهواء إلى الأمام. حين نأكل ونشرب نبلع قليلا من الهواء، وأكثر إن تكلمنا وفمنا ممتلئ. "
                 "تجربة الزجاجة: في الأسفل قليل من الحليب، وفي الأعلى هواء. رون يقفز بالزجاجة: قر قر! بق بق! الحليب يتحرك مع فقاعات الهواء، وهكذا يحدث في البطن حين ينقبض. "
                 "فكرة توبا صحيحة: البطن الفارغ ينقبض أيضا وينظف ويجمع آخر الفتات، وفيه طعام قليل وهواء كثير، فيقرقر أعلى. إنها إشارة: حان وقت الأكل! مثل منبه الغداء. والبطن الشبعان يقرقر أيضا، لكن بهدوء وهو يعمل. البطن يقرقر عند الناس والكلاب والقطط، وهذا طبيعي وليس عيبا. لكن إن آلمك بطنك كثيرا فأخبر أمك أو أباك فورا. "
                 "عادات صحية: نغسل أيدينا دائما بالصابون قبل الأكل، فالجراثيم صغيرة جدا لا نراها، وقد تمرض البطن. لا نستعجل: من يبلع بسرعة يبلع الهواء. نقضم قطعا صغيرة ونمضغ جيدا وببطء، مثل فيليا وجزرته. نأكل جالسين وبهدوء، ولا نأكل ونحن نركض أبدا، فقد نغص. رون يقع وفي يده التفاحة! "
                 "ألغاز عن البطن، ولعبة «يقرقر أم لا يقرقر؟»: بطن جائع، بطن بعد الغداء، زجاجة حليب، حجر، وسادة، غلاية (لا نلمس الغلاية الساخنة!)، وتوبا حين يرى العسل. "
                 "في الليل يركض رون… فيركض القمر خلفه! ربما القمر جائع أيضا؟ "
                 "ولماذا يتبعنا القمر؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن البطن ولماذا يقرقر، وكيف يسير الطعام في داخلنا، وعن العادات الصحية: غسل اليدين والمضغ الجيد والأكل بهدوء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #البطن")},
 'ja': {'title': "🍞 おなかが、グーって、なった？！ | ねこのバルシク | 子供向けアニメ | 第66話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🍞 ロンが、サンドイッチを、もって、バルシクの、ところへ、はしってきて、ドスン！すると、「グー…」と、音が！「だれ？グーって、いってるの？」ロンの、おなかでした！おなかは、どうして、グーって、なるのでしょう？ "
                 "考えは三つ：ロンの、おなかに、こねこが、すんでいて、ゴロゴロ、いってる（ロン）、からっぽの、バケツみたいな、こだま（フィーリャ）、ロンは、はらぺこで、おなかが、からっぽなだけ（トパ）。"
                 "バルシクが、こねこの、ゴロゴロを、やってみせても、ロンは、「グー」と、「ポコッ」だけ！それに、こねこは、おなかに、入りません。ねこは、のどで、ゴロゴロ、いうけど、おなかの、グーは、ぜんぜん、ちがう、音です。"
                 "フィーリャが、バケツに、よびかけると、こだまが、こたえます。ロンの、おなかに、よびかけると、おなかは、「グー！」。ロンが、だまっていても、おなかは、グーって、なります。こだまには、さけぶ、こえと、かたい、かべが、いるけど、おなかは、やわらかくて、じぶんで、なるのです。"
                 "ロンは、あさごはんを、たべていません。あさから、ずっと、にわで、はしっていたのです！"
                 "おなかの、中には、なにが、あるの？いぶくろは、やわらかい、ふくろみたい。ちょうは、ながくて、やわらかい、くだみたい。どちらも、きんにくで、できていて、いつも、じぶんで、ちぢんだり、ゆるんだり、して、たべものと、おみずと、くうきを、さきへ、おくります。たべたり、のんだり、すると、くうきも、すこし、のみこみます。口に、いれたまま、しゃべると、もっとです。"
                 "びんの、じっけん：下に、ミルクが、すこし、上に、くうき。ロンが、びんを、もって、ジャンプすると、「グーグー！ポコポコ！」ミルクが、くうきの、あわと、いっしょに、ゆれるのです。おなかも、ちぢむと、中で、おなじことが、おきます。"
                 "トパの、考えが、あたり。からっぽの、おなかも、ちぢんで、おそうじを、して、さいごの、くずを、あつめます。中は、たべものが、すくなくて、くうきが、おおいから、大きく、なるの。ごはんの、じかんの、あいずです！ごはんの、めざましみたいですね。いっぱいの、おなかも、はたらくとき、ちいさく、なります。ひとも、いぬも、ねこも、おなかは、なります。ふつうの、ことで、はずかしく、ありません。でも、おなかが、すごく、いたい、ときは、すぐに、ママか、パパに、いいましょう。"
                 "いい、しゅうかん：たべる、まえには、いつも、せっけんで、てを、あらいます。ばいきんは、とっても、ちいさくて、見えないけど、おなかが、いたく、なることも。あわてないで。はやく、のみこむと、くうきも、のみこみます。ちいさく、かじって、フィーリャの、にんじんみたいに、ゆっくり、よく、かみます。すわって、おちついて、たべましょう。はしりながら、たべると、むせちゃう。ロンは、りんごを、もったまま、ドスン！"
                 "おなかの、なぞなぞと、「グーって、なる？ならない？」ゲーム。はらぺこの、おなか、ごはんの、あとの、おなか、ミルクの、びん、いし、クッション、やかん（あつい、やかんには、さわらない！）、はちみつを、見た、トパ。"
                 "よる、ロンが、はしると、おつきさまも、ついてきます！おつきさまも、はらぺこかな？"
                 "では、おつきさまは、どうして、ついてくるのでしょう？\n\n"
                 "おなかが、グーって、なる、わけ、たべものの、たび、そして、てを、あらう、よく、かむ、ゆっくり、たべる、いい、しゅうかんを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #おなか")},
 'tr': {'title': "🍞 KARNIM GURULDIYOR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 66",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🍞 Ron bir sandviç alıp Barsik'e koşuyor ve düşüyor! Güm! Sonra bir şey guruldıyor: “Gurrr…” “Kim guruldıyor?” Bu, Ron'un karnı! Karın neden guruldar?\n\n"
                 "Üç tahmin: Ron'un karnında bir yavru kedi yaşıyor ve mırlıyor (Ron), bu bir yankı, boş kovadaki gibi (Filya), Ron sadece aç ve karnı boş (Topa). "
                 "Barsik yavru kedilerin nasıl mırladığını gösteriyor: “Mır mır mır…” Ama Ron'dan sadece “gurrr” ve “fokur” çıkıyor! Hem yavru kedi karna sığmaz: kediler boğazlarıyla mırlar, karnın guruldaması ise bambaşka bir ses. "
                 "Filya kovaya sesleniyor, yankı cevap veriyor; Ron'un karnına sesleniyor, karın “Gurrr!” diye cevap veriyor. Ron hiç ses çıkarmasa da karnı guruldamaya devam ediyor. Yankı için bağırmak ve sert duvarlar gerekir, karın ise yumuşak ve kendi kendine guruldar. "
                 "Ron kahvaltı etmemiş, sabahtan beri bahçede koşmuş! "
                 "Karnın içinde ne var? Mide yumuşak bir kese gibi, bağırsaklar da uzun, yumuşak bir boru gibi. Kaslardan yapılmışlar; bu kaslar her zaman kendi kendine sıkışıp gevşer, yemeği, suyu ve havayı ileri iter. Yiyip içerken biraz hava yutarız, ağzımız doluyken konuşursak daha da çok. "
                 "Şişe deneyi: altta biraz süt, üstte hava. Ron şişeyle zıplıyor: “Gurul gurul! Fokur fokur!” Süt hava kabarcıklarıyla çalkalanıyor; karın sıkışınca içinde de aynısı olur. "
                 "Topa haklıymış: boş karın da sıkışır ve temizlik yapar, son kırıntıları toplar; içinde yemek az, hava çok olduğu için daha yüksek guruldar. Bu bir işaret: yemek zamanı! Öğle yemeği için çalar saat gibi. Tok karın da guruldar, ama çalışırken yavaşça. İnsanların, köpeklerin ve kedilerin karnı guruldar; bu normal, ayıp değil. Ama karnın çok ağrırsa hemen annene ya da babana söyle. "
                 "Sağlıklı alışkanlıklar: yemekten önce patilerimizi hep sabunla yıkarız; mikroplar minicik, görünmezler ve karnı hasta edebilirler. Acele etmeyiz: hızlı yutan hava da yutar. Küçük lokmalar ısırır, Filya'nın havucu gibi yavaş yavaş, iyice çiğneriz. Oturarak, sakin sakin yeriz, koşarken asla: lokma boğazda kalabilir. Ron elmasıyla düşüyor! "
                 "Karın hakkında bilmeceler ve “Guruldar mı, guruldamaz mı?” oyunu: aç karın, öğle yemeğinden sonra karın, süt şişesi, taş, yastık, çaydanlık (sıcak çaydanlığa uzanmayız!) ve bal gören Topa. "
                 "Gece Ron koşuyor ve ay da peşinden koşuyor! Belki ay da açtır? "
                 "Peki ay neden peşimizden gelir?\n\n"
                 "Karın, neden guruldadığı, yemeğin içimizde nasıl ilerlediği ve sağlıklı alışkanlıklar (el yıkamak, iyi çiğnemek, yavaş yemek) hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #karın")},
 'id': {'title': "🍞 PERUT BERBUNYI?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 66",
        'desc': ("🍞 Ron mengambil roti isi, berlari ke Barsik — lalu jatuh! Buk! Tiba-tiba ada bunyi: “Kruuuk…” “Siapa itu yang berbunyi?” Ternyata perut Ron! Kenapa perut berbunyi?\n\n"
                 "Tiga tebakan: di perut Ron ada anak kucing yang mendengkur (Ron), itu gema, seperti di ember kosong (Filya), Ron cuma lapar dan perutnya kosong (Topa). "
                 "Barsik menunjukkan cara anak kucing mendengkur: “Rrr, rrr, rrr…” — tapi Ron cuma bisa “kruuuk” dan “blup”! Lagi pula anak kucing tidak muat di perut: kucing mendengkur pakai tenggorokan, sedangkan bunyi perut itu suara yang lain sekali. "
                 "Filya memanggil ke dalam ember, dan gema menjawab; Filya memanggil perut Ron — perutnya menjawab: “Kruuuk!” Waktu Ron diam pun, perutnya tetap berbunyi. Gema butuh teriakan dan dinding yang keras, tapi perut itu empuk dan berbunyi sendiri. "
                 "Ron belum sarapan — dari pagi dia lari-lari di halaman! "
                 "Apa yang ada di dalam perut? Lambung seperti kantong kecil yang empuk, dan usus seperti selang panjang yang empuk. Semuanya terbuat dari otot yang terus mengencang dan mengendur sendiri, mendorong makanan, air, dan udara. Saat makan dan minum, kita ikut menelan sedikit udara — apalagi kalau mengobrol sambil mulut penuh. "
                 "Percobaan botol: di bawah ada sedikit susu, di atasnya udara. Ron lompat-lompat membawa botol — “Kruk-kruk! Blup-blup!” Susu bergoyang bersama gelembung udara, dan di perut juga begitu saat perut mengencang. "
                 "Tebakan Topa betul: perut kosong tetap mengencang dan bersih-bersih, mengumpulkan remah terakhir; makanan di dalam sedikit dan udaranya lebih banyak, jadi bunyinya lebih keras. Itu tanda: waktunya makan! Seperti jam weker makan siang. Perut lapar yang berbunyi juga disebut perut keroncongan. Perut kenyang juga berbunyi, tapi pelan, saat bekerja. Perut manusia, anjing, dan kucing juga berbunyi — itu biasa, tidak memalukan. Tapi kalau perut sakit sekali, langsung bilang ke ibu atau ayah. "
                 "Kebiasaan sehat: sebelum makan, kita selalu cuci tangan pakai sabun — kuman itu kecil sekali, tidak kelihatan, dan bisa membuat perut sakit. Jangan buru-buru: yang menelan cepat ikut menelan udara. Gigit sepotong kecil dan kunyah baik-baik, pelan-pelan, seperti Filya dengan wortelnya. Makan sambil duduk, dengan tenang, jangan sambil lari: bisa tersedak. Ron jatuh sambil membawa apel! "
                 "Teka-teki tentang perut, dan permainan “Berbunyi atau tidak?”: perut lapar, perut sesudah makan siang, botol susu, batu, bantal, teko (teko panas jangan disentuh!), dan Topa yang melihat madu. "
                 "Malam hari Ron berlari — dan bulan ikut berlari di belakangnya! Mungkin bulan juga lapar? "
                 "Lalu kenapa bulan mengikuti kita?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang perut, kenapa perut berbunyi, bagaimana makanan berjalan di dalam tubuh, dan kebiasaan sehat: cuci tangan, kunyah baik-baik, makan pelan-pelan.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
