# Названия и описания серии 76 «Снеговик в шарфе?!» на 10 языках для YouTube (выход 25.12, 09:30). В perevod/<сборка>.json → ключ "yt".
# Русское: «⛄ СНЕГОВИК В ШАРФЕ?! Кто растает первым | Кот Барсик | Новая серия 76». Первая часть названия (до « | ») — она же на обложке, коротко:
#   SNOWMAN IN A SCARF?! / ¿MUÑECO CON BUFANDA?! / BONECO COM CACHECOL?! / मफ़लर में स्नोमैन?! / SCHNEEMANN IM SCHAL?! / BONHOMME EN ÉCHARPE ?! / رجل الثلج بوشاح؟! / マフラーの、ゆきだるま？！ / ATKILI KARDAN ADAM?! / BONEKA SALJU BERSYAL?!
# СЮРПРИЗ НЕ РАСКРЫВАЕМ: ни в названии, ни в описании не сказано, что снежок в шарфе тает медленнее (и что шарф — «закрытая дверь»); «кто растает первым? угадайте!». Ответы на загадки не даём.
# Вид — как yt75.py: {язык: {'title', 'desc'}}. Слова — как в tr76.py; первый вопрос — вопрос серии (конец tr75.py), последний — вопрос серии 77: Who nibbled the cheese? (конец tr76.py).
# Первая строка описания — фраза поиска: вопрос серии + «мультик для детей»; tr и ja — сначала строка lang_lib.js. id: без хэштегов и без «é» (boneka). ar — без строки 🐱.
# Безопасность — как в репликах: на горке катаемся по очереди и со взрослыми, съехал — отходим в сторонку, мокрые варежки сушим; лёд для опыта просим у мамы.
# Названия ≤ 100 знаков по len() и в UTF-16, первая часть ≤ 24 знаков (python3 yt76.py печатает длины).
YT = {
 'en': {'title': "⛄ SNOWMAN IN A SCARF?! | Barsik the Cat | Cartoon for Kids | Episode 76",
        'desc': ("Will a snowman melt in a warm scarf? Cartoon for kids\n\n"
                 "⛄ Ron is pushing the snowman home: “He's freezing!” “Stop, Ron! He'll melt at home!” And the scarf? It's warm! Will a snowman melt in a warm scarf?\n\n"
                 "Three tests before evening, and the snowman is saved! Ron hugs the snowman and makes his tummy wet: warmth melts snow, but frost is a joy for a snowman. "
                 "Then comes a race in the kitchen: two snowballs, one in Grandma's thickest scarf, one without! Meet Snuggles and Braveheart. Which one will melt first? Take a guess! "
                 "While the snowballs melt, the friends go sledding and try a riddle about tea that stays hot on a hike. In the evening a surprise is waiting in the kitchen! "
                 "Then the friends play a game of warmth knocking at the door, and Filya has a riddle about something that winds around your neck. "
                 "Try it at home: ask Mom for two ice cubes, put one on a saucer and hide the other in a dry mitten. Which one melts later? "
                 "Safety: on the hill we slide in turns and with grown-ups, after sliding we step aside, and wet mittens go to dry. "
                 "Riddles (what makes the schoolbag sleep? Winter break!) and the game “Melts fast or slow?”: a snowball on a radiator, a snowball in a thick fur coat, a snowman in the frost, and a pie next to Topa. Tomorrow the holidays begin! "
                 "Who nibbled the cheese?\n\n"
                 "A kind educational cartoon for kids about snow, warmth and cold: why a snowman isn't cold in the frost, how warmth travels, and why we keep mittens dry.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #snowman #learningforkids")},
 'es': {'title': "⛄ ¿MUÑECO CON BUFANDA?! | Barsik el Gato | Dibujos animados para niños | Episodio 76",
        'desc': ("¿Se derrite un muñeco de nieve con bufanda? Dibujos animados para niños\n\n"
                 "⛄ Ron empuja al muñeco de nieve a casa: «¡Se congela!». «¡Alto, Ron! ¡En casa se derrite!» ¿Y la bufanda? ¡Es calentita! ¿Se derrite un muñeco de nieve con bufanda?\n\n"
                 "¡Tres pruebas antes de la noche y el muñeco se salva! Ron abraza al muñeco y le moja la pancita: el calor derrite la nieve, pero el frío le encanta. "
                 "Después, una carrera en la cocina: dos bolas de nieve, una con la bufanda más gruesa de la abuela y otra sin bufanda. ¡Son Abrigadito y Valiente! ¿Cuál se derrite primero? ¡Adivinen! "
                 "Mientras las bolas se derriten, los amigos van a la colina y prueban una adivinanza sobre el té que sigue caliente en la excursión. ¡Por la noche, en la cocina, los espera una sorpresa! "
                 "Luego juegan a que el calor toca la puerta, y Filya tiene una adivinanza sobre algo que se enrolla al cuello. "
                 "Pruébenlo en casa: pidan a mamá dos cubitos de hielo, uno en un platito y otro escondido en un guante seco. ¿Cuál se derrite más tarde? "
                 "Seguridad: en la colina nos deslizamos por turnos y con adultos, después de bajar nos hacemos a un lado y los guantes mojados se secan. "
                 "Adivinanzas (¿qué hace dormir a la mochila? ¡Las vacaciones!) y el juego «¿Se derrite rápido o despacio?»: una bola en el radiador, una bola con abrigo grueso, un muñeco con helada y un pastelito junto a Topa. ¡Mañana empiezan las vacaciones! "
                 "¿Quién mordió el queso?\n\n"
                 "Dibujos animados educativos para niños sobre la nieve, el calor y el frío: por qué al muñeco no le da frío con la helada, cómo viaja el calor y por qué secamos los guantes.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #muñecodenieve #niños")},
 'pt': {'title': "⛄ BONECO COM CACHECOL?! | Barsik o Gato | Desenho animado infantil | Episódio 76",
        'desc': ("Boneco de neve derrete de cachecol? Desenho animado para crianças\n\n"
                 "⛄ O Ron empurra o boneco de neve para casa: “Ele congelou!” “Para, Ron! Em casa ele derrete!” E o cachecol? Ele é quentinho! Boneco de neve derrete de cachecol?\n\n"
                 "Três testes até a noite, e o boneco se salva! O Ron abraça o boneco e molha a barriguinha dele: o calor derrete a neve, mas o frio é uma alegria para ele. "
                 "Depois, uma corrida na cozinha: duas bolinhas de neve, uma com o cachecol mais grosso da vovó e outra sem! Elas são o Enroladinho e o Valente. Qual derrete primeiro? Palpitem! "
                 "Enquanto as bolinhas derretem, os amigos vão para o morrinho e tentam uma adivinha sobre o chá que fica quente no passeio. De noite, uma surpresa espera na cozinha! "
                 "Depois brincam de calor batendo na porta, e o Filya tem uma adivinha sobre algo que se enrola no pescoço. "
                 "Experimentem em casa: peçam à mamãe dois cubos de gelo, um no pires e outro escondido numa luva seca. Qual derrete depois? "
                 "Segurança: no morrinho a gente desce em fila e com adultos, depois de descer sai do caminho, e luva molhada vai secar. "
                 "Adivinhas (o que faz a mochila dormir? As férias!) e o jogo “Derrete rápido ou devagar?”: uma bolinha no aquecedor, uma bolinha num casaco grosso, um boneco no frio e um pastelzinho ao lado do Topa. Amanhã começam as férias! "
                 "Quem roeu o queijo?\n\n"
                 "Desenho educativo para crianças sobre a neve, o calor e o frio: por que o boneco de neve não sente frio, como o calor viaja e por que a gente seca as luvas.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #bonecodeneve")},
 'hi': {'title': "⛄ मफ़लर में स्नोमैन?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 76",
        'desc': ("क्या गरम मफ़लर में स्नोमैन पिघल जाएगा? बच्चों का कार्टून\n\n"
                 "⛄ रॉन स्नोमैन को घर धकेल रहा है: “वो ठिठुर रहा है!” “रुको, रॉन! घर में वो पिघल जाएगा!” और मफ़लर? वो तो गरम है! क्या गरम मफ़लर में स्नोमैन पिघल जाएगा?\n\n"
                 "शाम तक तीन जाँच, और स्नोमैन बच जाएगा! रॉन स्नोमैन को गले लगाता है और उसका पेट गीला कर देता है: गरमी बर्फ़ को पिघलाती है, पर ठंड स्नोमैन को बहुत भाती है। "
                 "फिर रसोई में दौड़: दो स्नोबॉल, एक दादी के सबसे मोटे मफ़लर में, दूसरा बिना मफ़लर के! मिलिए लपेटू और हिम्मती से। कौन पहले पिघलेगा? अंदाज़ा लगाओ! "
                 "स्नोबॉल पिघलते रहते हैं, और दोस्त पहाड़ी पर जाकर सैर में गरम रहने वाली चाय की पहेली बूझते हैं। शाम को रसोई में एक हैरानी इंतज़ार कर रही है! "
                 "फिर दोस्त खेलते हैं कि गरमी दरवाज़ा खटखटाती है, और फ़िल्या की पहेली है गले में लिपटने वाली चीज़ के बारे में। "
                 "घर पर आज़माओ: मम्मी से बर्फ़ के दो टुकड़े माँगो, एक तश्तरी में रखो और दूसरा सूखे दस्ताने में छिपाओ। कौन देर से पिघलेगा? "
                 "सुरक्षा: पहाड़ी पर बारी-बारी से और बड़ों के साथ फिसलते हैं, फिसलकर किनारे हट जाते हैं, और गीले दस्ताने सुखाते हैं। "
                 "पहेलियाँ (बस्ता किससे सो जाता है? छुट्टियों से!) और खेल “जल्दी पिघलेगा या देर से?”: गरम हीटर पर स्नोबॉल, मोटे कोट में स्नोबॉल, ठंड में स्नोमैन और टोपा के पास रखी पाई। कल से छुट्टियाँ शुरू! "
                 "चीज़ किसने कुतरा?\n\n"
                 "बर्फ़, गरमी और ठंड के बारे में बच्चों का प्यारा शैक्षिक कार्टून: ठंड में स्नोमैन को ठंड क्यों नहीं लगती, गरमी कैसे चलती है और गीले दस्ताने क्यों सुखाते हैं।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #स्नोमैन")},
 'de': {'title': "⛄ SCHNEEMANN IM SCHAL?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 76",
        'desc': ("Schmilzt ein Schneemann im warmen Schal? Zeichentrick für Kinder\n\n"
                 "⛄ Ron schiebt den Schneemann nach Hause: „Er friert!“ „Halt, Ron! Zu Hause schmilzt er doch!“ Und der Schal? Der ist warm! Schmilzt ein Schneemann im warmen Schal?\n\n"
                 "Drei Tests bis zum Abend, und der Schneemann ist gerettet! Ron umarmt den Schneemann und macht sein Bäuchlein nass: Wärme lässt Schnee schmelzen, aber Frost macht ihm Spaß. "
                 "Dann gibt es ein Rennen in der Küche: zwei Schneebälle, einer in Omas dickstem Schal, einer ohne! Das sind Mummelchen und Tapferchen. Wer schmilzt zuerst? Rate mal! "
                 "Während die Schneebälle schmelzen, rodeln die Freunde und lösen ein Rätsel über Tee, der auf der Wanderung warm bleibt. Am Abend wartet in der Küche eine Überraschung! "
                 "Dann spielen sie, wie die Wärme an die Tür klopft, und Filya hat ein Rätsel über etwas, das sich um den Hals wickelt. "
                 "Probiert es zu Hause aus: Bittet Mama um zwei Eiswürfel, einen auf einen Teller, den anderen in einen trockenen Handschuh. Welcher schmilzt später? "
                 "Sicherheit: Auf dem Hügel rodeln wir nacheinander und mit Erwachsenen, nach der Abfahrt gehen wir zur Seite, und nasse Handschuhe werden getrocknet. "
                 "Rätsel (was lässt den Ranzen schlafen? Die Ferien!) und das Spiel „Schmilzt es schnell oder langsam?“: ein Schneeball auf der Heizung, ein Schneeball im dicken Pelz, ein Schneemann im Frost und ein Törtchen neben Topa. Morgen fangen die Ferien an! "
                 "Wer hat den Käse angeknabbert?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Schnee, Wärme und Kälte: warum dem Schneemann im Frost nicht kalt ist, wie Wärme wandert und warum wir Handschuhe trocknen.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #schneemann")},
 'fr': {'title': "⛄ BONHOMME EN ÉCHARPE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 76",
        'desc': ("Un bonhomme de neige fond-il avec une écharpe ? Dessin animé pour enfants\n\n"
                 "⛄ Ron pousse le bonhomme de neige à la maison : « Il a froid ! » « Ron, arrête ! À la maison, il va fondre ! » Et l'écharpe ? Elle est chaude ! Un bonhomme de neige fond-il avec une écharpe ?\n\n"
                 "Trois tests avant ce soir, et le bonhomme est sauvé ! Ron serre le bonhomme dans ses bras et lui mouille le ventre : la chaleur fait fondre la neige, mais le froid, il adore. "
                 "Puis une course dans la cuisine : deux boules de neige, une dans l'écharpe la plus épaisse de mamie, une sans ! Voici Chaudoudou et Casse-Cou. Laquelle fond la première ? Devinez ! "
                 "Pendant que les boules fondent, les amis vont sur la colline et essaient une devinette sur le thé qui reste chaud en balade. Le soir, une surprise attend dans la cuisine ! "
                 "Ensuite, ils jouent à la chaleur qui frappe à la porte, et Filya a une devinette sur ce qui s'enroule autour du cou. "
                 "À essayer à la maison : demandez deux glaçons à maman, un sur une soucoupe, l'autre caché dans une moufle sèche. Lequel fond plus tard ? "
                 "Sécurité : sur la colline, on glisse chacun son tour et avec des adultes, on s'écarte après la descente, et on fait sécher les moufles mouillées. "
                 "Des devinettes (qu'est-ce qui endort le cartable ? Les vacances !) et le jeu « Ça fond vite ou lentement ? » : une boule sur le radiateur, une boule dans un gros manteau, un bonhomme quand il gèle et un petit gâteau à côté de Topa. Demain, les vacances commencent ! "
                 "Qui a grignoté le fromage ?\n\n"
                 "Un dessin animé éducatif pour enfants sur la neige, la chaleur et le froid : pourquoi le bonhomme de neige n'a pas froid, comment la chaleur voyage et pourquoi on fait sécher les moufles.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #bonhommedeneige")},
 'ar': {'title': "⛄ رجل الثلج بوشاح؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 76",
        'desc': ("هل يذوب رجل الثلج في وشاح دافئ؟ كرتون للأطفال\n\n"
                 "⛄ رون يدفع رجل الثلج إلى البيت: إنه بردان! احذر يا رون، سيذوب في البيت! وماذا عن الوشاح؟ إنه دافئ! فهل يذوب رجل الثلج في وشاح دافئ؟\n\n"
                 "ثلاث تجارب قبل المساء وينجو رجل الثلج! رون يعانق رجل الثلج فيبلل بطنه: الدفء يذيب الثلج، لكن الصقيع يفرحه. "
                 "ثم سباق في المطبخ: كرتا ثلج، واحدة بوشاح جدتي الأسمك وأخرى بلا وشاح! إنهما دفدوف وشجاع. أيهما تذوب أولا؟ خمنوا! "
                 "وبينما تذوبان يذهب الأصدقاء إلى التلة ويحلون لغزا عن الشاي الذي يبقى ساخنا في النزهة. وفي المساء تنتظرهم مفاجأة في المطبخ! "
                 "ثم يلعبون لعبة الدفء الذي يطرق الباب، ولدى فيليا لغز عن شيء يلتف حول العنق. "
                 "جربوا في البيت: اطلبوا من أمكم مكعبي ثلج، ضعوا واحدا على صحن وأخفوا الآخر في قفاز جاف. أيهما يذوب لاحقا؟ "
                 "السلامة: في التلة نتزلج بالدور ومع الكبار، وبعد النزول نبتعد قليلا، ونجفف القفازات المبللة. "
                 "ألغاز (ما الذي ينيم الحقيبة؟ العطلة!) ولعبة «يذوب بسرعة أم ببطء؟»: كرة ثلج على المدفأة، كرة في معطف سميك، رجل ثلج في الصقيع، وفطيرة بجانب توبا. غدا تبدأ العطلة! "
                 "من قرض الجبن؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الثلج والدفء والبرد: لماذا لا يبرد رجل الثلج في الصقيع، وكيف ينتقل الدفء، ولماذا نجفف القفازات، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #رجل_الثلج")},
 'ja': {'title': "⛄ マフラーの、ゆきだるま？！ | ねこのバルシク | 子供向けアニメ | 第76話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "ゆきだるまは、あったかい、マフラーで、とけちゃう？子供向けアニメ\n\n"
                 "⛄ ロンが、ゆきだるまを、おうちに、おしていきます。「さむそう！」「まって、ロン！おうちだと、とけちゃう！」では、マフラーは？あったかいよね！ゆきだるまは、あったかい、マフラーで、とけちゃうのでしょうか？"
                 "ゆうがたまでに、みっつの、ためしで、ゆきだるまを、たすけます！ロンが、ぎゅっと、だきしめると、おなかが、ぬれちゃいました。あったかいと、ゆきは、とける。でも、さむいのは、だいすき！"
                 "つぎは、だいどころで、きょうそう。ゆきだまが、ふたつ。ひとつは、おばあちゃんの、いちばん、あついマフラー。もうひとつは、マフラーなし。もこもこくんと、ゆうしゃくんです。どっちが、さきに、とける？よそうしてね！"
                 "とけるのを、まつあいだ、みんなは、おかで、あそびます。おでかけでも、さめない、おちゃの、なぞなぞも。よるの、だいどころには、おどろきが、まっています！"
                 "それから、あったかさが、ドアを、とんとんする、あそびと、フィーリャの、くびに、まくものの、なぞなぞ。"
                 "おうちでも、ためしてみてね：ママに、こおりを、ふたつ、もらって、ひとつは、おさらに、もうひとつは、かわいた、てぶくろに、かくします。どっちが、あとで、とける？"
                 "やくそく：おかでは、じゅんばんに、おとなと、いっしょに、すべって、すべったら、よこに、どきます。ぬれた、てぶくろは、かわかします。"
                 "なぞなぞ（ランドセルが、ねむるのは？ふゆやすみ！）と、「はやく、とける？ゆっくり、とける？」ゲーム：ヒーターの、うえの、ゆきだま、あつい、コートの、ゆきだま、さむい、ひの、ゆきだるま、トパの、となりの、パイ。あしたから、ふゆやすみ！"
                 "チーズを、かじったのは、だれ？\n\n"
                 "ゆきと、あったかさと、つめたさを、まなべる、やさしい知育アニメです。ゆきだるまは、なぜ、さむくないのか、あったかさは、どう、つたわるのか、てぶくろは、なぜ、かわかすのかが、わかります。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #ゆきだるま")},
 'tr': {'title': "⛄ ATKILI KARDAN ADAM?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 76",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Kardan adam sıcak atkıyla erir mi? Çocuklar için çizgi film\n\n"
                 "⛄ Ron kardan adamı eve itiyor: “Üşüdü!” “Dur Ron, evde erir!” Peki ya atkı? Atkı sıcak! Kardan adam sıcak atkıyla erir mi?\n\n"
                 "Akşama kadar üç deneme, kardan adam kurtulacak! Ron kardan adama sarılıyor ve karnını ıslatıyor: sıcaklık karı eritir ama soğuk ona keyif verir. "
                 "Sonra mutfakta yarış: iki kartopu, biri babaannenin en kalın atkısında, biri atkısız! Adları Pofuduk ve Yiğit. Hangisi önce erir? Tahmin edin! "
                 "Kartopları erirken arkadaşlar tepeye gidip gezide sıcak kalan çayın bilmecesini çözüyor. Akşam mutfakta bir sürpriz bekliyor! "
                 "Sonra sıcaklığın kapıyı çaldığı oyunu oynuyorlar, Filya da boyna dolanan şey için bir bilmece soruyor. "
                 "Evde deneyin: annenizden iki buz küpü isteyin, birini tabağa koyun, ötekini kuru eldivene saklayın. Hangisi daha geç erir? "
                 "Güvenlik: tepede sırayla ve büyüklerle kayarız, kaydıktan sonra kenara çekiliriz, ıslak eldivenleri kurutur. "
                 "Bilmeceler (çantayı ne uyutur? Tatil!) ve “Hızlı mı erir, yavaş mı?” oyunu: kaloriferin üstünde kartopu, kalın kürklü kartopu, soğukta kardan adam ve Topa yanındaki poğaça. Yarın tatil başlıyor! "
                 "Peyniri kim kemirdi?\n\n"
                 "Kar, sıcaklık ve soğuk hakkında sevimli, eğitici bir çizgi film: kardan adam soğukta neden üşümez, sıcaklık nasıl yol alır, eldivenleri neden kuruturuz.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kardanadam")},
 'id': {'title': "⛄ BONEKA SALJU BERSYAL?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 76",
        'desc': ("Apa boneka salju meleleh pakai syal hangat? Kartun untuk anak\n\n"
                 "⛄ Ron mendorong boneka salju pulang: “Dia kedinginan!” “Stop, Ron! Di rumah dia meleleh!” Lalu syalnya? Syal itu hangat! Apa boneka salju meleleh pakai syal hangat?\n\n"
                 "Tiga percobaan sebelum malam, dan boneka salju selamat! Ron memeluk boneka salju dan membasahi perutnya: hangat melelehkan salju, tapi dingin itu menyenangkan buatnya. "
                 "Lalu balapan di dapur: dua bola salju, satu memakai syal nenek yang paling tebal, satu tanpa syal! Namanya Bungkus dan Berani. Siapa yang meleleh duluan? Ayo tebak! "
                 "Sambil menunggu bola salju meleleh, para sahabat bermain di bukit dan menebak teka-teki tentang téh yang tetap hangat saat jalan-jalan. Malam hari, ada kejutan di dapur! "
                 "Lalu mereka main hangat yang mengetuk pintu, dan Filya punya teka-teki tentang sesuatu yang melingkar di leher. "
                 "Coba di rumah: minta dua es batu pada ibu, taruh satu di piring dan sembunyikan satunya di sarung tangan kering. Mana yang meleleh lebih lama? "
                 "Keselamatan: di bukit kita meluncur bergiliran dan bersama orang dewasa, setelah meluncur kita minggir, dan sarung tangan basah dikeringkan. "
                 "Teka-teki (apa yang membuat tas tidur? Liburan!) dan permainan “Meleleh cepat atau lambat?”: bola salju di atas radiator, bola salju bermantel bulu tebal, boneka salju saat dingin, dan kué di samping Topa. Besok liburan dimulai! "
                 "Siapa yang menggerogoti keju?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang salju, hangat, dan dingin: kenapa boneka salju tidak kedinginan, bagaimana hangat bergerak, dan kenapa sarung tangan dikeringkan.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| первая часть', len(h), h, '| описание', len(v['desc']))
