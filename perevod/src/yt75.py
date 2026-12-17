# Названия и описания серии 75 «Кто свистит на кухне?!» на 10 языках для YouTube (выход 25.12, 03:00). В perevod/<сборка>.json → ключ "yt".
# Русское: «🫖 КТО СВИСТИТ НА КУХНЕ?! Барсик и друзья ловят свистуна | Кот Барсик | Новая серия 75». Первая часть названия (до « | ») — она же на обложке, поэтому без «на кухне» — коротко:
#   WHO'S WHISTLING?! / ¿QUIÉN SILBA?! / QUEM ASSOBIA?! / सीटी किसने बजाई?! / WER PFEIFT DA?! / QUI SIFFLE ICI ?! / من يصفر هنا؟! / ふえを、ふくのは、だれ？！ / ISLIK ÇALAN KİM?! / SIAPA YANG BERSIUL?!
# СЮРПРИЗ НЕ РАСКРЫВАЕМ: ни в названии, ни в описании не сказано, что свистун — чайник (чайник есть только в завязке «Стой, Рон! Чайник горячий!» и в правиле безопасности); в загадке — «Рон думает, что это его бабушка. А вы?».
# Вид — как yt72.py: {язык: {'title', 'desc'}}, дальше в названии — бренд | главный запрос | «серия» N (trTitle в lang_lib.js). Слова — как в tr75.py; последний вопрос — вопрос серии 76 (конец tr75.py).
# Первая строка описания — фраза поиска: вопрос серии + «мультик для детей»; tr и ja — сначала строка lang_lib.js, чтобы trDesc её не задвоил. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Наука и правила — как в репликах: свистит воздух в узкой щёлке, в широкой калитке — нет; из стакана воды почти две ванны пара; чайник, плита и пар горячие — к ним подходят только взрослые; к носику не наклоняемся, сами не трогаем, зовём маму или папу.
# Названия ≤ 100 знаков по len() и в UTF-16, первая часть ≤ 24 знаков (python3 yt75.py печатает длины).
YT = {
 'en': {'title': "🫖 WHO'S WHISTLING?! | Barsik the Cat | Cartoon for Kids | Episode 75",
        'desc': ("Who's whistling in the kitchen? Cartoon for kids\n\n"
                 "🫖 Somebody is whistling in the dark kitchen! “It's a guest!” says Ron, and he runs to pour him some tea. “Stop, Ron! The kettle is hot!” So who's whistling in the kitchen?\n\n"
                 "The whistle catchers look for three clues! A feather checks for wind: the window is closed, so it's not the wind. There's a little flute under the table: blow, and it sings, stop, and it's quiet. So it's air that whistles! "
                 "The birds outside are already asleep, but the fence whistles: the wind is squeezed in a narrow gap. The open gate is wide, and the wind just flies through. "
                 "Try it with Barsik: open your mouth wide and blow — just a warm breeze. Now make your lips round, like a straw, and blow — a whistle! No luck yet? Keep practicing: whistling takes time to learn. "
                 "Filya whistles when he says “sausage”, and Ron's nose whistles in his sleep! But the whistler in the kitchen is somebody else… "
                 "The third clue is a riddle: its nose sticks out, its sides shine bright! Ron thinks it's his grandma. What do you think? "
                 "Then the friends play little drops of water: it gets hot, they jump, turn into steam, and squeeze out through a tiny hole! One glass of water makes almost two bathtubs of steam. And old trains tooted with steam, too! "
                 "Important: the kettle, the stove and the steam are hot! Only grown-ups go near them. We never lean over the spout, and we don't touch anything ourselves — we call Mom or Dad. "
                 "Riddles (A hungry cat on the roof? No, the wind!) and the game “Whistles or doesn't whistle?”: wind in a narrow gap, an open gate, a flute on the shelf, cheese with holes (Ron gets it wrong and has to puff!) and Ron's nose at night. "
                 "Will a snowman melt in a warm scarf?\n\n"
                 "A kind educational cartoon for kids about whistling: why the wind whistles in a gap, how to whistle with your lips, and why we keep away from hot things in the kitchen.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #whistle #learningforkids")},
 'es': {'title': "🫖 ¿QUIÉN SILBA?! | Barsik el Gato | Dibujos animados para niños | Episodio 75",
        'desc': ("¿Quién silba en la cocina? Dibujos animados para niños\n\n"
                 "🫖 ¡Alguien silba en la cocina a oscuras! «¡Es una visita!», dice Ron, y corre a servirle un té. «¡Alto, Ron! ¡La tetera quema!» Entonces, ¿quién silba en la cocina?\n\n"
                 "¡Los cazadores de silbidos buscan tres pistas! Una plumita revisa si hay viento: la ventana está cerrada, así que no es el viento. Debajo de la mesa hay una flautita: si soplas, canta, y si no soplas, calla. ¡Lo que silba es el aire! "
                 "Afuera los pajaritos ya duermen, pero silba la cerca: el viento está apretado en una rendija angosta. El portón abierto es ancho, y el viento pasa sin silbar. "
                 "Pruébenlo con Barsik: abran la boca bien grande y soplen, ¡solo sale un airecito tibio! Ahora, labios de trompita, y a soplar: ¡un silbido! ¿No sale? Sigan practicando: a silbar se aprende de a poco. "
                 "Filya silba al decir «salsa», ¡y a Ron le silba la nariz cuando duerme! Pero el silbador de la cocina es otro… "
                 "La tercera pista es una adivinanza: ¡nariz larga, brillante panza! Ron cree que es su abuelita. ¿Y ustedes? "
                 "Después los amigos juegan a ser gotitas de agua: hace calor, saltan, se vuelven vapor ¡y salen por un agujerito! Un vaso de agua da casi dos tinas de vapor. ¡Y los trenes antiguos también silbaban con vapor! "
                 "Importante: ¡la tetera, la estufa y el vapor queman! Solo los adultos se acercan. No nos acercamos al pico ni tocamos nada: llamamos a mamá o a papá. "
                 "Adivinanzas (¿un gato con hambre en el tejado? ¡No, el viento!) y el juego «¿Silba o no silba?»: viento en una rendija, un portón abierto, una flauta en el estante, queso con agujeros (¡Ron se equivoca y tiene que resoplar!) y la nariz de Ron de noche. "
                 "¿Se derrite un muñeco de nieve con bufanda?\n\n"
                 "Dibujos animados educativos para niños sobre los silbidos: por qué silba el viento en una rendija, cómo silbar con los labios y por qué no nos acercamos a lo caliente en la cocina.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #silbido #niños")},
 'pt': {'title': "🫖 QUEM ASSOBIA?! | Barsik o Gato | Desenho animado infantil | Episódio 75",
        'desc': ("Quem assobia na cozinha? Desenho animado para crianças\n\n"
                 "🫖 Alguém assobia na cozinha escura! “É visita!”, diz o Ron, e corre para servir um chá. “Para, Ron! A chaleira queima!” Então quem assobia na cozinha?\n\n"
                 "Os caçadores de assobio procuram três pistas! Uma peninha mostra se tem vento: a janela está fechada, então não é o vento. Debaixo da mesa tem uma flautinha: soprou, ela canta; parou, ela cala. Quem assobia é o ar! "
                 "Lá fora os passarinhos já dormem, mas a cerca assobia: o vento fica apertado numa fresta fininha. O portão aberto é largo, e o vento passa sem assobiar. "
                 "Tentem com o Barsik: abram bem a boca e soprem — só um ventinho morno. Agora façam biquinho e soprem — um assobio! Não saiu? Treinem mais: assobiar leva tempo. "
                 "O Filya assobia quando fala “salsicha”, e o nariz do Ron assobia dormindo! Mas o assobiador da cozinha é outro… "
                 "A terceira pista é uma adivinha: nariz comprido, barriga brilhante! O Ron acha que é a vovó dele. E vocês? "
                 "Depois os amigos brincam de gotinhas de água: fica quente, eles pulam, viram vapor e saem por um buraquinho! Um copo de água dá quase duas banheiras de vapor. E os trens antigos também apitavam a vapor! "
                 "Importante: a chaleira, o fogão e o vapor são quentes! Só os adultos chegam perto. A gente fica longe do bico e não mexe em nada: chama a mamãe ou o papai. "
                 "Adivinhas (um gato com fome no telhado? Não, o vento!) e o jogo “Assobia ou não assobia?”: vento na fresta, um portão aberto, uma flauta na prateleira, queijo com furinhos (o Ron erra e tem que bufar!) e o nariz do Ron de noite. "
                 "Boneco de neve derrete de cachecol?\n\n"
                 "Desenho educativo para crianças sobre o assobio: por que o vento assobia na fresta, como assobiar com a boca e por que a gente fica longe do que é quente na cozinha.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #assobio")},
 'hi': {'title': "🫖 सीटी किसने बजाई?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 75",
        'desc': ("रसोई में सीटी कौन बजा रहा है? बच्चों का कार्टून\n\n"
                 "🫖 अँधेरी रसोई में कोई सीटी बजा रहा है! “ये मेहमान है!” रॉन कहता है और उसे चाय पिलाने दौड़ता है। “रुको, रॉन! केतली गरम है!” तो रसोई में सीटी कौन बजा रहा है?\n\n"
                 "सीटी के शिकारी तीन सुराग ढूँढते हैं! पंख बताता है कि हवा नहीं है: खिड़की बंद है। मेज़ के नीचे बाँसुरी मिली: फूँको, तो बजती है, न फूँको, तो चुप। यानी सीटी हवा से बजती है! "
                 "बाहर चिड़ियाँ सो चुकी हैं, पर बाड़ सीटी बजाती है: पतली दरार में हवा को जगह कम पड़ती है। खुला फाटक चौड़ा है, वहाँ से हवा चुपचाप निकल जाती है। "
                 "बार्सिक के साथ करके देखो: मुँह बड़ा-सा खोलो और फूँको — बस गरम हवा। अब होंठ गोल करो और फूँको — सीटी! नहीं बजी? अभ्यास करो: सीटी सीखने में समय लगता है। "
                 "फ़िल्या “समोसा” बोलता है, तो सीटी बजती है, और सोते हुए रॉन की नाक भी सीटी बजाती है! पर रसोई वाला कोई और है… "
                 "तीसरा सुराग एक पहेली है: नाक निकाले, पेट चमकाए! रॉन को लगता है, ये उसकी दादी हैं। और तुम्हें? "
                 "फिर दोस्त पानी की बूँदें बनकर खेलते हैं: गरमी होती है, वो कूदते हैं, भाप बनते हैं और छोटे छेद से बाहर निकलते हैं! एक गिलास पानी से लगभग दो टब भाप बनती है। और पुराने रेल इंजन भी भाप से सीटी बजाते थे! "
                 "ज़रूरी बात: केतली, चूल्हा और भाप गरम होते हैं! उनके पास सिर्फ़ बड़े जाते हैं। टोंटी पर नहीं झुकते और ख़ुद कुछ नहीं छूते — मम्मी या पापा को बुलाते हैं। "
                 "पहेलियाँ (छत पर भूखी बिल्ली? नहीं, हवा!) और खेल “सीटी बजेगी या नहीं?”: पतली दरार में हवा, खुला फाटक, अलमारी में बाँसुरी, छेद वाला चीज़ (रॉन ग़लती करता है और भाप छोड़ता है!) और रात को रॉन की नाक। "
                 "क्या गरम मफ़लर में स्नोमैन पिघल जाएगा?\n\n"
                 "सीटी के बारे में बच्चों का प्यारा शैक्षिक कार्टून: दरार में हवा सीटी क्यों बजाती है, होंठों से सीटी कैसे बजाते हैं, और रसोई में गरम चीज़ों से दूर क्यों रहते हैं।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सीटी")},
 'de': {'title': "🫖 WER PFEIFT DA?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 75",
        'desc': ("Wer pfeift in der Küche? Zeichentrick für Kinder\n\n"
                 "🫖 In der dunklen Küche pfeift jemand! „Das ist ein Gast!“, sagt Ron und will ihm gleich Tee eingießen. „Halt, Ron! Der Teekessel ist heiß!“ Wer pfeift denn da in der Küche?\n\n"
                 "Die Pfiffjäger suchen drei Spuren! Eine Feder prüft, ob Wind da ist: Das Fenster ist zu, also ist es nicht der Wind. Unterm Tisch liegt eine Flöte: Pustet man, singt sie, pustet man nicht, schweigt sie. Die Luft pfeift also! "
                 "Draußen schlafen die Vögel schon, aber der Zaun pfeift: In dem schmalen Spalt ist es dem Wind zu eng. Das offene Tor ist breit, da fliegt der Wind einfach durch. "
                 "Probiert es mit Barsik: Macht den Mund ganz weit auf und pustet – nur ein warmes Lüftchen. Jetzt die Lippen spitz und pusten – ein Pfiff! Klappt's noch nicht? Übt weiter: Pfeifen lernt man nicht so schnell. "
                 "Filya pfeift, wenn er „Reißverschluss“ sagt, und Rons Nase pfeift im Schlaf! Aber der Pfeifer in der Küche ist ein anderer … "
                 "Die dritte Spur ist ein Rätsel: die Nase lang, der Bauch, der blinkt! Ron denkt, das ist seine Oma. Und ihr? "
                 "Dann spielen die Freunde Wassertröpfchen: Es wird heiß, sie hüpfen, werden zu Dampf und drängen durch ein kleines Loch! Aus einem Glas Wasser werden fast zwei Badewannen Dampf. Und alte Loks haben auch mit Dampf gepfiffen! "
                 "Wichtig: Teekessel, Herd und Dampf sind heiß! Da gehen nur Erwachsene hin. Wir beugen uns nicht drüber und fassen nichts selbst an – wir rufen Mama oder Papa. "
                 "Rätsel (ein hungriger Kater auf dem Dach? Nein, der Wind!) und das Spiel „Pfeift es oder nicht?“: Wind im schmalen Spalt, ein offenes Gartentor, eine Flöte im Regal, Käse mit Löchern (Ron irrt sich und muss schnaufen!) und Rons Nase in der Nacht. "
                 "Schmilzt ein Schneemann im warmen Schal?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über das Pfeifen: warum der Wind im Spalt pfeift, wie man mit den Lippen pfeift und warum wir in der Küche von Heißem wegbleiben.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #pfeifen")},
 'fr': {'title': "🫖 QUI SIFFLE ICI ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 75",
        'desc': ("Qui siffle dans la cuisine ? Dessin animé pour enfants\n\n"
                 "🫖 Quelqu'un siffle dans la cuisine toute noire ! « C'est un invité ! » dit Ron, et il court lui servir du thé. « Ron, arrête ! La bouilloire est brûlante ! » Alors, qui siffle dans la cuisine ?\n\n"
                 "Les chasseurs de siffleurs cherchent trois indices ! Une plume vérifie s'il y a du vent : la fenêtre est fermée, ce n'est donc pas le vent. Sous la table, il y a une petite flûte : on souffle, elle chante ; on arrête, elle se tait. C'est l'air qui siffle ! "
                 "Dehors, les oiseaux dorment déjà, mais la barrière siffle : le vent est serré dans une fente étroite. Le portail ouvert est large, et le vent passe sans siffler. "
                 "Essayez avec Barsik : ouvrez la bouche en grand et soufflez… juste un petit vent chaud. Maintenant, les lèvres en rond, et soufflez… ça siffle ! Pas encore ? Entraînez-vous : siffler, ça s'apprend doucement. "
                 "Filya siffle quand il dit « saucisse », et le nez de Ron siffle quand il dort ! Mais le siffleur de la cuisine, c'est quelqu'un d'autre… "
                 "Le troisième indice est une devinette : nez qui pointe, ventre brillant ! Ron croit que c'est sa mamie. Et vous ? "
                 "Puis les amis jouent aux gouttes d'eau : il fait chaud, ils sautent, deviennent de la vapeur et filent par un petit trou ! Un verre d'eau fait presque deux baignoires de vapeur. Et les vieux trains sifflaient aussi avec de la vapeur ! "
                 "Important : la bouilloire, la cuisinière et la vapeur brûlent ! Seuls les adultes s'en approchent. On ne se penche pas dessus et on ne touche à rien : on appelle maman ou papa. "
                 "Des devinettes (un chat affamé sur le toit ? Non, le vent !) et le jeu « Ça siffle, ou pas ? » : le vent dans une fente, un portail ouvert, une flûte sur l'étagère, le fromage à trous (Ron se trompe et doit souffler !) et le nez de Ron, la nuit. "
                 "Un bonhomme de neige fond-il avec une écharpe ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les sifflements : pourquoi le vent siffle dans une fente, comment siffler avec les lèvres, et pourquoi on reste loin de ce qui brûle dans la cuisine.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #siffler")},
 'ar': {'title': "🫖 من يصفر هنا؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 75",
        'desc': ("من يصفر في المطبخ؟ كرتون للأطفال\n\n"
                 "🫖 أحد ما يصفر في المطبخ المظلم! يقول رون: هذا ضيف! ويركض ليصب له الشاي. احذر يا رون، الغلاية ساخنة! فمن يصفر في المطبخ؟\n\n"
                 "صيادو الصفير يبحثون عن ثلاثة أدلة! الريشة تكشف هل توجد ريح: النافذة مغلقة، إذن ليست الريح. وتحت الطاولة مزمار: إن نفخت غنى، وإلا سكت. إذن الهواء هو الذي يصفر! "
                 "في الخارج العصافير نائمة، لكن السياج يصفر: الريح محشورة في شق ضيق. أما البوابة المفتوحة فواسعة، تمر منها الريح بسهولة. "
                 "جربوا مع بارسيك: افتحوا أفواهكم كثيرا وانفخوا، فيخرج هواء دافئ فقط. والآن ضموا شفاهكم وانفخوا، فتسمعون الصفير! لم تنجحوا بعد؟ تدربوا، فالتصفير يحتاج إلى وقت. "
                 "فيليا يصفر حين يقول «سمسم»، وأنف رون يصفر وهو نائم! لكن صاحب الصفير في المطبخ شخص آخر… "
                 "الدليل الثالث لغز: أنف طويل وبطن براق! يظن رون أنها جدته. وأنتم؟ "
                 "ثم يلعب الأصدقاء لعبة قطرات الماء: يشتد الحر، فيقفزون ويصيرون بخارا ويخرجون من ثقب صغير! كوب ماء يملأ بالبخار حوضي استحمام تقريبا. والقطار القديم أيضا كان يصفر بالبخار! "
                 "مهم: الغلاية والموقد والبخار ساخنة! يقترب منها الكبار فقط. لا نقترب من فوهة الغلاية ولا نلمس شيئا، بل ننادي ماما أو بابا. "
                 "ألغاز (قط جائع على السطح؟ لا، الريح!)، ولعبة «يصفر أم لا؟»: ريح في شق ضيق، بوابة مفتوحة، مزمار على الرف، جبن فيه ثقوب (رون يخطئ فينفخ!)، وأنف رون ليلا. "
                 "وهل يذوب رجل الثلج في وشاح دافئ؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الصفير: لماذا تصفر الريح في الشق، وكيف نصفر بالشفتين، ولماذا نبتعد عن الأشياء الساخنة في المطبخ، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الصفير")},
 'ja': {'title': "🫖 ふえを、ふくのは、だれ？！ | ねこのバルシク | 子供向けアニメ | 第75話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "だいどころで、ふえを、ふくのは、だれ？子供向けアニメ\n\n"
                 "🫖 くらい、だいどころで、だれかが、ふえを、ふいています！「おきゃくさんだ！」ロンは、おちゃを、いれに、はしります。「まって、ロン！やかんは、あついよ！」では、ふえを、ふくのは、だれでしょう？"
                 "ふえふきハンターが、てがかりを、みっつ、さがします！はねで、たしかめると、まどは、しまっていて、かぜは、ありません。つくえの、したには、たてぶえ。ふくと、うたって、ふかないと、だまります。なっているのは、くうきです！"
                 "おそとの、ことりは、もう、ねています。でも、フェンスが、なっています。せまい、すきまで、かぜが、ぎゅうぎゅうなのです。あいている、もんは、ひろいので、かぜは、すーっと、とおります。"
                 "バルシクと、やってみよう：おくちを、おおきく、あけて、ふーっ。あったかい、かぜだけ。こんどは、くちびるを、すぼめて、ふーっ。くちぶえが、なるよ！ならなくても、だいじょうぶ。ゆっくり、おぼえようね。"
                 "フィーリャは、「ソーセージ」というと、ふえが、なります。ねている、ロンの、はなも、なっています！でも、だいどころの、ふえふきさんは、べつの、だれか…"
                 "みっつめの、てがかりは、なぞなぞ：はなが、ながくて、おなかは、ぴかぴか。ロンは、「おばあちゃんだ！」みんなは、どう思う？"
                 "それから、みんなで、しずくごっこ。あつくなって、はねて、ゆげに、なって、ちいさな、あなから、とびだします！コップいっぱいの、おみずで、おふろ、ふたつぶん、くらいの、ゆげが、できるんですよ。むかしの、きしゃの、ふえも、ゆげで、なりました！"
                 "たいせつな、こと：やかんも、コンロも、ゆげも、あつい！ちかづいて、いいのは、おとなだけ。かおを、ちかづけないで、じぶんで、さわらないで、ママか、パパを、よぼうね。"
                 "なぞなぞ（やねの、うえの、はらぺこねこ？いいえ、かぜ！）と、「なる？ならない？」ゲーム。せまい、すきまの、かぜ、あいている、もん、たなの、たてぶえ、あなの、あいた、チーズ（ロンは、まちがえちゃった！）、よるの、ロンの、はな。"
                 "では、ゆきだるまは、あったかい、マフラーで、とけちゃうのでしょうか？\n\n"
                 "かぜは、どうして、すきまで、なるのか、くちぶえは、どうやって、ふくのか、だいどころの、あついものに、どうして、ちかづかないのかを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #くちぶえ")},
 'tr': {'title': "🫖 ISLIK ÇALAN KİM?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 75",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Mutfakta kim ıslık çalıyor? Çocuklar için çizgi film\n\n"
                 "🫖 Karanlık mutfakta biri ıslık çalıyor! “Bu bir konuk!” diyor Ron ve ona çay koymaya koşuyor. “Dur Ron, çaydanlık çok sıcak!” Peki mutfakta kim ıslık çalıyor?\n\n"
                 "Islık avcıları üç ipucu arıyor! Tüy, rüzgâr var mı diye bakıyor: pencere kapalı, demek rüzgâr değil. Masanın altında bir flüt var: üfleyince ötüyor, üflemeyince susuyor. Demek ıslık çalan hava! "
                 "Dışarıda kuşlar çoktan uyumuş, ama çit ıslık çalıyor: rüzgâr dar aralıkta sıkışıyor. Açık bahçe kapısı ise geniş, rüzgâr geçip gidiyor. "
                 "Barsik'le deneyin: ağzınızı kocaman açıp üfleyin, sadece ılık rüzgâr çıkar. Şimdi dudakları büzüp üfleyin: ıslık! Olmadı mı? Çalışmaya devam, ıslık yavaş yavaş öğrenilir. "
                 "Filya “sosis” deyince ıslık çalıyor, Ron'un burnu da uyurken ıslık çalıyor! Ama mutfaktaki ıslıkçı başka biri… "
                 "Üçüncü ipucu bir bilmece: burnu uzun, göbeği parlak! Ron bunun ninesi olduğunu sanıyor. Ya siz? "
                 "Sonra arkadaşlar su damlası oluyor: hava ısınıyor, zıplıyorlar, buhara dönüşüp küçük bir delikten fırlıyorlar! Bir bardak sudan neredeyse iki küvet buhar çıkar. Eski trenler de buharla öterdi! "
                 "Önemli: çaydanlık, ocak ve buhar sıcaktır! Yanlarına sadece büyükler gider. Çaydanlığın ağzına eğilmeyiz, hiçbir şeye kendimiz dokunmayız, annemizi ya da babamızı çağırırız. "
                 "Bilmeceler (damdaki aç kedi mi? Hayır, rüzgâr!) ve “Islık çalar mı, çalmaz mı?” oyunu: dar aralıkta rüzgâr, açık bahçe kapısı, raftaki flüt, delikli peynir (Ron yanılıyor ve üflüyor!) ve geceleyin Ron'un burnu. "
                 "Peki kardan adam sıcak atkıyla erir mi?\n\n"
                 "Islık hakkında sevimli, eğitici bir çizgi film: rüzgâr aralıkta neden ıslık çalar, dudakla nasıl ıslık çalınır, mutfakta sıcak şeylerden neden uzak dururuz.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #ıslık")},
 'id': {'title': "🫖 SIAPA YANG BERSIUL?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 75",
        'desc': ("Siapa yang bersiul di dapur? Kartun untuk anak\n\n"
                 "🫖 Ada yang bersiul di dapur yang gelap! “Itu tamu!” kata Ron, lalu berlari mau menuangkan teh. “Stop, Ron! Tekonya panas!” Jadi, siapa yang bersiul di dapur?\n\n"
                 "Para pemburu siulan mencari tiga petunjuk! Bulu dipakai untuk mengecek angin: jendelanya tertutup, jadi bukan angin. Di bawah meja ada suling: ditiup, bunyi; tidak ditiup, diam. Berarti yang bersiul itu udara! "
                 "Di luar, burung sudah tidur, tapi pagarnya bersiul: angin kesempitan di celah sempit. Pintu pagar yang terbuka itu lebar, jadi angin lewat begitu saja. "
                 "Coba bersama Barsik: buka mulut lebar-lebar, lalu tiup — cuma angin hangat. Sekarang bibirnya monyong, lalu tiup — bersiul! Belum bisa? Latihan terus, belajar bersiul itu lama. "
                 "Filya bersiul waktu bilang “sosis”, dan hidung Ron bersiul waktu tidur! Tapi tukang siul di dapur itu yang lain… "
                 "Petunjuk ketiga adalah teka-teki: hidungnya panjang, perut mengkilap! Ron mengira itu neneknya. Kalau kalian? "
                 "Lalu mereka bermain jadi tetes air: makin panas, mereka melompat, jadi uap, dan menerobos lubang kecil! Segelas air jadi hampir dua bak mandi uap. Kereta kuno juga berbunyi pakai uap! "
                 "Penting: teko, kompor, dan uap itu panas! Cuma orang dewasa yang boleh mendekat. Jangan dekat-dekat ujung teko dan jangan pegang apa-apa sendiri — panggil ibu atau ayah. "
                 "Teka-teki (kucing lapar di atap? Bukan, angin!) dan permainan “Bersiul atau tidak?”: angin di celah sempit, pintu pagar terbuka, suling di rak, keju berlubang (Ron salah dan harus mendesis!), dan hidung Ron malam-malam. "
                 "Apa boneka salju meleleh pakai syal hangat?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang siulan: kenapa angin bersiul di celah, bagaimana bersiul dengan bibir, dan kenapa kita menjauh dari yang panas di dapur.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| первая часть', len(h), h, '| описание', len(v['desc']))
