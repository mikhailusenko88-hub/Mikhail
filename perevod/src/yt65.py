# Названия и описания серии 65 «Почему кошки мурлычут?!» на 10 языках для YouTube (14.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское (схема из заметки 12.12 «названия и запас»): «🐱 БАРСИК ЗАВОДНОЙ?! Почему кошки мурлычут | Кот Барсик | Новая серия 65».
#   В названиях на языках — картинка-удивление «БАРСИК ЗАВОДНОЙ?!» на языке, дальше как в yt63.py (бренд | главный запрос | «серия» N), как делает trTitle (lang_lib.js):
#   пояснение «Почему кошки мурлычут» в названия других языков не входит. ja — «？！», ar — «؟!», fr — пробел перед «?!», es — «¿…?!».
#   Картинка — те же слова, что «заводной» в tr65.py (и «Барсик, ты заводной?» в конце 63): IS BARSIK A WIND-UP TOY?! / ¿BARSIK ES DE CUERDA?! / O BARSIK É DE CORDA?! /
#   बार्सिक चाबी वाला है?! / IST BARSIK ZUM AUFZIEHEN?! / BARSIK, UN JOUET À REMONTER ?! / بارسيك لعبة بمفتاح؟! / バルシクは、ねじまき？！ / BARSİK KURMALI OYUNCAK MI?! /
#   BARSIK PAKAI KUNCI PUTAR?!  (tr — заглавная «İ» по-турецки; бренд «Kedi Barsik» как в lang_lib.js.)
# Вид — как yt63.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос серии — как «Новый вопрос (конец серии)» в tr63.py и в tr65.py, в первом абзаце описания:
#   Why do cats purr? / ¿Por qué ronronean los gatos? / Por que os gatos ronronam? / बिल्लियाँ घुर-घुर क्यों करती हैं? / Warum schnurren Katzen? / Pourquoi les chats ronronnent ? /
#   لماذا تخرخر القطط؟ / ねこは、どうして、ゴロゴロ、いうの？ (в описании — …いうのでしょう？, как в yt63) / Kediler neden mırlar? / Kenapa kucing mendengkur?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; завязка с вопросом — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, завязка, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr65.py: мурлыкать = purr / ronronear / ronronar / घुर-घुर करना / schnurren / ronronner / تخرخر / ゴロゴロ いう / mırlamak / mendengkur; храпеть = snore / roncar / roncar /
#   खर्राटे लेना / schnarchen / ronfler / يشخر / いびき / horlamak / ngorok; заводной = wind-up / de cuerda / de corda / चाबी वाला / zum Aufziehen / à remonter / بمفتاح / ねじまき / kurmalı /
#   pakai kunci putar; горлышко = throat / garganta / garganta / गला / Hals / gorge / الحلق / のど / boğaz / tenggorokan; дверца = little door / puertita / portinha / छोटा-सा दरवाज़ा /
#   Türchen / petite porte / باب صغير / ドア / küçük kapı / pintu kecil; игра «Мурлычет или не мурлычет?» — как в tr65.py.
#   Пятый хэштег в 60–63 — тема серии (зима, эхо), здесь — кошки (#cats, #gatos, #gatos, #बिल्ली, #katzen, #chat, #القطط, #ゴロゴロ, #kedi).
# Безопасность — как в репликах: крепко-крепко котят не обнимают, не тискаем (неприятно и даже больно); гладим нежно, ладошкой по спинке, от головы к хвостику; за хвост не тянем
#   (больно); бьёт хвостом или прижала ушки — сердится, оставляем в покое, не трогаем и не гладим.
# Последний вопрос — название 66-й: Why does your tummy rumble? / ¿Por qué ruge la pancita? / Por que a barriga ronca? / पेट गुड़गुड़ क्यों करता है? / Warum knurrt der Bauch? /
#   Pourquoi le ventre gargouille ? / لماذا يقرقر البطن؟ / おなかは、どうして、グーって、なるの？ (в описании — …なるのでしょう？) / Karın neden guruldar? / Kenapa perut berbunyi?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt65.py печатает обе длины; 🐱 — 1 знак по len() и 2 в UTF-16). Номер серии влез во всех 10 языках.
YT = {
 'en': {'title': "🐱 IS BARSIK A WIND-UP TOY?! | Barsik the Cat | Cartoon for Kids | Episode 65",
        'desc': ("🐱 Filya takes a pillow, runs to Barsik — and falls! Boom! Then Filya hugs Barsik, and something rumbles softly right in his paws: “Purr, purr, purr…” Why do cats purr?\n\n"
                 "Three guesses: there's a little motor inside, and Barsik is a wind-up toy (Ron), Barsik is snoring, like Topa at night (Topa), something is trembling in his throat (Filya). "
                 "Ron's wind-up car buzzes when you wind it with a little key, but there's no key on Barsik's back, on his tail or even behind his ear: nobody wound Barsik up, he purrs all by himself. "
                 "Topa shows how he snores — and whistles like a kettle! But snoring is loud and has breaks, while Barsik purrs very softly with no breaks, and he isn't asleep: his eyes are open, and his ears are listening. "
                 "Filya hugs Barsik gently — it's trembling right in his neck, and Barsik's mouth is closed! Filya was right: purring happens in the throat. There's a little door for air in the throat; tiny muscles close and open it many times in one second, faster than Ron and Topa can clap, and the air trembles: purr! Cats purr when breathing in and breathing out, so the purr never stops; we talk and growl only when we breathe out. Put your hand on your throat and say “Aaah” — it trembles: everyone has this little door, that's how a voice is made, but only cats really purr. "
                 "Why do cats purr? When they feel good and calm: warm, full, with friends nearby — purring is like a smile you can hear. A mommy cat purrs to her tiny kittens, whose eyes are still closed: they feel the purring and know Mommy is close, and the kittens purr back: “Mommy, I'm here! I feel good!” Barsik's mommy purred to him too, like a lullaby. And sometimes a cat purrs to calm itself down, for example at the doctor's — just like Topa sings a little song when there's thunder. "
                 "Being gentle with cats: Ron wanted to hug Barsik really tight — and hugged a snowdrift! We don't squeeze kittens: it feels bad and even hurts. Pet a cat gently, with your hand along its back, from the head to the tail; never pull its tail — it hurts. If a cat swishes its tail or its ears are flat, it's angry: leave it alone, don't touch it or pet it. Ron hugs Barsik gently and pets his back — and Barsik purrs! "
                 "Riddles about the cat and the purr, and the game “Will it purr or not?”. "
                 "In the evening, Ron's tummy rumbles too: “Rumble-rumble!” But Ron isn't a kitty, he's a puppy! "
                 "And why does your tummy rumble?\n\n"
                 "A kind educational cartoon for kids about cats, purring, the throat and the voice, and how to be gentle with cats.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #cats #learningforkids")},
 'es': {'title': "🐱 ¿BARSIK ES DE CUERDA?! | Barsik el Gato | Dibujos animados para niños | Episodio 65",
        'desc': ("🐱 Filya toma una almohada, corre hacia Barsik… ¡y se cae! ¡Pum! Luego Filya abraza a Barsik, y algo suena bajito en sus patitas: «Ronrón, ronrón…». ¿Por qué ronronean los gatos?\n\n"
                 "Tres ideas: adentro hay un motorcito y Barsik es de cuerda (Ron), Barsik ronca, como Topa de noche (Topa), algo vibra en su garganta (Filya). "
                 "El carrito de Ron zumba cuando le dan cuerda con una llavecita, pero Barsik no tiene llave en la espalda, ni en la colita, ni detrás de la oreja: nadie le dio cuerda, ronronea solito. "
                 "Topa muestra cómo ronca… ¡y silba como una tetera! Pero el ronquido es fuerte y tiene pausas, y Barsik ronronea bajito y sin pausa, y no está dormido: tiene los ojitos abiertos y las orejitas atentas. "
                 "Filya abraza a Barsik suavecito: ¡vibra en el cuellito, y Barsik tiene la boca cerrada! Filya acertó: el ronroneo sale de la garganta. En la garganta hay una puertita para el aire; unos musculitos la cierran y la abren muchas veces en un segundito, más rápido que los aplausos de Ron y Topa, y el aire vibra: ¡ronrón! Los gatos ronronean al tomar aire y al soltarlo, por eso el ronrón no se acaba; nosotros hablamos y gruñimos solo al soltar el aire. Pon la mano en tu garganta y di «Aaa»: vibra. Todos tenemos esa puertita, así sale la voz, pero de verdad solo ronronean los gatos. "
                 "¿Por qué ronronean los gatos? Cuando están bien y tranquilos: calientitos, llenitos, con amigos cerca; el ronroneo es como una sonrisa que se oye. La mamá gata les ronronea a sus gatitos, que nacen con los ojitos cerrados: sienten el ronroneo y saben que mamá está cerca, y los gatitos le responden: «¡Mamá, aquí estoy! ¡Estoy bien!». La mamá de Barsik también le ronroneaba, como un arrullo. Y a veces la gata ronronea para calmarse, por ejemplo, con el doctor, igual que Topa canta una cancioncita cuando truena. "
                 "Para cuidar a los gatos: Ron quería abrazar a Barsik muy fuerte… ¡y abrazó la nieve! A los gatitos no se les aprieta: no les gusta y hasta les duele. A la gata se le acaricia suave, con la mano, por la espalda, de la cabeza a la cola; la cola no se jala, duele. Si la gata sacude la cola o pega las orejitas, está enojada: la dejamos tranquila, sin tocarla ni acariciarla. Ron abraza a Barsik suavecito y le acaricia la espalda… ¡y Barsik ronronea! "
                 "Adivinanzas sobre el gato y el ronroneo, y el juego «¿Ronronea o no ronronea?». "
                 "Por la noche, a Ron también le ruge la pancita: «¡Grrrr!». ¡Pero Ron no es un gatito, es un perrito! "
                 "¿Y por qué ruge la pancita?\n\n"
                 "Dibujos animados educativos para niños sobre los gatos, el ronroneo, la garganta y la voz, y cómo tratar a los gatos con cariño.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #gatos #niños")},
 'pt': {'title': "🐱 O BARSIK É DE CORDA?! | Barsik o Gato | Desenho animado infantil | Episódio 65",
        'desc': ("🐱 O Filya pega um travesseiro, corre até o Barsik — e cai! Bum! Depois o Filya abraça o Barsik, e alguma coisa faz baixinho bem nas patinhas dele: “Rom-rom, rom-rom…” Por que os gatos ronronam?\n\n"
                 "Três palpites: tem um motorzinho dentro e o Barsik é de corda (Ron), o Barsik está roncando, que nem o Topa de noite (Topa), alguma coisa treme na garganta dele (Filya). "
                 "O carrinho do Ron zumbe quando a gente dá corda com uma chavinha, mas o Barsik não tem chave nas costas, no rabinho nem atrás da orelha: ninguém deu corda nele, ele ronrona sozinho. "
                 "O Topa mostra como ronca — e apita que nem chaleira! Mas o ronco é alto e tem pausas, e o Barsik ronrona baixinho, sem parar, e não está dormindo: os olhinhos estão abertos e as orelhinhas escutam. "
                 "O Filya abraça o Barsik de leve — treme bem no pescocinho, e a boca do Barsik está fechada! O Filya acertou: o ronronar vem da garganta. Na garganta tem uma portinha para o ar; musculozinhos fecham e abrem a portinha muitas vezes num segundinho, mais rápido que as palmas do Ron e do Topa, e o ar treme: rom-rom! Os gatos ronronam puxando o ar e soltando, por isso o rom-rom não acaba; a gente fala e rosna só soltando o ar. Ponha a mão na garganta e diga “Aaa” — treme: todo mundo tem essa portinha, assim sai a voz, mas de verdade só os gatos ronronam. "
                 "Por que os gatos ronronam? Quando estão bem e tranquilos: quentinhos, de barriga cheia, com os amigos perto — o ronronar é que nem um sorriso que dá para ouvir. A mamãe gata ronrona para os filhotes, que nascem de olhinhos fechados: eles sentem o ronronar e sabem que a mamãe está perto, e os gatinhos respondem: “Mamãe, estou aqui! Estou bem!” A mamãe do Barsik também ronronava para ele, que nem uma canção de ninar. E às vezes a gata ronrona para se acalmar, por exemplo, no médico — que nem o Topa, que canta uma musiquinha quando troveja. "
                 "Para cuidar dos gatos: o Ron queria abraçar o Barsik bem apertado — e abraçou a neve! Gatinho não se aperta: ele não gosta e até dói. Na gata a gente faz carinho de leve, com a mão, nas costas, da cabeça até o rabinho; rabo não se puxa, dói. Se a gata bate o rabo ou abaixa as orelhas, está brava: a gente deixa ela em paz, sem mexer e sem fazer carinho. O Ron abraça o Barsik de leve, faz carinho nas costas — e o Barsik ronrona! "
                 "Adivinhas sobre o gato e o ronronar, e a brincadeira “Ronrona ou não ronrona?”. "
                 "De noitinha, a barriga do Ron também ronca: “Rrrrr!” Mas o Ron não é gatinho, é cachorrinho! "
                 "E por que a barriga ronca?\n\n"
                 "Desenho educativo para crianças sobre os gatos, o ronronar, a garganta e a voz, e como tratar os gatos com carinho.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #gatos")},
 'hi': {'title': "🐱 बार्सिक चाबी वाला है?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 65",
        'desc': ("🐱 फ़िल्या तकिया उठाकर बार्सिक की ओर दौड़ता है — और गिर जाता है! धप! फिर फ़िल्या बार्सिक को गले लगाता है, और उसके पंजों में कुछ धीरे से घुरघुराता है: “घुर-घुर…” बिल्लियाँ घुर-घुर क्यों करती हैं?\n\n"
                 "तीन अंदाज़े: अंदर छोटी मोटर है और बार्सिक चाबी वाला है (रॉन), बार्सिक खर्राटे ले रहा है, जैसे टोपा रात को (टोपा), उसके गले में कुछ काँप रहा है (फ़िल्या)। "
                 "रॉन की चाबी वाली गाड़ी चाबी भरने पर ज़ूँ-ज़ूँ करती है, पर बार्सिक की पीठ पर, पूँछ पर और कान के पीछे भी कोई चाबी नहीं: किसी ने चाबी नहीं भरी, बार्सिक ख़ुद घुर-घुर करता है। "
                 "टोपा दिखाता है कि वो खर्राटे कैसे लेता है — और केतली की तरह सीटी बजाता है! पर खर्राटे ज़ोरदार होते हैं और उनमें रुकावटें होती हैं, जबकि बार्सिक बहुत धीरे, बिना रुके घुर-घुर करता है, और वो सो भी नहीं रहा: आँखें खुली हैं, कान सुन रहे हैं। "
                 "फ़िल्या बार्सिक को प्यार से गले लगाता है — गर्दन में ही कुछ काँपता है, और बार्सिक का मुँह बंद है! फ़िल्या सही था: घुर-घुर गले में बनती है। गले में हवा के लिए छोटा-सा दरवाज़ा है; छोटी मांसपेशियाँ उसे एक सेकंड में बहुत बार बंद करती और खोलती हैं, रॉन और टोपा की ताली से भी तेज़, और हवा काँपती है: घुर-घुर! बिल्लियाँ साँस लेते और छोड़ते, दोनों समय घुर-घुर करती हैं, इसलिए ये रुकती नहीं; हम सिर्फ़ साँस छोड़ते हुए बोलते और गुर्राते हैं। गले पर हथेली रखो और बोलो “आ-आ-आ” — काँपता है: ये दरवाज़ा सबके पास है, ऐसे आवाज़ बनती है, पर सच में घुर-घुर तो बिल्लियाँ ही करती हैं। "
                 "बिल्लियाँ घुर-घुर क्यों करती हैं? जब वो ख़ुश और शांत हों: गरमी हो, पेट भरा हो, दोस्त पास हों — घुर-घुर ऐसी मुस्कान है, जो सुनाई देती है। माँ बिल्ली अपने नन्हे बच्चों के लिए घुर-घुर करती है, जिनकी आँखें अभी बंद हैं: वो घुर-घुर महसूस करते हैं और जानते हैं कि माँ पास है, और बच्चे भी जवाब देते हैं: “माँ, मैं यहाँ हूँ! मैं ख़ुश हूँ!” बार्सिक की माँ भी उसके लिए लोरी की तरह घुर-घुर करती थी। और कभी-कभी बिल्ली शांत होने के लिए घुर-घुर करती है, जैसे डॉक्टर के पास — वैसे ही, जैसे टोपा बादल गरजने पर गाना गाता है। "
                 "बिल्लियों से प्यार से पेश आना: रॉन बार्सिक को कसकर गले लगाना चाहता था — और बर्फ़ को गले लगा बैठा! बिल्ली के बच्चों को दबोचते नहीं: उन्हें बुरा लगता है, दर्द भी होता है। बिल्ली को प्यार से, हथेली से, पीठ पर, सिर से पूँछ की ओर सहलाते हैं; पूँछ नहीं खींचते — दर्द होता है। अगर बिल्ली पूँछ पटके या कान दबा ले, तो वो ग़ुस्सा है: उसे अकेला छोड़ देते हैं, न छूते हैं, न सहलाते हैं। रॉन बार्सिक को प्यार से गले लगाता है, पीठ सहलाता है — और बार्सिक घुर-घुर करता है! "
                 "बिल्ली और घुर-घुर की पहेलियाँ और खेल “घुर-घुर होगी या नहीं?”। "
                 "शाम को रॉन के पेट में भी गुड़गुड़ होती है! पर रॉन बिल्ली नहीं, पिल्ला है! "
                 "और पेट गुड़गुड़ क्यों करता है?\n\n"
                 "बिल्लियों, घुर-घुर, गले और आवाज़ के बारे में, और बिल्लियों से प्यार से पेश आने के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #बिल्ली")},
 'de': {'title': "🐱 IST BARSIK ZUM AUFZIEHEN?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 65",
        'desc': ("🐱 Filya nimmt ein Kissen, rennt zu Barsik – und fällt hin! Plumps! Dann umarmt Filya Barsik, und direkt in seinen Pfoten brummt es leise: „Schnurr, schnurr …“ Warum schnurren Katzen?\n\n"
                 "Drei Ideen: Da drin ist ein Motor, und Barsik ist zum Aufziehen (Ron), Barsik schnarcht, so wie Topa nachts (Topa), in seinem Hals zittert etwas (Filya). "
                 "Rons Aufziehauto summt, wenn man es mit einem Schlüsselchen aufzieht, aber Barsik hat keinen Schlüssel – nicht auf dem Rücken, nicht am Schwanz, nicht mal hinterm Ohr: Niemand hat Barsik aufgezogen, er schnurrt ganz von allein. "
                 "Topa zeigt, wie er schnarcht – und pfeift wie ein Teekessel! Aber Schnarchen ist laut und hat Pausen, Barsik schnurrt ganz leise und ohne Pause, und er schläft nicht: Die Augen sind offen, die Ohren hören zu. "
                 "Filya umarmt Barsik ganz sanft – es zittert direkt im Hals, und Barsiks Mund ist zu! Filya hatte recht: Das Schnurren entsteht im Hals. Im Hals gibt es ein kleines Türchen für die Luft; winzige Muskeln machen es in einer Sekunde ganz oft zu und auf, schneller, als Ron und Topa klatschen können, und die Luft zittert: schnurr! Katzen schnurren beim Einatmen und beim Ausatmen, darum hört das Schnurren nicht auf; wir sprechen und knurren nur beim Ausatmen. Leg die Hand an den Hals und sag „Aaaa“ – es zittert: Dieses Türchen hat jeder, so entsteht die Stimme, aber richtig schnurren nur Katzen. "
                 "Warum schnurren Katzen? Wenn es ihnen gut geht und sie ruhig sind: warm, satt, Freunde in der Nähe – Schnurren ist wie ein Lächeln, das man hören kann. Die Katzenmama schnurrt für ihre winzigen Kätzchen, die noch die Augen zu haben: Sie spüren das Schnurren und wissen, Mama ist da, und die Kätzchen schnurren zurück: „Mama, ich bin da! Mir geht's gut!“ Auch Barsiks Mama hat für ihn geschnurrt, wie ein Schlaflied. Und manchmal schnurrt eine Katze, um sich zu beruhigen, zum Beispiel beim Tierarzt – so wie Topa ein Liedchen singt, wenn es donnert. "
                 "Lieb zu Katzen sein: Ron wollte Barsik ganz fest drücken – und hat den Schneehaufen umarmt! Kätzchen quetscht man nicht: Das ist unangenehm und tut sogar weh. Eine Katze streichelt man sanft, mit der Hand über den Rücken, vom Kopf zum Schwanz; am Schwanz ziehen wir nicht – das tut weh. Wenn eine Katze mit dem Schwanz schlägt oder die Ohren anlegt, ist sie böse: Dann lassen wir sie in Ruhe, nicht anfassen und nicht streicheln. Ron umarmt Barsik sanft und streichelt seinen Rücken – und Barsik schnurrt! "
                 "Rätsel über die Katze und das Schnurren und das Spiel „Schnurrt es oder nicht?“. "
                 "Am Abend knurrt auch Rons Bauch: „Grrrr!“ Aber Ron ist kein Kätzchen, er ist ein Welpe! "
                 "Und warum knurrt der Bauch?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Katzen, das Schnurren, den Hals und die Stimme und darüber, wie man sanft mit Katzen umgeht.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #katzen")},
 'fr': {'title': "🐱 BARSIK, UN JOUET À REMONTER ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 65",
        'desc': ("🐱 Filya prend un oreiller, court vers Barsik… et il tombe ! Boum ! Puis Filya fait un câlin à Barsik, et quelque chose ronronne tout doucement dans ses pattes : « Ron-ron… » Pourquoi les chats ronronnent ?\n\n"
                 "Trois idées : il y a un petit moteur dedans, et Barsik est un jouet à remonter (Ron), Barsik ronfle, comme Topa la nuit (Topa), quelque chose vibre dans sa gorge (Filya). "
                 "La petite voiture de Ron fait bzzz quand on la remonte avec une petite clé, mais Barsik n'a pas de clé : ni sur le dos, ni sur la queue, ni même derrière l'oreille ; personne n'a remonté Barsik, il ronronne tout seul. "
                 "Topa montre comment il ronfle… et il siffle comme une bouilloire ! Mais le ronflement est fort et il a des pauses, alors que Barsik ronronne tout doucement, sans pause, et il ne dort pas : ses yeux sont ouverts, ses oreilles écoutent. "
                 "Filya fait un câlin tout doux à Barsik : ça vibre dans son cou, et Barsik a la bouche fermée ! Filya avait raison : le ronronnement se fait dans la gorge. Dans la gorge, il y a une petite porte pour l'air ; de tout petits muscles la ferment et l'ouvrent plein de fois en une seconde, plus vite que Ron et Topa ne tapent des mains, et l'air vibre : ron-ron ! Les chats ronronnent en inspirant et en expirant, c'est pour ça que le ron-ron ne s'arrête pas ; nous, on parle et on grogne seulement en expirant. Mets la main sur ta gorge et dis « Aaaa » : ça vibre ! Tout le monde a cette petite porte, c'est comme ça qu'on a une voix, mais pour de vrai, seuls les chats ronronnent. "
                 "Pourquoi les chats ronronnent ? Quand ils sont bien et calmes : au chaud, le ventre plein, avec des amis tout près ; le ronron, c'est comme un sourire qu'on entend. La maman chat ronronne pour ses tout petits chatons, qui ont encore les yeux fermés : ils sentent le ronron et savent que maman est là, et les chatons répondent : « Maman, je suis là ! Je suis bien ! » La maman de Barsik ronronnait pour lui aussi, comme une berceuse. Et parfois, un chat ronronne pour se calmer, par exemple chez le docteur, comme Topa qui chante une chanson quand il y a de l'orage. "
                 "Être doux avec les chats : Ron voulait serrer Barsik très fort… et il a fait un câlin à la neige ! On ne serre pas les chatons trop fort : ils n'aiment pas ça, et ça leur fait même mal. On caresse un chat tout doucement, avec la main, sur le dos, de la tête jusqu'à la queue ; on ne tire pas la queue, ça fait mal. Si un chat fouette avec sa queue ou couche ses oreilles, il est en colère : on le laisse tranquille, on ne le touche pas, on ne le caresse pas. Ron fait un câlin tout doux à Barsik et caresse son dos… et Barsik ronronne ! "
                 "Des devinettes sur le chat et le ronron, et le jeu « Ça ronronne, ou pas ? ». "
                 "Le soir, le ventre de Ron gargouille aussi : « Grrrr ! » Mais Ron n'est pas un chat, c'est un chiot ! "
                 "Et pourquoi le ventre gargouille ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les chats, le ronronnement, la gorge et la voix, et comment être doux avec les chats.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #chat")},
 'ar': {'title': "🐱 بارسيك لعبة بمفتاح؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 65",
        'desc': ("🐱 فيليا يأخذ وسادة ويركض إلى بارسيك… فيقع! بوم! ثم يعانق فيليا بارسيك، فيهدر شيء بهدوء بين يديه: خر، خر… لماذا تخرخر القطط؟\n\n"
                 "ثلاث أفكار: في داخله محرك صغير وبارسيك لعبة بمفتاح (رون)، بارسيك يشخر مثل توبا في الليل (توبا)، شيء يهتز في حلقه (فيليا). "
                 "سيارة رون تطن حين نشغلها بمفتاح صغير، لكن لا مفتاح على ظهر بارسيك ولا على ذيله ولا حتى خلف أذنه: لم يشغله أحد، إنه يخرخر وحده. "
                 "توبا يرينا كيف يشخر… فيصفر مثل الغلاية! لكن الشخير عال وفيه فواصل، أما بارسيك فيخرخر بهدوء بلا توقف، وهو ليس نائما: عيناه مفتوحتان وأذناه تسمعان. "
                 "فيليا يعانق بارسيك بلطف… فيهتز شيء في رقبته، وفم بارسيك مغلق! فكرة فيليا صحيحة: الخرخرة تخرج من الحلق. في الحلق باب صغير للهواء، وعضلات صغيرة تغلقه وتفتحه مرات كثيرة في ثانية واحدة، أسرع من تصفيق رون وتوبا، فيهتز الهواء: خر! والقطط تخرخر عند الشهيق والزفير، لذلك لا تنتهي الخرخرة؛ أما نحن فنتكلم ونزمجر عند الزفير فقط. ضع كفك على حلقك وقل: آآآ، فتشعر به يهتز. هذا الباب عند الجميع، وبه يخرج الصوت، لكن القطط وحدها تخرخر حقا. "
                 "لماذا تخرخر القطط؟ حين تكون سعيدة وهادئة: دفء وشبع وأصدقاء قريبون، فالخرخرة مثل ابتسامة نسمعها. القطة الأم تخرخر لصغارها الذين يولدون وعيونهم مغلقة: يحسون خرخرتها فيعرفون أن الأم قريبة، والصغار يخرخرون لها: أمي، أنا هنا! أنا بخير! وأم بارسيك كانت تخرخر له مثل التهويدة. وأحيانا تخرخر القطة لكي تهدئ نفسها، عند الطبيب مثلا، كما يغني توبا أغنية حين يرعد الرعد. "
                 "الرفق بالقطط: أراد رون أن يعانق بارسيك بقوة… فعانق الثلج! لا نعصر القطط الصغيرة، فهذا يزعجها بل يؤلمها. نمسح القطة بلطف، بالكف على ظهرها، من الرأس إلى الذيل، ولا نشد الذيل لأن ذلك يؤلم. وإن ضربت القطة بذيلها أو خفضت أذنيها فهي غاضبة: نتركها وشأنها، لا نلمسها ولا نمسحها. رون يعانق بارسيك بلطف ويمسح ظهره… فيخرخر بارسيك! "
                 "ألغاز عن القط والخرخرة، ولعبة «يخرخر أم لا يخرخر؟». "
                 "في المساء يقرقر بطن رون أيضا! لكن رون ليس قطا، إنه جرو! "
                 "ولماذا يقرقر البطن؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن القطط والخرخرة والحلق والصوت، وعن الرفق بالقطط، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #القطط")},
 'ja': {'title': "🐱 バルシクは、ねじまき？！ | ねこのバルシク | 子供向けアニメ | 第65話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🐱 フィーリャが、まくらを、もって、バルシクの、ところへ、はしってきて、ドスン！フィーリャが、バルシクを、だきしめると、うでの、中で、「ゴロゴロ…」と、ちいさな、音が！ねこは、どうして、ゴロゴロ、いうのでしょう？ "
                 "考えは三つ：中に、モーターが、あって、バルシクは、ねじまき（ロン）、バルシクは、いびきを、かいてる、よるの、トパみたいに（トパ）、のどで、なにかが、ぶるぶる、してる（フィーリャ）。"
                 "ロンの、ねじまきの、くるまは、ねじで、まくと、ジーって、いうけど、バルシクの、せなかにも、しっぽにも、みみの、うしろにも、ねじは、ありません。だれも、まいていない、バルシクは、じぶんで、ゴロゴロ、いうのです。"
                 "トパが、いびきを、やってみせると、やかんみたいに、ピーピー！でも、いびきは、大きくて、ときどき、とまります。バルシクの、ゴロゴロは、ちいさくて、とまらないし、バルシクは、ねていません。目は、あいていて、みみも、きいています。"
                 "フィーリャが、そっと、だきしめると、くびの、ところが、ぶるぶる。バルシクの、口は、しまっています！フィーリャの、考えが、あたり。ゴロゴロは、のどで、うまれます。のどには、くうきの、ちいさな、ドアが、あって、ちいさな、きんにくが、いちびょうに、なんかいも、しめたり、あけたり。ロンと、トパの、はくしゅより、はやいんです。くうきが、ふるえて、ゴロゴロ！ねこは、すうときも、はくときも、ゴロゴロ、いうから、とまらないの。ぼくたちが、はなしたり、うなったり、できるのは、はくときだけ。のどに、てを、あてて、「アー」と、いうと、ぶるぶる。ドアは、みんなに、あって、それで、こえが、でます。でも、ほんとうに、ゴロゴロ、いうのは、ねこだけ。"
                 "ねこは、どうして、ゴロゴロ、いうの？きもちよくて、おちついている、とき。あったかくて、おなかいっぱいで、ともだちが、そばに、いる、とき。ゴロゴロは、きこえる、えがおです。ママねこは、目が、まだ、とじている、ちいさな、こねこに、ゴロゴロ。こねこは、ゴロゴロを、かんじて、ママが、そばに、いると、わかります。こねこも、「ママ、ここだよ！しあわせ！」と、ゴロゴロ。バルシクの、ママも、こもりうたみたいに、ゴロゴロ、いってくれました。それに、ねこは、おいしゃさんなどで、じぶんを、おちつかせるためにも、ゴロゴロ、いいます。かみなりの、ときに、うたを、うたう、トパと、おなじですね。"
                 "ねこに、やさしく：ロンは、バルシクを、ぎゅーっと、だきしめようとして、ゆきを、だっこ！こねこを、ぎゅうぎゅう、だきしめると、いやだし、いたいの。ねこは、てで、せなかを、あたまから、しっぽへ、やさしく、なでます。しっぽは、ひっぱらない、いたいから。しっぽを、バタバタ、ふったり、みみを、ふせたり、したら、おこっている、しるし。そっとして、さわらない、なでない。ロンが、やさしく、だきしめて、せなかを、なでると、バルシクは、ゴロゴロ！"
                 "ねこと、ゴロゴロの、なぞなぞと、「ゴロゴロ、いう？いわない？」ゲーム。"
                 "ゆうがた、ロンの、おなかも、グーって、なりました。でも、ロンは、ねこじゃなくて、こいぬです！"
                 "では、おなかは、どうして、グーって、なるのでしょう？\n\n"
                 "ねこと、ゴロゴロ、のどと、こえ、そして、ねこへの、やさしい、さわりかたを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #ゴロゴロ")},
 'tr': {'title': "🐱 BARSİK KURMALI OYUNCAK MI?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 65",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🐱 Filya bir yastık alıp Barsik'e koşuyor ve düşüyor! Güm! Sonra Filya Barsik'e sarılıyor ve tam kucağında yavaş bir ses geliyor: “Mır mır…” Kediler neden mırlar?\n\n"
                 "Üç tahmin: içinde küçük bir motor var, Barsik kurmalı oyuncak (Ron), Barsik horluyor, gece Topa gibi (Topa), boğazında bir şey titriyor (Filya). "
                 "Ron'un kurmalı arabası küçük bir anahtarla kurulunca vızlar, ama Barsik'in sırtında, kuyruğunda, kulağının arkasında bile anahtar yok: kimse Barsik'i kurmadı, kendi kendine mırlıyor. "
                 "Topa nasıl horladığını gösteriyor ve çaydanlık gibi ıslık çalıyor! Ama horlama yüksek sesli ve aralıdır, Barsik ise çok yavaş ve ara vermeden mırlıyor; üstelik uyumuyor: gözleri açık, kulakları dinliyor. "
                 "Filya Barsik'e nazikçe sarılıyor: tam boynunda bir şey titriyor ve Barsik'in ağzı kapalı! Filya haklıymış: mırlama boğazda oluşur. Boğazda hava için küçük bir kapı var; minicik kaslar onu bir saniyede çok kez kapatıp açar, Ron'la Topa'nın alkışından da hızlı, hava titrer: mır! Kediler nefes alırken de verirken de mırlar, bu yüzden mırlama bitmez; biz ise sadece nefes verirken konuşur ve hırlarız. Elini boğazına koy ve “aaa” de: titriyor! Bu kapı herkeste var, ses böyle çıkar, ama gerçekten sadece kediler mırlar. "
                 "Kediler neden mırlar? İyi ve rahat olunca: sıcakta, tokken, dostlarının yanında; mırlama duyulan bir gülümseme gibidir. Anne kedi, gözleri henüz kapalı minicik yavrularına mırlar: yavrular mırlamayı hisseder ve annelerinin yanlarında olduğunu bilir, onlar da “Anne, buradayım, iyiyim!” diye mırlar. Barsik'in annesi de ona ninni gibi mırlardı. Kedi bazen de sakinleşmek için mırlar, mesela doktorda; tıpkı gök gürleyince şarkı söyleyen Topa gibi. "
                 "Kedilere nazik olmak: Ron, Barsik'e sımsıkı sarılmak istedi ve kara sarıldı! Yavru kediler sıkılmaz: hoşlarına gitmez, canları bile yanar. Kedi nazikçe, avuçla, sırtından, başından kuyruğuna doğru sevilir; kuyruk çekilmez, acıtır. Kedi kuyruğunu sağa sola vuruyorsa ya da kulaklarını yatırdıysa kızgındır: onu rahat bırakırız, dokunmayız, sevmeyiz. Ron, Barsik'e nazikçe sarılıp sırtını okşuyor ve Barsik mırlıyor! "
                 "Kedi ve mırlama hakkında bilmeceler ve “Mırlar mı, mırlamaz mı?” oyunu. "
                 "Akşam Ron'un karnı da guruldıyor: “Gurrr!” Ama Ron kedi değil, köpek yavrusu! "
                 "Peki karın neden guruldar?\n\n"
                 "Kediler, mırlama, boğaz ve ses, kedilere nazik davranmak hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kedi")},
 'id': {'title': "🐱 BARSIK PAKAI KUNCI PUTAR?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 65",
        'desc': ("🐱 Filya mengambil bantal, berlari ke Barsik — lalu jatuh! Buk! Lalu Filya memeluk Barsik, dan ada bunyi pelan pas di pelukannya: “Rrr, rrr…” Kenapa kucing mendengkur?\n\n"
                 "Tiga tebakan: di dalamnya ada mesin kecil dan Barsik pakai kunci putar (Ron), Barsik ngorok, seperti Topa kalau malam (Topa), ada yang bergetar di tenggorokannya (Filya). "
                 "Mobil-mobilan Ron berbunyi kalau diputar pakai kunci kecil, tapi di punggung, di ekor, bahkan di belakang telinga Barsik tidak ada kunci: tidak ada yang memutar Barsik, dia mendengkur sendiri. "
                 "Topa menunjukkan cara dia ngorok — dan bersiul seperti teko! Tapi ngorok itu keras dan ada jedanya, sedangkan Barsik mendengkur pelan sekali tanpa jeda, dan dia tidak tidur: matanya terbuka, telinganya mendengar. "
                 "Filya memeluk Barsik dengan lembut — ada yang bergetar pas di lehernya, dan mulut Barsik tertutup! Tebakan Filya betul: dengkuran kucing terjadi di tenggorokan. Di tenggorokan ada pintu kecil untuk udara; otot-otot kecil menutup dan membukanya berkali-kali dalam satu detik, lebih cepat dari tepuk tangan Ron dan Topa, lalu udara bergetar: rrr! Kucing mendengkur saat tarik napas dan saat buang napas, makanya dengkurannya tidak berhenti; kita bicara dan menggeram hanya saat buang napas. Taruh tangan di tenggorokan dan bilang “Aaa” — bergetar: semua orang punya pintu ini, begitulah suara terjadi, tapi yang betul-betul mendengkur hanya kucing. "
                 "Kenapa kucing mendengkur? Saat merasa senang dan tenang: hangat, kenyang, ada teman di dekatnya — dengkuran itu seperti senyum yang bisa didengar. Induk kucing mendengkur untuk anak-anaknya yang masih kecil sekali dan matanya masih tertutup: mereka merasakan dengkuran itu dan tahu ibunya dekat, lalu anak kucing ikut mendengkur: “Ibu, aku di sini! Aku senang!” Ibu Barsik juga dulu mendengkur untuknya, seperti lagu nina bobo. Kadang kucing mendengkur untuk menenangkan diri, misalnya di dokter — sama seperti Topa yang bernyanyi kalau ada petir. "
                 "Sayang kucing: Ron mau memeluk Barsik erat-erat — malah memeluk salju! Anak kucing jangan diremas: kucing tidak suka, bahkan sakit. Kucing dielus dengan lembut, pakai telapak tangan, di punggung, dari kepala ke ekor; ekor tidak boleh ditarik, sakit. Kalau kucing mengibaskan ekor atau telinganya ditekuk ke belakang, dia marah: jangan diganggu, tidak disentuh dan tidak dielus. Ron memeluk Barsik dengan lembut, mengelus punggungnya — dan Barsik mendengkur! "
                 "Teka-teki tentang kucing dan dengkuran, dan permainan “Mendengkur atau tidak?”. "
                 "Malam hari, perut Ron juga berbunyi: “Kruuuk!” Tapi Ron bukan kucing, dia anak anjing! "
                 "Lalu kenapa perut berbunyi?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang kucing, dengkuran, tenggorokan dan suara, dan cara menyayangi kucing.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
