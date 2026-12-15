# Названия и описания серии 69 «Почему шарик улетает вверх?!» на 10 языках для YouTube (15.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское (схема из заметки 12.12 «названия и запас»): «🎈 ШАРИК УБЕГАЕТ?! Почему шарик улетает вверх | Кот Барсик | Новая серия 69».
#   В названиях на языках — картинка-удивление «ШАРИК УБЕГАЕТ?!» на языке, дальше как в yt68.py (бренд | главный запрос | «серия» N), как делает trTitle (lang_lib.js):
#   RUNAWAY BALLOON?! / ¿EL GLOBO SE ESCAPA?! / O BALÃO FUGIU?! / गुब्बारा भाग गया?! / DER BALLON HAUT AB?! / LE BALLON S'ENFUIT ?! / البالون يهرب؟! / ふうせんが、にげる？！ / BALON KAÇIYOR?! / BALONNYA KABUR?!
#   (ja — «？！», ar — «؟!», fr — пробел перед «?!», es — «¿…?!»; tr — заглавная от «ı» — «I» без точки: kaçıyor → KAÇIYOR.)
# Вид — как yt68.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос серии — как «Новый вопрос (конец серии)» в tr68.py и вопрос в tr69.py, в первом абзаце описания (ja — …いくのでしょう？).
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил. ja: первая строка — 子供向けアニメ：…（日本語）。
# id: без строки о голосе и без хэштегов (их добавит trDesc), без «é». ar — без строки 🐱. Пятый хэштег — тема серии (шарик).
# Слова — как в tr69.py. Наука — как в репликах: в синем обычный воздух, и резинка немножко весит — он падает; в красном гелий, намного легче воздуха, и воздух выталкивает шарик вверх, как вода мячик;
#   гелий понемногу уходит через крошечные дырочки — шарик худеет и опускается.
# Безопасность — как в репликах: газ из шарика не вдыхаем; кусочки в рот не берём (можно подавиться), зовём взрослых; на улице не отпускаем — вредно птицам и зверятам; летать на шариках опасно.
# Последний вопрос — название 70-й: Why do we yawn? / ¿Por qué bostezamos? / Por que a gente boceja? / हमें जम्हाई क्यों आती है? / Warum gähnen wir? / Pourquoi on bâille ? / لماذا نتثاءب؟ /
#   どうして、あくびが、でるの？ (в описании — …でるのでしょう？) / Neden esneriz? / Kenapa kita menguap?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt69.py печатает обе длины).
YT = {
 'en': {'title': "🎈 RUNAWAY BALLOON?! | Barsik the Cat | Cartoon for Kids | Episode 69",
        'desc': ("🎈 Morning in the yard. Topa takes his red balloon, and it pulls up, up to the sky! Why does a balloon fly up?\n\n"
                 "Three guesses: there's a mosquito inside, flapping its wings (Ron), all balloons can fly (Topa), there's something very, very light inside (Filya). "
                 "Filya listens with both ears: nobody's buzzing! And a tiny mosquito couldn't pull a balloon anyway. "
                 "Ron blows up a blue balloon with his mouth — even his cheeks are tired! The experiment: they let go one at a time. The blue one falls to the floor, and the red one flies right to the ceiling! So not all balloons fly. "
                 "In the kitchen, Pik explains: the blue balloon has ordinary air inside, and the red one was filled with helium at the store. Uncle Helium? No, Ron! Helium is a gas. You can't see it, and it's much lighter than air. "
                 "The experiment with a bowl of water: Filya pushes a little boat under the water, and it pops up again! The water pushes it up, like a ball in the bath. And all around us is a whole sea — a sea of air. The air pushes the light helium balloon up! Filya guessed right! Try it in the bath with your mom: hide a ball under the water and let go. "
                 "Ron wants to fly with the balloon — and falls! To lift Ron, you'd need hundreds of balloons, and flying on balloons is dangerous. "
                 "Safety: outside, we don't let go of balloons. High in the sky they pop, and birds and animals can mistake the pieces for food and get sick. We never put balloon pieces in our mouth — you can choke on them. If a balloon pops, we call the grown-ups. And we never breathe in gas from a balloon! "
                 "Why is the balloon down on the floor the next day? The rubber has tiny, tiny holes, and the helium slowly sneaks out. "
                 "Riddles and the game “Will it fly or not?”: a helium balloon, a balloon Ron blew up, a pebble, a big balloon with a basket, a pillow from the sofa — and Ron with one balloon! "
                 "In the evening, Ron yawns, then Topa, then Filya… "
                 "Why do we yawn?\n\n"
                 "A kind educational cartoon for kids about balloons, helium and air, why some balloons fly and others fall, and balloon safety.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #balloon #learningforkids")},
 'es': {'title': "🎈 ¿EL GLOBO SE ESCAPA?! | Barsik el Gato | Dibujos animados para niños | Episodio 69",
        'desc': ("🎈 De mañana, en el patio. Topa toma su globo rojo, ¡y el globo tira hacia el cielo! ¿Por qué el globo vuela hacia arriba?\n\n"
                 "Tres ideas: adentro hay un mosquito que mueve las alitas (Ron), todos los globos vuelan (Topa), adentro hay algo livianito (Filya). "
                 "Filya escucha con las dos orejitas: ¡nadie zumba! Y un mosquito chiquitito no puede con un globo. "
                 "Ron infla un globo azul con la boca: ¡hasta se le cansan los cachetes! El experimento: los sueltan por turnos. ¡El azul se cae al piso, y el rojo vuela hasta el techo! Entonces no todos los globos vuelan. "
                 "En la cocina, Pik explica: el globo azul tiene aire común, y el rojo lo inflaron en la tienda con helio. ¿El tío Helio? ¡No, Ron! El helio es un gas. No se ve, y es mucho más liviano que el aire. "
                 "El experimento con un tazón de agua: Filya empuja un barquito bajo el agua, ¡y otra vez sube! El agua lo empuja hacia arriba, como a la pelota en la bañera. Y a nosotros nos rodea todo un mar… ¡de aire! El aire empuja hacia arriba el globo con helio, porque es liviano. ¡Filya adivinó! Pruébalo con mamá en la bañera: esconde una pelota bajo el agua y suéltala. "
                 "Ron quiere volar con el globo… ¡y se cae! Para levantar a Ron hacen falta cientos de globos, y volar con globos es peligroso. "
                 "Seguridad: afuera no soltamos los globos. Muy alto se revientan, y los pajaritos y animalitos creen que los pedacitos son comida y se enferman. Los pedacitos de globo no van a la boca: te puedes atragantar. Si un globo se revienta, llamamos a los adultos. ¡Y el gas del globo no se respira nunca! "
                 "¿Por qué al otro día el globo está en el piso? La goma tiene agujeritos chiquititos, y el helio se escapa despacito. "
                 "Adivinanzas y el juego «¿Vuela o no vuela?»: un globo con helio, un globo que infló Ron, una piedrita, un globo enorme con canasta, un cojín del sofá… ¡y Ron con un solo globo! "
                 "De noche bosteza Ron, después Topa, después Filya… "
                 "¿Por qué bostezamos?\n\n"
                 "Dibujos animados educativos para niños sobre los globos, el helio y el aire, por qué unos globos vuelan y otros se caen, y la seguridad con los globos.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #globo #niños")},
 'pt': {'title': "🎈 O BALÃO FUGIU?! | Barsik o Gato | Desenho animado infantil | Episódio 69",
        'desc': ("🎈 De manhã, no quintal. O Topa pega o seu balão vermelho, e ele puxa para o céu! Por que o balão voa para cima?\n\n"
                 "Três palpites: tem um mosquitinho dentro, batendo as asinhas (Ron), todo balão sabe voar (Topa), tem alguma coisa bem levinha dentro (Filya). "
                 "O Filya escuta com as duas orelhinhas: ninguém zumbe! E um mosquito pequenininho não puxa um balão. "
                 "O Ron enche um balão azul com a boca — até as bochechas cansam! A experiência: eles soltam um de cada vez. O azul cai no chão, e o vermelho sobe até o teto! Então nem todo balão voa. "
                 "Na cozinha, o Pik explica: o balão azul tem ar comum, e o vermelho foi enchido na loja com hélio. O tio Hélio? Não, Ron! Hélio é um gás. Não dá para ver, e ele é muito mais leve que o ar. "
                 "A experiência com uma tigela de água: o Filya empurra um barquinho para dentro da água, e ele sobe de novo! A água empurra o barquinho para cima, que nem a bola na banheira. E em volta da gente tem um mar — um mar de ar! O ar empurra para cima o balão com hélio, porque ele é leve. O Filya acertou! Tente com a mamãe na banheira: esconda a bola dentro da água e solte. "
                 "O Ron quer voar com o balão — e cai! Para levantar o Ron, precisa de centenas de balões, e voar com balões é perigoso. "
                 "Segurança: na rua a gente não solta balão. Lá no alto ele estoura, e os passarinhos e bichinhos pensam que os pedacinhos são comida e ficam doentes. Pedacinho de balão não vai na boca: a gente pode engasgar. Se o balão estoura, chamamos os adultos. E o gás do balão a gente nunca respira! "
                 "Por que no outro dia o balão está no chão? A borracha tem furinhos bem pequenininhos, e o hélio foge devagarinho. "
                 "Adivinhas e o jogo “Voa ou não voa?”: um balão com hélio, um balão que o Ron encheu, uma pedrinha, um balão grandão com cesto, uma almofada do sofá — e o Ron com um balão só! "
                 "À noite, o Ron boceja, depois o Topa, depois o Filya… "
                 "Por que a gente boceja?\n\n"
                 "Desenho educativo para crianças sobre os balões, o hélio e o ar, por que uns balões voam e outros caem, e segurança com balões.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #balão")},
 'hi': {'title': "🎈 गुब्बारा भाग गया?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 69",
        'desc': ("🎈 सुबह आँगन में टोपा अपना लाल गुब्बारा लेता है — और गुब्बारा आसमान की ओर खिंचता है! गुब्बारा ऊपर क्यों उड़ जाता है?\n\n"
                 "तीन अंदाज़े: अंदर मच्छर बैठा है और पंख फड़फड़ाता है (रॉन), सारे गुब्बारे उड़ सकते हैं (टोपा), अंदर कुछ बहुत-बहुत हल्का है (फ़िल्या)। "
                 "फ़िल्या दोनों कानों से सुनता है: कोई नहीं भिनभिनाता! और छोटा-सा मच्छर गुब्बारा नहीं खींच सकता। "
                 "रॉन मुँह से नीला गुब्बारा फुलाता है — गाल भी थक गए! प्रयोग: गुब्बारे बारी-बारी से छोड़ते हैं। नीला फ़र्श पर गिर जाता है, और लाल सीधा छत तक उड़ जाता है! यानी सारे गुब्बारे नहीं उड़ते। "
                 "रसोई में पिक समझाता है: नीले गुब्बारे में आम हवा है, और लाल वाले में दुकान में हीलियम भरी गई। हीलियम चाचा? नहीं, रॉन! हीलियम एक गैस है। वो दिखती नहीं और हवा से बहुत हल्की है। "
                 "पानी के कटोरे वाला प्रयोग: फ़िल्या नाव को पानी के अंदर दबाता है, और वो फिर ऊपर आ जाती है! पानी उसे ऊपर धकेलता है, जैसे नहाते समय गेंद को। और हमारे चारों ओर पूरा समुद्र है — हवा का समुद्र! हवा हल्के हीलियम वाले गुब्बारे को ऊपर धकेलती है। फ़िल्या सही था! मम्मी के साथ नहाते समय करके देखो: गेंद को पानी में छिपाओ और छोड़ दो। "
                 "रॉन गुब्बारे से उड़ना चाहता है — और गिर जाता है! रॉन को उठाने के लिए कई सौ गुब्बारे चाहिए, और गुब्बारों से उड़ना ख़तरनाक है। "
                 "सुरक्षा: बाहर गुब्बारे नहीं छोड़ते। बहुत ऊपर जाकर वो फट जाते हैं, और चिड़ियाँ और जानवर टुकड़ों को खाना समझकर बीमार पड़ जाते हैं। गुब्बारे के टुकड़े मुँह में नहीं डालते — वो गले में अटक सकते हैं। गुब्बारा फटे, तो बड़ों को बुलाते हैं। और गुब्बारे की गैस कभी साँस में नहीं लेते! "
                 "अगले दिन गुब्बारा फ़र्श पर क्यों पड़ा होता है? रबर में बहुत-बहुत छोटे छेद होते हैं, और उनसे हीलियम धीरे-धीरे निकल जाती है। "
                 "पहेलियाँ और खेल “उड़ेगा या नहीं उड़ेगा?”: हीलियम का गुब्बारा, रॉन का फुलाया गुब्बारा, रास्ते का छोटा पत्थर, टोकरी वाला बड़ा गुब्बारा, सोफ़े का तकिया — और एक गुब्बारे के साथ रॉन! "
                 "शाम को रॉन जम्हाई लेता है, फिर टोपा, फिर फ़िल्या… "
                 "हमें जम्हाई क्यों आती है?\n\n"
                 "गुब्बारों, हीलियम और हवा के बारे में, कुछ गुब्बारे क्यों उड़ते हैं और कुछ क्यों गिरते हैं, और गुब्बारों से सुरक्षा के बारे में — बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #गुब्बारा")},
 'de': {'title': "🎈 DER BALLON HAUT AB?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 69",
        'desc': ("🎈 Morgens im Hof. Topa nimmt seinen roten Luftballon – und der zieht nach oben in den Himmel! Warum fliegt der Luftballon nach oben?\n\n"
                 "Drei Ideen: Da sitzt eine Mücke drin und schlägt mit den Flügeln (Ron), alle Luftballons können fliegen (Topa), da ist was ganz, ganz Leichtes drin (Filya). "
                 "Filya lauscht mit beiden Ohren: Da summt keiner! Und eine winzige Mücke zieht keinen Ballon hoch. "
                 "Ron pustet mit dem Mund einen blauen Ballon auf – sogar seine Backen sind müde! Der Versuch: Sie lassen die Ballons nacheinander los. Der blaue fällt runter, und der rote fliegt bis an die Decke! Also fliegen nicht alle Luftballons. "
                 "In der Küche erklärt Pik: Im blauen Ballon ist normale Luft, und der rote wurde im Laden mit Helium gefüllt. Onkel Helium? Nein, Ron! Helium ist ein Gas. Man sieht es nicht, und es ist viel leichter als Luft. "
                 "Der Versuch mit einer Schüssel Wasser: Filya drückt ein Schiffchen unter Wasser, und es kommt wieder hoch! Das Wasser drückt es nach oben, wie einen Ball in der Badewanne. Und um uns herum ist ein ganzes Meer – aus Luft! Die Luft drückt den leichten Ballon mit Helium nach oben. Filya hat es erraten! Probier es mit Mama in der Badewanne: Versteck einen Ball unter Wasser und lass ihn los. "
                 "Ron will mit dem Ballon fliegen – und fällt hin! Um Ron hochzuheben, braucht man ein paar Hundert Ballons, und mit Luftballons fliegen ist gefährlich. "
                 "Sicherheit: Draußen lassen wir keinen Ballon los. Hoch am Himmel platzt er, und Vögel und kleine Tiere halten die Stückchen für Futter und werden krank. Ballonstückchen nehmen wir nicht in den Mund – man kann daran ersticken. Platzt ein Ballon, rufen wir die Erwachsenen. Und das Gas aus dem Ballon atmen wir niemals ein! "
                 "Warum liegt der Ballon am nächsten Tag auf dem Boden? Im Gummi sind winzig kleine Löcher, da schlüpft das Helium langsam raus. "
                 "Rätsel und das Spiel „Fliegt es oder fliegt es nicht?“: ein Ballon mit Helium, ein Ballon, den Ron aufgepustet hat, ein Steinchen, ein riesiger Ballon mit einem Korb, ein Kissen vom Sofa – und Ron mit einem Ballon! "
                 "Am Abend gähnt Ron, dann Topa, dann Filya… "
                 "Warum gähnen wir?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Luftballons, Helium und Luft, warum manche Ballons fliegen und andere fallen, und über Sicherheit mit Luftballons.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #luftballon")},
 'fr': {'title': "🎈 LE BALLON S'ENFUIT ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 69",
        'desc': ("🎈 Le matin, dans la cour. Topa prend son ballon rouge… et le ballon tire vers le ciel ! Pourquoi le ballon s'envole vers le ciel ?\n\n"
                 "Trois idées : il y a un moustique dedans, qui bat des ailes (Ron), tous les ballons savent voler (Topa), il y a quelque chose de tout léger dedans (Filya). "
                 "Filya écoute avec ses deux oreilles : personne ne bourdonne ! Et un tout petit moustique ne peut pas tirer un ballon. "
                 "Ron gonfle un ballon bleu avec la bouche : même ses joues sont fatiguées ! L'expérience : on lâche les ballons l'un après l'autre. Le bleu tombe par terre, et le rouge monte jusqu'au plafond ! Donc, tous les ballons ne volent pas. "
                 "Dans la cuisine, Pik explique : dans le ballon bleu, c'est de l'air normal, et le rouge, on l'a gonflé au magasin avec de l'hélium. Tonton Hélium ? Mais non, Ron ! L'hélium, c'est un gaz. On ne le voit pas, et il est beaucoup plus léger que l'air. "
                 "L'expérience avec un bol d'eau : Filya enfonce un petit bateau sous l'eau, et il remonte ! L'eau le repousse vers le haut, comme une balle dans le bain. Et autour de nous, il y a toute une mer… une mer d'air ! L'air repousse vers le haut le ballon d'hélium, parce qu'il est léger. Filya avait deviné ! Essaie avec maman dans le bain : cache une balle sous l'eau et lâche-la. "
                 "Ron veut voler avec le ballon… et il tombe ! Pour soulever Ron, il faut plusieurs centaines de ballons, et voler avec des ballons, c'est dangereux. "
                 "Sécurité : dehors, on ne lâche pas les ballons. Très haut dans le ciel, ils éclatent, et les oiseaux et les petits animaux croient que les morceaux se mangent : ils tombent malades. On ne met pas les morceaux de ballon dans la bouche, on peut s'étouffer. Si un ballon éclate, on appelle les grands. Et on ne respire jamais le gaz du ballon ! "
                 "Pourquoi le lendemain, le ballon est par terre ? Le caoutchouc a des trous minuscules, et l'hélium s'échappe petit à petit. "
                 "Des devinettes et le jeu « Ça vole ou ça ne vole pas ? » : un ballon d'hélium, un ballon gonflé par Ron, un petit caillou, un très grand ballon avec un panier, un coussin du canapé… et Ron avec un ballon ! "
                 "Le soir, Ron bâille, puis Topa, puis Filya… "
                 "Pourquoi on bâille ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les ballons, l'hélium et l'air, pourquoi certains ballons volent et d'autres tombent, et sur la sécurité avec les ballons.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #ballon")},
 'ar': {'title': "🎈 البالون يهرب؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 69",
        'desc': ("🎈 في الصباح في الفناء، يمسك توبا بالونه الأحمر، فيشد البالون إلى السماء! لماذا يصعد البالون؟\n\n"
                 "ثلاث أفكار: بداخله بعوضة ترفرف بجناحيها (رون)، كل البالونات تطير (توبا)، بداخله شيء خفيف جدا (فيليا). "
                 "يصغي فيليا بكلتا أذنيه: لا طنين! والبعوضة الصغيرة لا تشد بالونا. "
                 "ينفخ رون بالونا أزرق بفمه حتى يتعب خداه! التجربة: نترك البالونين بالدور. الأزرق يسقط على الأرض، والأحمر يطير إلى السقف! إذن ليس كل بالون يطير. "
                 "في المطبخ يشرح بيك: في الأزرق هواء عادي، أما الأحمر ففيه غاز الهيليوم من المتجر. العم هيليوم؟ لا يا رون! الهيليوم غاز لا نراه، وهو أخف من الهواء بكثير. "
                 "التجربة بوعاء ماء: يدفع فيليا قاربا صغيرا تحت الماء، فيصعد ثانية! الماء يدفعه للأعلى، مثل الكرة في الحوض. وحولنا بحر كبير من الهواء! بالون الهيليوم خفيف، فيدفعه الهواء للأعلى. فكرة فيليا صحيحة! جربوا مع أمكم في الحوض: خبئوا كرة تحت الماء واتركوها. "
                 "يريد رون أن يطير بالبالون… فيقع! نحتاج مئات البالونات لرفع رون، والطيران بالبالونات خطير. "
                 "السلامة: لا نترك البالونات في الخارج، فهي تنفجر عاليا في السماء، وتظن الطيور والحيوانات قطعها طعاما فتمرض. ولا نضع قطع البالون في الفم، فقد نختنق بها. وإن انفجر بالون ننادي الكبار. ولا نستنشق غاز البالون أبدا! "
                 "ولماذا ينزل البالون إلى الأرض في اليوم التالي؟ في المطاط ثقوب صغيرة جدا، يهرب منها الهيليوم ببطء. "
                 "ألغاز ولعبة «يطير أم لا يطير؟»: بالون الهيليوم، بالون نفخه رون، حجر صغير، منطاد كبير مع سلة، وسادة من الأريكة… ورون مع بالون واحد! "
                 "وفي المساء يتثاءب رون، ثم توبا، ثم فيليا… "
                 "لماذا نتثاءب؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن البالونات والهيليوم والهواء، ولماذا تطير بعض البالونات ويسقط بعضها، وعن السلامة مع البالونات، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #بالون")},
 'ja': {'title': "🎈 ふうせんが、にげる？！ | ねこのバルシク | 子供向けアニメ | 第69話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🎈 あさの、にわ。トパの、あかい、ふうせんが、そらへ、ひっぱります！ふうせんは、どうして、上へ、いくのでしょう？"
                 "考えは三つ：なかに、むしが、いて、はねで、ひっぱる（ロン）、ふうせんは、ぜんぶ、とべる（トパ）、なかに、かるい、かるい、ものが、ある（フィーリャ）。"
                 "フィーリャが、りょうほうの、みみで、きいても、ブンブン、いいません。ちいさな、むしに、ふうせんは、ひっぱれません。"
                 "ロンが、くちで、あおい、ふうせんを、ふくらませます。じっけん：じゅんばんに、はなすと、あおは、ゆかに、おちて、あかは、てんじょうまで、とんだ！とばない、ふうせんも、あるのです。"
                 "だいどころで、ピクが、おしえます。あおの、なかは、ふつうの、くうき。あかの、なかは、おみせで、いれた、ヘリウム。ヘリウムおじさん？ちがうよ、ロン！ヘリウムは、ガス。目には、見えなくて、くうきより、ずっと、かるいのです。"
                 "おみずの、おわんの、じっけん：フィーリャが、おふねを、おみずの、なかへ、おすと、また、上へ、出てきた！おみずが、上へ、おすのです。おふろの、ボールみたいに。ぼくたちの、まわりも、くうきの、うみ。かるい、ヘリウムの、ふうせんを、くうきが、上へ、おします。フィーリャの考えが、あたり！ママと、おふろで、やってみて。"
                 "ロンは、ふうせんで、とびたくて、おっこちた！ロンを、もちあげるには、なんびゃくこも、いります。ふうせんで、とぶのは、あぶないよ。"
                 "あんぜん：そとでは、ふうせんを、はなさない。そらで、われると、とりや、どうぶつが、かけらを、たべて、びょうきに、なります。かけらは、のどに、つまるから、くちに、いれない。われたら、おとなを、よぼう。ふうせんの、ガスは、ぜったいに、すわない！"
                 "つぎの、ひ、ふうせんが、ゆかに、おちてるのは、どうして？ゴムの、ちいさな、ちいさな、あなから、ヘリウムが、すこしずつ、にげるからです。"
                 "なぞなぞと、「とぶ？とばない？」ゲーム。ヘリウムの、ふうせん、ロンが、ふくらませた、ふうせん、こいし、かごの、ついた、おおきな、ききゅう、ソファの、クッション、そして、ふうせんを、ひとつ、もった、ロン！"
                 "よる、ロンが、あくび。トパも、フィーリャも、あくび…"
                 "どうして、あくびが、でるのでしょう？\n\n"
                 "ふうせんと、ヘリウムと、くうきの、ふしぎ、とぶ、ふうせんと、おちる、ふうせんの、ちがい、そして、ふうせんの、あんぜんの、おやくそくを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #ふうせん")},
 'tr': {'title': "🎈 BALON KAÇIYOR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 69",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🎈 Sabah bahçede Topa kırmızı balonunu alıyor, balon göğe doğru çekiyor! Balon neden yukarı uçar?\n\n"
                 "Üç tahmin: içinde kanat çırpan bir sivrisinek var (Ron), bütün balonlar uçabilir (Topa), içinde hafif mi hafif bir şey var (Filya). "
                 "Filya iki kulağıyla dinliyor: kimse vızlamıyor! Minicik bir sivrisinek balonu zaten çekemez. "
                 "Ron ağzıyla mavi bir balon şişiriyor, yanakları bile yoruluyor! Deney: balonları sırayla bırakıyorlar. Mavi yere düşüyor, kırmızı ta tavana kadar uçuyor! Demek her balon uçmuyor. "
                 "Mutfakta Pik anlatıyor: mavi balonda normal hava var, kırmızıyı ise mağazada helyumla şişirdiler. Helyum Amca mı? Hayır Ron! Helyum bir gazdır, görünmez ve havadan çok daha hafiftir. "
                 "Bir kap suyla deney: Filya gemiyi suyun altına itiyor, gemi yine yukarı çıkıyor! Su onu yukarı iter, küvetteki top gibi. Çevremizde de koca bir deniz var, havadan bir deniz! Hava, hafif olan helyumlu balonu yukarı iter. Filya'nın tahmini doğru! Annenizle küvette deneyin: topu suyun altına saklayıp bırakın. "
                 "Ron balonla uçmak istiyor ve düşüyor! Ron'u kaldırmak için birkaç yüz balon lazım, üstelik balonla uçmak tehlikelidir. "
                 "Güvenlik: dışarıda balonu bırakmayız. Balon gökte çok yüksekte patlar, kuşlar ve hayvanlar parçalarını yemek sanır, sonra da hastalanır. Balon parçalarını ağzımıza almayız, boğazımıza takılabilir. Balon patlarsa büyükleri çağırırız. Balondaki gazı da hiçbir zaman içimize çekmeyiz! "
                 "Balon ertesi gün neden yerde? Lastikte minicik delikler var, helyum oradan yavaş yavaş kaçar. "
                 "Bilmeceler ve “Uçar mı, uçmaz mı?” oyunu: helyumlu balon, Ron'un şişirdiği balon, yoldaki taş, sepetli kocaman balon, kanepedeki yastık ve tek balonla Ron! "
                 "Akşam Ron esniyor, sonra Topa, sonra Filya… "
                 "Neden esneriz?\n\n"
                 "Balonlar, helyum ve hava, bazı balonların neden uçtuğu, bazılarının neden düştüğü ve balonlarla güvenlik hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #balon")},
 'id': {'title': "🎈 BALONNYA KABUR?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 69",
        'desc': ("🎈 Pagi hari di halaman. Topa memegang balon merahnya — dan balonnya menarik ke atas, ke langit! Kenapa balon terbang ke atas?\n\n"
                 "Tiga tebakan: di dalamnya ada nyamuk yang terbang dan menarik (Ron), semua balon bisa terbang (Topa), di dalamnya ada yang ringan sekali (Filya). "
                 "Filya mendengarkan pakai dua telinga: tidak ada yang berdengung! Nyamuk kecil juga tidak kuat menarik balon. "
                 "Ron meniup balon biru pakai mulut — pipinya sampai capek! Percobaan: balonnya dilepas bergantian. Yang biru jatuh ke lantai, yang merah terbang sampai ke langit-langit! Jadi tidak semua balon terbang. "
                 "Di dapur, Pik menjelaskan: balon biru isinya udara biasa, balon merah diisi helium di toko. Paman Helium? Bukan, Ron! Helium itu gas. Tidak kelihatan, dan jauh lebih ringan dari udara. "
                 "Percobaan dengan semangkuk air: Filya mendorong perahu kecil ke dalam air, dan perahunya naik lagi! Air mendorongnya ke atas, seperti bola di bak mandi. Di sekitar kita juga ada laut besar — laut udara! Balon helium itu ringan, jadi udara mendorongnya ke atas. Tebakan Filya betul! Coba di bak mandi dengan ibu: sembunyikan bola di air, lalu lepaskan. "
                 "Ron mau terbang pakai balon — lalu jatuh! Untuk mengangkat Ron perlu beratus-ratus balon, dan terbang pakai balon itu bahaya. "
                 "Keamanan: di luar, balon jangan dilepas. Tinggi di langit balon meletus, lalu burung dan binatang kecil mengira pecahannya makanan dan jadi sakit. Pecahan balon jangan dimasukkan ke mulut — bisa tersedak. Kalau balon meletus, panggil orang dewasa. Gas dari balon tidak boleh dihirup, jangan pernah! "
                 "Kenapa besoknya balon sudah di lantai? Karetnya punya lubang yang kecil sekali, dan heliumnya keluar pelan-pelan dari situ. "
                 "Teka-teki dan permainan “Terbang atau tidak?”: balon helium, balon yang ditiup Ron, batu kecil di jalan, balon besar dengan keranjang, bantal sofa — dan Ron dengan satu balon! "
                 "Malam hari Ron menguap, lalu Topa, lalu Filya… "
                 "Kenapa kita menguap?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang balon, helium, dan udara, kenapa ada balon yang terbang dan ada yang jatuh, dan cara aman bermain balon.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, len(v['desc']), t)
