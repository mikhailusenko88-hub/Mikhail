# Названия и описания серии 64 «Снежное мороженое?!» на 10 языках для YouTube (16.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🍦 СНЕЖНОЕ МОРОЖЕНОЕ?! Можно ли есть снег | Кот Барсик | Новая серия 64».
# Вид — как yt74.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Первая часть названия (до « | ») — она же на обложке, слова — из первой реплики Рона в tr64.py:
#   SNOW ICE CREAM?! / ¿HELADO DE NIEVE?! / SORVETE DE NEVE?! / बर्फ़ वाली आइसक्रीम?! / EIS AUS SCHNEE?! / UNE GLACE À LA NEIGE ?! / آيس كريم من الثلج؟! / 雪の、アイス？！ / KARDAN DONDURMA?! / ES KRIM SALJU?!
#   Дальше — бренд | главный запрос | «серия» N (trTitle в studio_js/lang_lib.js).
# Первая строка описания — запрос темы («можно ли есть снег»); tr и ja — сначала строка lang_lib.js (TR_CFG). id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
#   Опорные слова темы — в тексте: можно ли есть снег, снежное мороженое, почему снег грязный. Пятый хэштег — тема серии (снег).
# Вопрос серии и слова — как в tr64.py. Последний вопрос — вопрос серии 65 («Почему кошки мурлычут?»), как в конце tr64.py и в yt65.py.
# Безопасность — как в репликах: снег и сосульки не едим; мороженое — дома, маленькими кусочками, не на морозе; лизнул снежок — сказать маме и выпить тёплого чая; снег для опыта топим с мамой, банан режут мама или папа.
# Где спрятано мороженое, не говорим: сюрприз. Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt64.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "🍦 SNOW ICE CREAM?! | Barsik the Cat | Cartoon for Kids | Episode 64",
        'desc': ("Can you eat snow? A cartoon for kids\n\n"
                 "🍦 “Snow ice cream!” says Ron, and he almost eats a snowball! Why can't we eat snow?\n\n"
                 "Pik hid some real ice cream: solve three clues, and you'll find it! "
                 "The first clue: the white snowball has a secret. The friends melt it at home, and there's dust, sand and somebody's hair in the water! Why is snow dirty? It only looks clean: a snowflake flies for a long time and picks up dust, and then paws, boots and sleds go over the snow. There are germs in it, too, and you can't see them even with a magnifying glass. "
                 "The second clue: hold me in your paw until you count to ten! Topa can't do it: snow is very cold, and that's why your throat hurts later. Ice cream is cold, too, but it's clean, and we eat it at home, where it's warm, in little bites. "
                 "The third clue: eat a whole mountain, and you'll drink one little sip! A big pile of snow melts, and there's only a little water at the bottom: snow is almost all air, like a down pillow. Snow doesn't stop thirst. If you get thirsty outside, run home for water and warm tea! "
                 "Three clues are solved. So where's the ice cream? Pik's last riddle will help! "
                 "Try it at home with your mom: melt a little snow and see what's left. "
                 "Good rules: we don't eat snow or icicles, and we don't eat ice cream out in the cold. If a little one licked a snowball, don't be scared: tell your mom and drink warm tea. "
                 "Riddles and the game “Eat it or not?”: a snowball, a strawberry, an icicle and a mitten (Ron gets it wrong!). "
                 "And a real treat: banana ice cream! Mom or Dad cuts a banana into slices, the slices spend the night in the freezer, and in the morning you mash them with a spoon. "
                 "In the evening, something rumbles softly by the teacups: it's Barsik! Why do cats purr?\n\n"
                 "A kind educational cartoon for kids about snow: why we don't eat it, why it's dirty, and why it doesn't stop thirst.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #snow #learningforkids")},
 'es': {'title': "🍦 ¿HELADO DE NIEVE?! | Barsik el Gato | Dibujos animados para niños | Episodio 64",
        'desc': ("¿Se puede comer nieve? Dibujos animados para niños\n\n"
                 "🍦 «¡Helado de nieve!», dice Ron, ¡y casi se come una bola de nieve! ¿Por qué no se come la nieve?\n\n"
                 "Pik escondió un helado de verdad: ¡resuelvan tres pistas y lo encuentran! "
                 "La primera pista: la bola blanca guarda un secreto. Los amigos la derriten en casa, ¡y en el agua hay polvo, arena y pelo de alguien! ¿Por qué la nieve está sucia? Solo parece limpia: el copo vuela mucho rato y junta polvo, y luego por la nieve pasan patitas, zapatos y trineos. También hay microbios, y no se ven ni con la lupa. "
                 "La segunda pista: ¡tenme en la patita hasta contar diez! Topa no aguanta: la nieve es muy fría, y por eso luego duele la garganta. El helado también es frío, pero está limpio, y lo comemos en casa, calentitos y de a poquitos. "
                 "La tercera pista: ¡comes una montaña y bebes un traguito! Una montaña de nieve se derrite y solo queda un poco de agua en el fondo: la nieve es casi puro aire, como una almohada de plumón. La nieve no quita la sed. Si afuera te da sed, ¡corre a casa por agua y té calentito! "
                 "Ya están las tres pistas. ¿Y dónde está el helado? ¡La última adivinanza de Pik lo dirá! "
                 "Pruébenlo en casa con mamá: derritan un poco de nieve y miren qué queda. "
                 "Buenas reglas: no comemos nieve ni carámbanos, y tampoco helado afuera, con frío. Si un pequeñito lamió la nieve, sin miedo: avisamos a mamá y tomamos té tibio. "
                 "Adivinanzas y el juego «¿Se come o no se come?»: una bola de nieve, una fresa, un carámbano y un guante (¡Ron se equivoca!). "
                 "Y algo rico de verdad: ¡helado de banana! Mamá o papá corta la banana en rueditas, las rueditas pasan la noche en el congelador, y en la mañana se aplastan con una cuchara. "
                 "Por la noche, junto al té, algo suena bajito: ¡es Barsik! ¿Por qué ronronean los gatos?\n\n"
                 "Dibujos animados educativos para niños sobre la nieve: por qué no se come, por qué está sucia y por qué no quita la sed.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #nieve #niños")},
 'pt': {'title': "🍦 SORVETE DE NEVE?! | Barsik o Gato | Desenho animado infantil | Episódio 64",
        'desc': ("Pode comer neve? Desenho animado para crianças\n\n"
                 "🍦 “Sorvete de neve!”, diz o Ron, e quase come uma bola de neve! Por que não se come neve?\n\n"
                 "A Pik escondeu um sorvete de verdade: resolvam três pistas e vão achar! "
                 "A primeira pista: a bola branca guarda um segredo. Os amigos derretem a bola em casa, e na água tem poeira, areia e pelo de alguém! Por que a neve é suja? Ela só parece limpa: o floco voa bastante tempo e junta poeira, e depois passam patinhas, botas e trenós por cima. E tem micróbios também: nem com a lupa dá para ver. "
                 "A segunda pista: me segure na patinha até contar dez! O Topa não aguenta: a neve é muito gelada, e por isso depois a garganta dói. Sorvete também é gelado, mas é limpo, e a gente come em casa, no quentinho, aos pouquinhos. "
                 "A terceira pista: coma uma montanha e beba um golinho! Uma montanha de neve derrete, e só fica um pouquinho de água no fundo: a neve é quase só ar, que nem um travesseiro de pluma. Neve não mata a sede. Deu sede no passeio? Corra para casa: lá tem água e chá quentinho! "
                 "As três pistas estão resolvidas. E cadê o sorvete? A última adivinha da Pik vai ajudar! "
                 "Façam o teste em casa com a mamãe: derretam um pouquinho de neve e vejam o que sobra. "
                 "Boas regras: neve e pingente de gelo não se come, e sorvete não se come lá fora, no frio. Se um pequenino lamber a neve, sem medo: conta para a mamãe e toma chá quentinho. "
                 "Adivinhas e o jogo “Come ou não come?”: bola de neve, morango, pingente de gelo e luva (o Ron erra!). "
                 "E uma delícia de verdade: sorvete de banana! A mamãe ou o papai corta a banana em rodelas, as rodelas passam a noite no freezer, e de manhã a gente amassa com a colher. "
                 "À noite, na hora do chá, alguma coisa faz um barulhinho: é o Barsik! Por que os gatos ronronam?\n\n"
                 "Desenho educativo para crianças sobre a neve: por que não se come, por que é suja e por que não mata a sede.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #neve")},
 'hi': {'title': "🍦 बर्फ़ वाली आइसक्रीम?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 64",
        'desc': ("क्या बर्फ़ खा सकते हैं? बच्चों का कार्टून\n\n"
                 "🍦 “बर्फ़ वाली आइसक्रीम!” रॉन कहता है, और स्नोबॉल खाते-खाते बचता है! बर्फ़ क्यों नहीं खाते?\n\n"
                 "पिक ने असली आइसक्रीम छिपाई है: तीन सुराग सुलझाओ, तो मिल जाएगी! "
                 "पहला सुराग: सफ़ेद स्नोबॉल में एक राज़ है। दोस्त उसे घर पर पिघलाते हैं, और पानी में निकलती है धूल, रेत और किसी का बाल! बर्फ़ गंदी क्यों होती है? वो बस साफ़ दिखती है: फाहा बहुत देर तक उड़ता है और रास्ते में धूल बटोरता है, फिर बर्फ़ पर पंजे, जूते और स्लेज चलते हैं। उसमें कीटाणु भी होते हैं, जो लेंस से भी नहीं दिखते। "
                 "दूसरा सुराग: मुझे पंजे में पकड़े रहो और दस तक गिनो! टोपा से नहीं होता: बर्फ़ बहुत ठंडी होती है, इसीलिए फिर गला दुखता है। आइसक्रीम भी ठंडी है, पर वो साफ़ होती है, और उसे घर की गरमी में, छोटे-छोटे टुकड़ों में खाते हैं। "
                 "तीसरा सुराग: पूरा पहाड़ खाओगे, बस एक घूँट पियोगे! बर्फ़ का पूरा ढेर पिघलता है, और कटोरे में नीचे ज़रा-सा पानी बचता है: बर्फ़ में लगभग बस हवा है, रोएँ वाले तकिये की तरह। बर्फ़ से प्यास नहीं बुझती। बाहर प्यास लगे, तो घर भागो: वहाँ पानी और गरम चाय है! "
                 "तीनों सुराग सुलझ गए। तो आइसक्रीम कहाँ है? पिक की आख़िरी पहेली बताएगी! "
                 "घर पर मम्मी के साथ जाँचो: थोड़ी बर्फ़ पिघलाओ और देखो, क्या बचता है। "
                 "अच्छी आदतें: बर्फ़ और बर्फ़ की डंडियाँ नहीं खाते, और बाहर ठंड में आइसक्रीम भी नहीं खाते। अगर छोटे बच्चे ने बर्फ़ चाट ली, तो डरते नहीं: मम्मी को बताते हैं और गरम चाय पीते हैं। "
                 "पहेलियाँ और खेल “खाते हैं या नहीं?”: स्नोबॉल, स्ट्रॉबेरी, बर्फ़ की डंडी और दस्ताना (रॉन ग़लत बताता है!)। "
                 "और असली मज़ा: केले की आइसक्रीम! मम्मी या पापा केले को गोल-गोल काटते हैं, टुकड़े पूरी रात फ़्रीज़र में रहते हैं, और सुबह उन्हें चम्मच से मसलते हैं। "
                 "शाम को चाय के समय कोई धीरे-धीरे घुरघुराता है: ये तो बार्सिक है! बिल्लियाँ घुर-घुर क्यों करती हैं?\n\n"
                 "बर्फ़ के बारे में बच्चों का प्यारा शैक्षिक कार्टून: उसे क्यों नहीं खाते, वो गंदी क्यों होती है, और उससे प्यास क्यों नहीं बुझती।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #बर्फ़")},
 'de': {'title': "🍦 EIS AUS SCHNEE?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 64",
        'desc': ("Darf man Schnee essen? Zeichentrick für Kinder\n\n"
                 "🍦 „Eis aus Schnee!“, ruft Ron und isst fast einen Schneeball! Warum darf man keinen Schnee essen?\n\n"
                 "Pik hat echtes Eis versteckt: Löst drei Hinweise, dann findet ihr es! "
                 "Der erste Hinweis: Der weiße Schneeball hat ein Geheimnis. Die Freunde lassen ihn zu Hause schmelzen, und im Wasser sind Staub, Sand und ein Haar! Warum ist Schnee schmutzig? Er sieht nur sauber aus: Eine Schneeflocke fliegt ganz lange und sammelt unterwegs Staub ein, und dann gehen Pfoten, Stiefel und Schlitten drüber. Keime sind auch drin, und die sieht man nicht mal durch die Lupe. "
                 "Der zweite Hinweis: Halt mich in der Pfote, bis du bis zehn gezählt hast! Topa schafft es nicht: Schnee ist sehr kalt, darum tut danach der Hals weh. Eis ist auch kalt, aber sauber, und wir essen es zu Hause im Warmen, in kleinen Häppchen. "
                 "Der dritte Hinweis: Isst du einen ganzen Berg, trinkst du nur ein Schlückchen! Ein ganzer Berg Schnee schmilzt, und nur ganz unten ist ein bisschen Wasser: Schnee ist fast nur Luft, wie ein Daunenkissen. Schnee löscht keinen Durst. Hast du draußen Durst, lauf nach Hause: Da gibt's Wasser und warmen Tee! "
                 "Drei Hinweise sind geknackt. Und wo ist das Eis? Piks letztes Rätsel hilft weiter! "
                 "Probiert es zu Hause mit Mama aus: Schmelzt ein bisschen Schnee und schaut, was übrig bleibt. "
                 "Gute Regeln: Schnee und Eiszapfen essen wir nicht, und Eis essen wir nicht draußen in der Kälte. Hat ein Kind am Schneeball geleckt: keine Angst, wir sagen es Mama und trinken warmen Tee. "
                 "Rätsel und das Spiel „Isst man das oder nicht?“: Schneeball, Erdbeere, Eiszapfen und Handschuh (Ron liegt falsch!). "
                 "Und etwas richtig Leckeres: Bananeneis! Mama oder Papa schneidet die Banane in Scheiben, die Scheiben bleiben über Nacht im Gefrierfach, und morgens zerdrückt man sie mit dem Löffel. "
                 "Am Abend brummt beim Tee etwas ganz leise: Das ist Barsik! Warum schnurren Katzen?\n\n"
                 "Ein lieber, lehrreicher Zeichentrick für Kinder über Schnee: warum wir ihn nicht essen, warum er schmutzig ist und warum er keinen Durst löscht.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #schnee")},
 'fr': {'title': "🍦 UNE GLACE À LA NEIGE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 64",
        'desc': ("Peut-on manger la neige ? Dessin animé pour enfants\n\n"
                 "🍦 « Une glace à la neige ! » dit Ron, et il manque de manger une boule de neige ! Pourquoi on ne mange pas la neige ?\n\n"
                 "Pik a caché une vraie glace : devinez trois indices, et vous la trouverez ! "
                 "Le premier indice : la boule de neige blanche cache un secret. Les amis la font fondre à la maison, et dans l'eau, il y a de la poussière, du sable et le poil de quelqu'un ! Pourquoi la neige est sale ? Elle a juste l'air propre : un flocon vole longtemps et ramasse la poussière en chemin, puis des pattes, des bottes et des luges passent dessus. Il y a aussi des microbes : même à la loupe, on ne les voit pas. "
                 "Le deuxième indice : tiens-moi dans ta patte, et compte jusqu'à dix ! Topa n'y arrive pas : la neige est très froide, et voilà pourquoi on a mal à la gorge après. La glace aussi, c'est froid, mais elle est propre, et on la mange à la maison, au chaud, par petites bouchées. "
                 "Le troisième indice : mange une montagne, et tu bois une gorgée ! Toute une montagne de neige fond, et il reste juste un peu d'eau au fond du bol : la neige, c'est surtout de l'air, comme un oreiller en duvet. La neige n'enlève pas la soif. Si tu as soif dehors, rentre à la maison : il y a de l'eau et du thé chaud ! "
                 "Les trois indices sont devinés. Et la glace, elle est où ? La dernière devinette de Pik va nous aider ! "
                 "Essayez à la maison avec maman : faites fondre un peu de neige, et regardez ce qui reste. "
                 "Les bonnes règles : on ne mange ni la neige ni les glaçons du toit, et on ne mange pas de glace dehors, dans le froid. Un petit a léché une boule de neige ? Pas de panique : on le dit à maman, et on boit du thé chaud. "
                 "Des devinettes et le jeu « Ça se mange, ou pas ? » : une boule de neige, une fraise, un glaçon et une moufle (Ron se trompe !). "
                 "Et un vrai régal : la glace à la banane ! Maman ou papa coupe la banane en rondelles, les rondelles passent la nuit au congélateur, et le matin, on les écrase avec une cuillère. "
                 "Le soir, pendant le thé, on entend un petit bruit tout doux : c'est Barsik ! Pourquoi les chats ronronnent ?\n\n"
                 "Un dessin animé éducatif tout doux pour enfants sur la neige : pourquoi on ne la mange pas, pourquoi elle est sale, et pourquoi elle n'enlève pas la soif.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #neige")},
 'ar': {'title': "🍦 آيس كريم من الثلج؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 64",
        'desc': ("هل يمكن أكل الثلج؟ كرتون للأطفال\n\n"
                 "🍦 «آيس كريم من الثلج!» يقول رون، ويكاد يأكل كرة ثلج! لماذا لا نأكل الثلج؟\n\n"
                 "خبأت بيك آيس كريم حقيقيا: اكتشفوا ثلاثة أدلة وستجدونه! "
                 "الدليل الأول: في كرة الثلج البيضاء سر. يذيبها الأصدقاء في البيت، وفي الماء غبار ورمل وشعرة! لماذا الثلج متسخ؟ إنه يبدو نظيفا فقط: الندفة تطير طويلا وتجمع الغبار في طريقها، ثم تدوس الثلج الأقدام والأحذية والمزالج. وفيه جراثيم لا نراها حتى بالعدسة. "
                 "الدليل الثاني: أمسكني في يدك حتى تعد إلى عشرة! توبا لا يستطيع: الثلج بارد جدا، ولهذا يؤلمنا الحلق بعد ذلك. الآيس كريم بارد أيضا، لكنه نظيف، ونأكله في البيت الدافئ قطعا صغيرة. "
                 "الدليل الثالث: تأكل جبلا، وتشرب رشفة! يذوب جبل الثلج كله، ويبقى في الوعاء ماء قليل جدا: الثلج كله هواء تقريبا، مثل وسادة الريش. الثلج لا يروي العطش. إن عطشت في الخارج فارجع إلى البيت: هناك ماء وشاي دافئ! "
                 "اكتشفنا الأدلة الثلاثة. فأين الآيس كريم؟ لغز بيك الأخير سيساعدنا! "
                 "جربوا في البيت مع ماما: أذيبوا قليلا من الثلج، وانظروا ماذا يبقى. "
                 "عادات جميلة: لا نأكل الثلج ولا دلايات الجليد، ولا نأكل الآيس كريم في البرد. وإذا لعق صغير الثلج فلا نخاف: نخبر ماما، ونشرب شايا دافئا. "
                 "ألغاز ولعبة «نأكله أم لا؟»: كرة ثلج، فراولة، دلاية جليد، وقفاز (رون يخطئ!). "
                 "وشيء لذيذ حقا: آيس كريم الموز! تقطع ماما أو بابا الموز دوائر، وتبقى الدوائر في الفريزر طوال الليل، وفي الصباح نهرسها بالملعقة. "
                 "وفي المساء، عند الشاي، صوت هادئ: إنه بارسيك! لماذا تخرخر القطط؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الثلج: لماذا لا نأكله، ولماذا هو متسخ، ولماذا لا يروي العطش، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الثلج")},
 'ja': {'title': "🍦 雪の、アイス？！ | ねこのバルシク | 子供向けアニメ | 第64話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "雪は食べてもいい？子供向けアニメ\n\n"
                 "🍦 「雪の、アイスだ！」ロンが、ゆきだまを、たべちゃうところでした！雪は、どうして、たべちゃ、だめなのでしょう？"
                 "ピクは、ほんものの、アイスを、かくしました。ヒントは、みっつ。ぜんぶ、あてたら、見つかるよ！"
                 "ひとつめの、ヒント：しろい、ゆきだまには、ひみつが、ある。おうちで、とかしたら、お水に、ほこりと、すなと、だれかの、毛！雪は、どうして、きたないの？きれいに、見えるだけなのです。雪は、ながい、あいだ、とんできて、ほこりを、あつめます。じめんに、つもると、あしや、くつで、ふまれて、そりも、とおります。ばいきんも、いて、虫めがねでも、見えません。"
                 "ふたつめの、ヒント：じゅう、かぞえるまで、ぼくを、てで、もってて！トパは、がまん、できません。雪は、とっても、つめたいから、のどが、いたくなるのです。アイスも、つめたいけど、きれいだし、あったかい、おうちで、ちょっとずつ、たべます。"
                 "みっつめの、ヒント：おやま、ひとつ、たべても、のめるのは、ひとくち！やまもりの、雪を、とかしたら、お水は、ちょっとだけ。雪は、ほとんど、くうき。うもうの、まくらみたい！雪は、のみものじゃないね。おそとで、のどが、かわいたら、おうちへ。お水も、あったかい、おちゃも、あるよ！"
                 "ヒントは、みっつとも、せいかい。じゃあ、アイスは、どこ？ピクの、さいごの、なぞなぞが、おしえてくれます！"
                 "おうちで、ママと、やってみてね：雪を、すこし、とかしたら、なにが、のこるかな？"
                 "やくそく：雪も、つららも、たべない。さむい、おそとでは、アイスも、たべない。ちっちゃいこが、雪を、なめちゃっても、だいじょうぶ。ママに、いって、あったかい、おちゃを、のもうね。"
                 "なぞなぞと、「たべる？たべない？」ゲーム。ゆきだま、いちご、つらら、てぶくろ（ロンは、まちがえちゃった！）。"
                 "そして、ほんとうに、おいしい、バナナアイス！ママか、パパに、バナナを、まるく、きって、もらって、ひとばん、れいとうこへ。あさ、スプーンで、つぶすと、できあがり！"
                 "よる、おちゃの、じかんに、しずかな、おとが、します。バルシクだ！ねこは、どうして、ゴロゴロ、いうのでしょう？\n\n"
                 "雪は、どうして、たべないの、どうして、きたないの、どうして、のどが、かわいたままなのかを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #雪")},
 'tr': {'title': "🍦 KARDAN DONDURMA?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 64",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Kar yenir mi? Çocuklar için çizgi film\n\n"
                 "🍦 “Kardan dondurma!” diyor Ron ve az kalsın bir kartopu yiyor! Kar neden yenmez?\n\n"
                 "Pik gerçek dondurma saklamış: üç ipucunu çözen onu bulacak! "
                 "İlk ipucu: beyaz kartopunun bir sırrı var. Arkadaşlar onu evde eritiyor, suyun içinde toz, kum ve birinin tüyü var! Kar neden kirli? Kar sadece temiz görünür: kar tanesi uzun uzun uçar, yolda toz toplar, sonra üstünden patiler, botlar ve kızaklar geçer. Karda mikroplar da var, onlar büyüteçle bile görünmez. "
                 "İkinci ipucu: beni patinde tut, ona kadar say! Topa dayanamıyor: kar çok soğuktur, boğaz bu yüzden ağrır. Dondurma da soğuk, ama temizdir, onu evde, sıcakta, küçük lokmalarla yeriz. "
                 "Üçüncü ipucu: koca bir dağ yersin, bir yudum içersin! Dağ gibi kar eriyor, kasenin dibinde azıcık su kalıyor: karın çoğu hava, kuş tüyü yastık gibi. Kar susuzluğu gidermez. Dışarıda susarsan eve koş: orada su ve sıcak çay var! "
                 "Üç ipucu da çözüldü. Peki dondurma nerede? Pik'in son bilmecesi yardım edecek! "
                 "Annenizle evde deneyin: biraz kar eritin, bakın geriye ne kalacak. "
                 "Güzel kurallar: kar ve buz sarkıtı yenmez, soğukta dışarıda dondurma da yenmez. Bir ufaklık kar yaladıysa korkmayız: anneye söyleriz, sıcak çay içeriz. "
                 "Bilmeceler ve “Yenir mi, yenmez mi?” oyunu: kartopu, çilek, buz sarkıtı ve eldiven (Ron yanılıyor!). "
                 "Bir de gerçek bir lezzet: muzlu dondurma! Anne ya da baba muzu yuvarlak yuvarlak keser, dilimler bütün gece buzlukta kalır, sabah kaşıkla ezilir. "
                 "Akşam çay içerken hafif bir ses geliyor: bu Barsik! Kediler neden mırlar?\n\n"
                 "Kar hakkında sevimli, eğitici bir çizgi film: kar neden yenmez, neden kirlidir, susuzluğu neden gidermez.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kar")},
 'id': {'title': "🍦 ES KRIM SALJU?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 64",
        'desc': ("Bolehkah makan salju? Kartun untuk anak\n\n"
                 "🍦 “Es krim salju!” kata Ron, dan dia hampir makan bola salju! Kenapa salju tidak boleh dimakan?\n\n"
                 "Pik menyembunyikan es krim asli: tebak tiga petunjuk, nanti ketemu! "
                 "Petunjuk pertama: bola salju putih punya rahasia. Mereka mencairkannya di rumah, dan di airnya ada debu, pasir, dan sehelai bulu! Kenapa salju kotor? Salju cuma tampak bersih: kepingan salju terbang lama sekali sambil mengumpulkan debu, lalu diinjak kaki, sepatu bot, dan kereta luncur. Ada kuman juga, pakai kaca pembesar pun tidak terlihat. "
                 "Petunjuk kedua: pegang aku di tangan sampai hitungan sepuluh! Topa tidak tahan: salju dingin sekali, makanya tenggorokan jadi sakit. Es krim juga dingin, tapi bersih, dan kita makan di rumah yang hangat, sedikit-sedikit. "
                 "Petunjuk ketiga: makan satu gunung, minumnya cuma seteguk! Salju yang menggunung mencair, dan airnya cuma sedikit di dasar mangkuk: salju hampir semuanya udara, seperti bantal bulu. Makan salju tetap haus. Haus di luar? Ayo pulang, di rumah ada air dan teh hangat! "
                 "Tiga petunjuk sudah terjawab. Jadi es krimnya di mana? Teka-teki terakhir Pik akan membantu! "
                 "Coba di rumah bersama ibu: cairkan sedikit salju, lalu lihat apa yang tersisa. "
                 "Kebiasaan baik: salju dan es gantung tidak dimakan, es krim juga tidak dimakan di luar yang dingin. Kalau adik kecil menjilat salju, jangan takut: bilang ibu, lalu minum teh hangat. "
                 "Teka-teki dan permainan “Dimakan atau tidak?”: bola salju, stroberi, es gantung, dan sarung tangan (Ron salah!). "
                 "Dan yang benar-benar enak: es krim pisang! Ibu atau ayah mengiris pisang bulat-bulat, irisannya ditaruh di freezer semalaman, dan paginya dilumatkan pakai sendok. "
                 "Malam hari, waktu minum teh, ada bunyi pelan: itu Barsik! Kenapa kucing mendengkur?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang salju: kenapa tidak dimakan, kenapa kotor, dan kenapa makan salju tetap haus.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
