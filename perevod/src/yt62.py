# Названия и описания серии 62 «Почему окно запотевает?!» на 10 языках для YouTube (14.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское (схема из заметки 12.12 «названия и запас»): «🪟 ОКНО ЗАПОТЕЛО?! Почему окно запотевает | Кот Барсик | Новая серия 62».
#   В названиях на языках — картинка-удивление «ОКНО ЗАПОТЕЛО?!» на языке, дальше как в yt61.py (бренд | главный запрос | «серия» N), как делает trTitle (lang_lib.js):
#   пояснение «Почему окно запотевает» в названия других языков не входит. ja — «？！», ar — «؟!», fr — пробел перед «?!», es — «¿…?!».
#   Картинка: THE WINDOW FOGGED UP?! / ¿LA VENTANA SE EMPAÑÓ?! / A JANELA EMBAÇOU?! / खिड़की धुंधली हो गई?! / DAS FENSTER IST BESCHLAGEN?! /
#   LA FENÊTRE PLEINE DE BUÉE ?! / النافذة تغبشت؟! / まどが、くもった？！ / PENCERE BUĞULANDI?! / JENDELA BEREMBUN?!
# Вид — как yt61.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос серии — как в конце 61 (tr61.py) и в tr62.py, в первом абзаце описания:
#   Why does the window fog up? / ¿Por qué se empaña la ventana? / Por que a janela embaça? / खिड़की धुंधली क्यों हो जाती है? / Warum beschlägt das Fenster? /
#   Pourquoi la fenêtre fait de la buée ? / لماذا تتغبش النافذة؟ / まどは、どうして、くもるの？ (в описании — …くもるのでしょう？, как в yt61) / Pencere neden buğulanır? / Kenapa jendela berembun?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; завязка с вопросом — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, завязка, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr62.py: окно = window / ventana / janela / खिड़की / Fenster / fenêtre / النافذة / まど / pencere / jendela; запотеть = fog up / empañarse / embaçar / धुंधला होना /
#   beschlagen / faire de la buée / تتغبش / くもる / buğulanmak / berembun; пар = water vapor (steam — горячий) / vapor / vapor / भाप / Wasserdampf / vapeur / البخار /
#   すいじょうき (ゆげ — видимый) / buhar / uap air; капельки = tiny drops / gotitas / gotinhas / छोटी-छोटी बूँदें / winzige Tröpfchen / petites gouttes / قطرات صغيرة / みずの つぶ /
#   minicik damlalar / tetes air kecil; облачко = little cloud / nubecita / nuvenzinha / छोटा-सा बादल / Wölkchen / petit nuage / غيمة صغيرة / くも / bulut / awan kecil;
#   игра «Запотеет или не запотеет?» — как в tr62.py.
# Безопасность — как в репликах: пар из чайника горячий, обжигает — к горячему чайнику и пару не тянемся, чайник берут только взрослые; окно сами не открываем,
#   на подоконник не залезаем (высоко, можно упасть), окно открывают только взрослые.
# Последний вопрос — название 63-й: Who answers in an empty room? / ¿Quién responde en un cuarto vacío? / Quem responde no quarto vazio? / ख़ाली कमरे में कौन जवाब देता है? /
#   Wer antwortet im leeren Zimmer? / Qui répond dans une pièce vide ? / من يجيب في الغرفة الفارغة؟ / からっぽの、へやで、だれが、こたえるの？ / Boş odada kim cevap verir? /
#   Siapa yang menjawab di kamar kosong?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt62.py печатает обе длины; 🪟 — 1 знак по len() и 2 в UTF-16). Картинка короткая — номер серии влез во всех 10 языках.
YT = {
 'en': {'title': "🪟 THE WINDOW FOGGED UP?! | Barsik the Cat | Cartoon for Kids | Episode 62",
        'desc': ("🪟 Ron runs to Barsik with a spoon — and falls! Boom! His paws slid apart. Filya breathes on the window, and it fogs up. Why does the window fog up?\n\n"
                 "Three guesses: the window got sweaty, like Ron after running (Ron), the glass is dirty because Ron touched it with his nose (Topa), Filya breathed out a little cloud (Filya). "
                 "Ron runs around with the spoon, but it stays dry: spoons and glass don't sweat like we do. "
                 "Pik breathes on a clean, cold spoon from the fridge — and it fogs up, so dirt has nothing to do with it. A warm spoon from warm water doesn't fog up at all, even when Ron tries: cold things fog up, warm things don't. In winter the window is cold, and our breath is warm. "
                 "Through the magnifying glass: tiny drops, like little beads! Warm breath has invisible water in it — water vapor. On the cold spoon the vapor cools down and turns into tiny drops; on the warm spoon it stays invisible. A cloud in the sky is made of tiny drops too — so Filya was almost right: there's a little cloud right on the glass! "
                 "Outside in the frost, everyone breathes out little white clouds: the cold air works just like the cold spoon. Ron becomes a little train going choo-choo, chases his cloud and lands in the snow — the drops turn back into invisible vapor. In summer the air is warm, so there's no cloud. "
                 "At home with warm tea, the window by the cup fogs up, though nobody breathed on it: there's vapor over the tea and in the warm air of the room, and hot soup makes lots of steam. We draw on the fogged-up window with a finger: the drops gather, get heavy and run down, and the glass turns clear; then the drawing disappears. "
                 "Staying safe: steam from the kettle is hot and burns — we don't reach for a hot kettle or its steam; only grown-ups pick up the kettle. We never open the window ourselves and don't climb onto the windowsill — it's high, and you can fall; only grown-ups open the window. "
                 "Riddles about steam and a misty window, and the game “Will it fog up or not?”. "
                 "In the evening, Ron calls out in an empty room — and someone answers him! "
                 "And who answers in an empty room?\n\n"
                 "A kind educational cartoon for kids about breath, water vapor, tiny drops, a fogged-up window and staying safe at home.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #learningforkids")},
 'es': {'title': "🪟 ¿LA VENTANA SE EMPAÑÓ?! | Barsik el Gato | Dibujos animados para niños | Episodio 62",
        'desc': ("🪟 Ron corre hacia Barsik con una cuchara… ¡y se cae! ¡Pum! Se le resbalaron las patas. Filya sopla en la ventana, y se empaña. ¿Por qué se empaña la ventana?\n\n"
                 "Tres ideas: la ventana sudó, como Ron cuando corre (Ron), el vidrio está sucio porque Ron lo tocó con la nariz (Topa), Filya hizo una nubecita con su aliento (Filya). "
                 "Ron corre con la cuchara, pero sigue seca: las cucharas y los vidrios no sudan como nosotros. "
                 "Pik sopla en una cuchara limpia y fría del refrigerador, y se empaña: lo sucio no importa. Una cuchara tibia, del agua tibia, no se empaña nada, ni cuando sopla Ron: lo frío se empaña, y lo tibio, no. En invierno la ventana está fría, y el aliento, tibio. "
                 "Con la lupa: ¡gotitas chiquititas, como perlitas! El aliento tibio tiene agua invisible: el vapor. En la cuchara fría el vapor se enfría y se vuelve gotitas; en la tibia sigue invisible. Las nubes del cielo también son de gotitas, así que Filya casi acertó: ¡hay una nubecita pegada al vidrio! "
                 "Afuera, con la helada, a todos les sale una nubecita blanca de la boca: el aire frío es como la cuchara fría. Ron es un trencito que hace chu-chu, corre tras su nubecita y cae en la nieve; las gotitas vuelven a ser vapor invisible. En verano el aire está tibio, y no hay nubecita. "
                 "En casa, con té tibio, la ventana junto a la taza se empaña aunque nadie sopló: hay vapor sobre el té y en el aire tibio del cuarto, y la sopa caliente echa mucho vapor. Dibujamos con el dedito en la ventana empañada: las gotitas se juntan, se ponen pesadas y se escurren, y el vidrio queda transparente; luego el dibujo desaparece. "
                 "Para cuidarnos: el vapor de la tetera está caliente y quema; no tocamos la tetera caliente ni el vapor, la tetera es solo para adultos. La ventana no la abrimos solos y no nos subimos a la ventana: está alta y te puedes caer; la abren solo los adultos. "
                 "Adivinanzas sobre el vapor y la ventana empañada, y el juego «¿Se empaña o no se empaña?». "
                 "Por la tarde, Ron llama en un cuarto vacío… ¡y alguien le responde! "
                 "¿Y quién responde en un cuarto vacío?\n\n"
                 "Dibujos animados educativos para niños sobre el aliento, el vapor, las gotitas, la ventana empañada y cómo cuidarse en casa.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "🪟 A JANELA EMBAÇOU?! | Barsik o Gato | Desenho animado infantil | Episódio 62",
        'desc': ("🪟 O Ron corre até o Barsik com uma colher — e cai! Bum! As patas escorregaram. O Filya sopra na janela, e ela embaça. Por que a janela embaça?\n\n"
                 "Três palpites: a janela suou, que nem o Ron depois de correr (Ron), o vidro está sujo porque o Ron encostou o nariz nele (Topa), o Filya soprou uma nuvenzinha (Filya). "
                 "O Ron corre com a colher, mas ela fica seca: colher e vidro não suam que nem a gente. "
                 "O Pik sopra numa colher limpa e gelada da geladeira — e ela embaça: então não é sujeira. Uma colher quentinha, da água morna, não embaça nem um pouquinho, nem quando o Ron sopra: o que é gelado embaça, e o quentinho, não. No inverno a janela é gelada, e o sopro é quentinho. "
                 "Na lupa: gotinhas pequenininhas, que nem miçanga! No sopro quentinho tem água invisível: o vapor. Na colher gelada o vapor esfria e vira gotinhas; na quentinha ele continua invisível. A nuvem no céu também é de gotinhas — o Filya quase acertou: tem uma nuvenzinha bem no vidro! "
                 "Lá fora, no frio, sai uma nuvenzinha branca da boca de todo mundo: o ar gelado é que nem a colher gelada. O Ron vira um trenzinho, tchu-tchu, corre atrás da nuvenzinha e cai na neve; as gotinhas viram vapor invisível de novo. No verão o ar é quentinho, e não tem nuvenzinha. "
                 "Em casa, com chá quentinho, a janela perto da xícara embaça sem ninguém soprar: tem vapor no chá e no ar quentinho da sala, e a sopa quente solta muito vapor. A gente desenha com o dedinho na janela embaçada: as gotinhas se juntam, ficam pesadas e escorrem, e o vidro fica transparente; depois o desenho some. "
                 "Para se cuidar: o vapor da chaleira é quente e queima — na chaleira quente e no vapor a gente não mexe; só os adultos pegam a chaleira. A janela a gente não abre sozinho e não sobe no parapeito: é alto e dá para cair; só os adultos abrem a janela. "
                 "Adivinhas sobre o vapor e a janela embaçada, e a brincadeira “Embaça ou não embaça?”. "
                 "De noitinha, o Ron chama num quarto vazio — e alguém responde! "
                 "E quem responde no quarto vazio?\n\n"
                 "Desenho educativo para crianças sobre o sopro, o vapor, as gotinhas, a janela embaçada e como se cuidar em casa.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "🪟 खिड़की धुंधली हो गई?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 62",
        'desc': ("🪟 रॉन चम्मच लेकर बार्सिक की ओर दौड़ता है — और गिर जाता है! धप! उसके पंजे फिसल गए। फ़िल्या खिड़की पर फूँकता है, और खिड़की धुंधली हो जाती है। खिड़की धुंधली क्यों हो जाती है?\n\n"
                 "तीन अंदाज़े: खिड़की को पसीना आ गया, जैसे रॉन को दौड़ने के बाद (रॉन), शीशा गंदा है, क्योंकि रॉन ने उसे नाक से छुआ (टोपा), फ़िल्या ने साँस से छोटा-सा बादल बनाया (फ़िल्या)। "
                 "रॉन चम्मच लेकर दौड़ता है, पर चम्मच सूखा रहता है: चम्मच और शीशे को पसीना नहीं आता। "
                 "पिक फ़्रिज से साफ़, ठंडे चम्मच पर फूँकता है — और वो धुंधला हो जाता है: मतलब गंदगी की वजह नहीं। गुनगुने पानी वाला गरम चम्मच ज़रा भी धुंधला नहीं होता, रॉन के फूँकने पर भी नहीं: ठंडी चीज़ धुंधली होती है, गरम नहीं। सर्दी में खिड़की ठंडी होती है, और साँस गरम। "
                 "लेंस से देखो: छोटी-छोटी बूँदें, मोतियों जैसी! गरम साँस में न दिखने वाला पानी होता है — भाप। ठंडे चम्मच पर भाप ठंडी होकर छोटी-छोटी बूँदें बन जाती है; गरम चम्मच पर वो दिखती ही नहीं। आसमान का बादल भी छोटी-छोटी बूँदों से बनता है — फ़िल्या लगभग सही था: शीशे पर ही छोटा-सा बादल है! "
                 "बाहर ठंड में सबके मुँह से सफ़ेद बादल निकलता है: ठंडी हवा ठंडे चम्मच जैसी है। रॉन छुक-छुक रेलगाड़ी बनता है, अपने बादल के पीछे दौड़कर बर्फ़ में गिर जाता है; बूँदें फिर से न दिखने वाली भाप बन जाती हैं। गर्मी में हवा गरम होती है, इसलिए बादल नहीं बनता। "
                 "घर पर गरम चाय के साथ कप के पास खिड़की धुंधली हो जाती है, किसी के फूँके बिना: चाय के ऊपर और कमरे की गरम हवा में भी भाप होती है, और गरम सूप से बहुत भाप निकलती है। धुंधली खिड़की पर उँगली से चित्र बनाते हैं: बूँदें इकट्ठी होकर भारी हो जाती हैं और नीचे बहती हैं, शीशा साफ़ हो जाता है; फिर चित्र ग़ायब हो जाता है। "
                 "सुरक्षा: केतली की भाप गरम होती है और जला देती है — गरम केतली और भाप की ओर हाथ नहीं बढ़ाते; केतली सिर्फ़ बड़े उठाते हैं। खिड़की ख़ुद नहीं खोलते और खिड़की पर नहीं चढ़ते: वो ऊँची है, गिर सकते हैं; खिड़की सिर्फ़ बड़े खोलते हैं। "
                 "भाप और धुंधली खिड़की की पहेलियाँ, और खेल “धुंधला होगा या नहीं?”। "
                 "शाम को रॉन ख़ाली कमरे में आवाज़ लगाता है — और कोई उसे जवाब देता है! "
                 "और ख़ाली कमरे में कौन जवाब देता है?\n\n"
                 "साँस, भाप, छोटी-छोटी बूँदों, धुंधली खिड़की और घर में सुरक्षा के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "🪟 DAS FENSTER IST BESCHLAGEN?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 62",
        'desc': ("🪟 Ron rennt mit einem Löffel zu Barsik – und fällt hin! Plumps! Die Pfoten sind weggerutscht. Filya haucht ans Fenster, und es beschlägt. Warum beschlägt das Fenster?\n\n"
                 "Drei Ideen: Das Fenster schwitzt wie Ron nach dem Rennen (Ron), die Scheibe ist schmutzig, weil Ron sie mit der Nase berührt hat (Topa), Filya hat ein Wölkchen gehaucht (Filya). "
                 "Ron läuft mit dem Löffel herum, aber der bleibt trocken: Löffel und Scheiben schwitzen nicht wie wir. "
                 "Pik haucht einen sauberen, kalten Löffel aus dem Kühlschrank an – und er beschlägt: Schmutz hat nichts damit zu tun. Ein warmer Löffel aus warmem Wasser beschlägt kein bisschen, auch nicht bei Ron: Kaltes beschlägt, Warmes nicht. Im Winter ist das Fenster kalt, und der Atem ist warm. "
                 "Unter der Lupe: winzige Tröpfchen wie Perlen! Im warmen Atem ist unsichtbares Wasser – Wasserdampf. Auf dem kalten Löffel kühlt der Dampf ab und wird zu winzigen Tröpfchen; auf dem warmen bleibt er unsichtbar. Auch eine Wolke am Himmel besteht aus winzigen Tröpfchen – Filya hatte fast recht: Auf der Scheibe sitzt ein kleines Wölkchen! "
                 "Draußen bei Frost kommt aus jedem Mund ein weißes Wölkchen: Die kalte Luft ist wie der kalte Löffel. Ron spielt kleine Lok, tschu-tschu, jagt sein Wölkchen und landet im Schnee; die Tröpfchen werden wieder unsichtbarer Dampf. Im Sommer ist die Luft warm, und es gibt kein Wölkchen. "
                 "Zu Hause beim warmen Tee beschlägt das Fenster neben der Tasse, obwohl keiner gehaucht hat: Dampf ist über dem Tee und in der warmen Zimmerluft, und heiße Suppe macht viel Dampf. Mit dem Finger malen wir aufs beschlagene Fenster: Die Tröpfchen sammeln sich, werden schwer und laufen runter, und die Scheibe wird klar; dann verschwindet das Bild. "
                 "Sicherheit: Dampf aus dem Wasserkocher ist heiß und verbrennt – nach dem heißen Wasserkocher und dem Dampf greifen wir nicht; den Wasserkocher nehmen nur Erwachsene. Das Fenster machen wir nicht selbst auf und klettern nicht auf die Fensterbank: Es ist hoch, man kann fallen; Fenster machen nur Erwachsene auf. "
                 "Rätsel über Dampf und ein beschlagenes Fenster und das Spiel „Beschlägt es oder nicht?“. "
                 "Am Abend ruft Ron in ein leeres Zimmer – und jemand antwortet ihm! "
                 "Und wer antwortet im leeren Zimmer?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Atem, Wasserdampf, winzige Tröpfchen, ein beschlagenes Fenster und Sicherheit zu Hause.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "🪟 LA FENÊTRE PLEINE DE BUÉE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 62",
        'desc': ("🪟 Ron court vers Barsik avec une cuillère… et il tombe ! Boum ! Ses pattes ont glissé. Filya souffle sur la fenêtre, et elle fait de la buée. Pourquoi la fenêtre fait de la buée ?\n\n"
                 "Trois idées : la fenêtre transpire, comme Ron après la course (Ron), la vitre est sale, parce que Ron l'a touchée avec son nez (Topa), Filya a soufflé un petit nuage (Filya). "
                 "Ron court avec la cuillère, mais elle reste sèche : les cuillères et les vitres ne transpirent pas comme nous. "
                 "Pik souffle sur une cuillère propre et froide sortie du frigo, et elle fait de la buée : la saleté n'y est pour rien. Une cuillère chaude sortie de l'eau tiède ne fait pas du tout de buée, même quand Ron souffle : la buée se forme sur ce qui est froid, pas sur ce qui est chaud. En hiver, la fenêtre est froide, et le souffle est chaud. "
                 "À la loupe : de toutes petites gouttes, comme des perles ! Dans le souffle chaud, il y a de l'eau invisible : la vapeur. Sur la cuillère froide, la vapeur refroidit et devient de toutes petites gouttes ; sur la cuillère chaude, elle reste invisible. Les nuages du ciel sont faits de petites gouttes, eux aussi : Filya avait presque raison, c'est un petit nuage sur la vitre ! "
                 "Dehors, quand il gèle, un petit nuage blanc sort de chaque bouche : l'air froid, c'est comme la cuillère froide. Ron fait le petit train, tchou-tchou, court après son nuage et tombe dans la neige ; les gouttes redeviennent de la vapeur invisible. En été, l'air est chaud, et il n'y a pas de nuage. "
                 "À la maison, avec le thé chaud, la fenêtre près de la tasse fait de la buée sans que personne ne souffle : il y a de la vapeur au-dessus du thé et dans l'air chaud de la pièce, et la soupe chaude en fait beaucoup. On dessine avec le doigt sur la fenêtre pleine de buée : les gouttes se réunissent, deviennent lourdes et coulent, et la vitre redevient transparente ; puis le dessin disparaît. "
                 "Les règles de sécurité : la vapeur de la bouilloire est très chaude, elle brûle ; on ne touche pas la bouilloire chaude ni la vapeur, seuls les adultes prennent la bouilloire. On n'ouvre pas la fenêtre tout seul, et on ne monte pas sur le rebord : c'est haut, on peut tomber ; seuls les adultes ouvrent la fenêtre. "
                 "Des devinettes sur la vapeur et la fenêtre pleine de buée, et le jeu « De la buée, ou pas ? ». "
                 "Le soir, Ron appelle dans une pièce vide… et quelqu'un lui répond ! "
                 "Et qui répond dans une pièce vide ?\n\n"
                 "Un dessin animé éducatif pour enfants sur le souffle, la vapeur, les petites gouttes, la buée sur la fenêtre et les règles de sécurité à la maison.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "🪟 النافذة تغبشت؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 62",
        'desc': ("🪟 رون يركض إلى بارسيك ومعه ملعقة… فيقع! بوم! انزلقت قدماه. فيليا ينفخ على النافذة فتتغبش. لماذا تتغبش النافذة؟\n\n"
                 "ثلاث أفكار: النافذة عرقت مثل رون بعد الركض (رون)، الزجاج متسخ لأن رون لمسه بأنفه (توبا)، فيليا صنع غيمة صغيرة بأنفاسه (فيليا). "
                 "رون يركض بالملعقة، لكنها تبقى جافة: الملاعق والزجاج لا تعرق مثلنا. "
                 "بيك ينفخ على ملعقة نظيفة باردة من الثلاجة فتتغبش، إذن لا علاقة للوسخ. أما الملعقة الدافئة من الماء الدافئ فلا تتغبش أبدا، حتى حين ينفخ رون: البارد يتغبش، والدافئ لا. في الشتاء النافذة باردة، والنفس دافئ. "
                 "بالعدسة المكبرة: قطرات صغيرة جدا مثل الخرز! في النفس الدافئ ماء لا نراه، هو البخار. على الملعقة الباردة يبرد البخار ويصير قطرات صغيرة، وعلى الدافئة يبقى غير مرئي. والغيوم في السماء من قطرات صغيرة أيضا، ففيليا كان على حق تقريبا: على الزجاج غيمة صغيرة! "
                 "في الخارج في الصقيع تخرج من كل فم غيمة بيضاء: الهواء البارد مثل الملعقة الباردة. رون يصير قطارا صغيرا، ويركض خلف غيمته فيقع في الثلج، والقطرات تعود بخارا لا نراه. وفي الصيف الهواء دافئ فلا غيمة. "
                 "في البيت مع الشاي الدافئ تتغبش النافذة قرب الكوب ولم ينفخ أحد: فوق الشاي وفي هواء الغرفة الدافئ بخار، والحساء الساخن يخرج منه بخار كثير. نرسم بالإصبع على النافذة المتغبشة: القطرات تتجمع وتثقل وتسيل للأسفل، ويصير الزجاج شفافا، ثم يختفي الرسم. "
                 "السلامة: بخار الغلاية ساخن ويحرق، فلا نقترب من الغلاية الساخنة وبخارها، والكبار فقط يحملون الغلاية. لا نفتح النافذة بأنفسنا ولا نصعد على حافتها: إنها عالية وقد نسقط، والكبار فقط يفتحون النافذة. "
                 "ألغاز عن البخار والنافذة المتغبشة، ولعبة «يتغبش أم لا يتغبش؟». "
                 "في المساء ينادي رون في غرفة فارغة… فيجيبه أحد! "
                 "ومن يجيب في الغرفة الفارغة؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن النفس والبخار والقطرات الصغيرة والنافذة المتغبشة، وقواعد السلامة في البيت، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "🪟 まどが、くもった？！ | ねこのバルシク | 子供向けアニメ | 第62話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🪟 ロンが、スプーンを、もって、バルシクのところへ、はしってきて、つるっと、すべって、ドスン！フィーリャが、まどに、はーっと、すると、まどが、くもった！まどは、どうして、くもるのでしょう？ "
                 "考えは三つ：まどが、はしった、ロンみたいに、あせを、かいた（ロン）、ロンが、はなで、さわったから、ガラスが、よごれてる（トパ）、いきで、ちいさな、くもを、つくった（フィーリャ）。"
                 "ロンが、スプーンを、もって、はしっても、スプーンは、かわいたまま。スプーンや、ガラスは、あせを、かかないのです。"
                 "ピクが、れいぞうこの、きれいで、つめたい、スプーンに、はーっと、すると、くもった！よごれは、かんけいない。ぬるい、おゆに、入れた、あったかい、スプーンは、ロンが、はーっと、しても、ぜんぜん、くもらない。つめたいと、くもって、あったかいと、くもらないのです。冬の、まどは、つめたくて、いきは、あったかい。"
                 "むしめがねで、見ると、ビーズみたいな、ちいさな、みずの、つぶ！あったかい、いきには、見えない、みず、すいじょうきが、あるの。つめたい、スプーンで、すいじょうきが、ひえて、みずの、つぶに、なります。あったかい、スプーンでは、見えないまま。そらの、くもも、みずの、つぶで、できているから、フィーリャも、おしい！ガラスの上に、ちいさな、くもが、あるんだね。"
                 "さむい日の、そとでは、みんなの、口から、しろい、くもが、でます。つめたい、くうきは、つめたい、スプーンと、おなじ。ロンは、シュッポッポの、きしゃに、なって、くもを、おいかけて、雪に、ドスン。みずの、つぶは、また、見えない、すいじょうきに、もどります。夏は、くうきが、あったかいから、くもは、でません。"
                 "おうちで、あったかい、おちゃを、のむと、だれも、はーっと、していないのに、カップの、そばの、まどが、くもった！おちゃの上にも、へやの、くうきにも、すいじょうきが、あって、あつい、スープからは、ゆげが、いっぱい。くもった、まどに、ゆびで、えを、かくと、みずの、つぶが、あつまって、おもくなり、下に、ながれて、ガラスが、すきとおります。そして、えは、きえてしまうの。"
                 "あんぜんも、だいじ：やかんの、ゆげは、あつくて、やけどを、します。あつい、やかんや、ゆげに、手を、のばさないで、やかんを、もつのは、おとなだけ。まどは、じぶんで、あけないで、まどの、ところに、のぼらないでね。たかいから、おちたら、あぶない。まどを、あけるのは、おとなだけ。"
                 "ゆげと、くもった、まどの、なぞなぞと、「くもる？くもらない？」ゲーム。"
                 "ゆうがた、ロンが、からっぽの、へやで、よぶと、だれかが、こたえた！"
                 "では、からっぽの、へやで、だれが、こたえるのでしょう？\n\n"
                 "いきや、すいじょうき、みずの、つぶ、くもった、まど、そして、おうちの、あんぜんを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "🪟 PENCERE BUĞULANDI?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 62",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🪟 Ron elinde kaşıkla Barsik'e koşuyor ve düşüyor! Güm! Patileri kaydı. Filya cama üflüyor ve pencere buğulanıyor. Pencere neden buğulanır?\n\n"
                 "Üç tahmin: pencere, koşunca terleyen Ron gibi terledi (Ron), Ron burnuyla dokunduğu için cam kirli (Topa), Filya nefesiyle küçük bir bulut yaptı (Filya). "
                 "Ron kaşıkla koşuyor ama kaşık kuru kalıyor: kaşıklar ve camlar bizim gibi terlemez. "
                 "Pik buzdolabından temiz, soğuk bir kaşığa üflüyor ve kaşık buğulanıyor: demek kirle ilgisi yok. Sıcak sudan çıkan sıcak kaşık ise hiç buğulanmıyor, Ron üflese bile: soğuk şey buğulanır, sıcak şey buğulanmaz. Kışın pencere soğuk, nefes sıcaktır. "
                 "Büyüteçle bakınca: boncuk gibi minicik damlacıklar! Sıcak nefeste görünmez su var, buna buhar denir. Soğuk kaşıkta buhar soğur ve minicik damlalara dönüşür; sıcak kaşıkta görünmez kalır. Gökteki bulut da minicik damlalardan oluşur, yani Filya neredeyse bildi: camın üstünde küçük bir bulut var! "
                 "Dışarıda soğukta herkesin ağzından beyaz bir bulut çıkıyor: soğuk hava, soğuk kaşık gibidir. Ron çuf çuf tren oluyor, bulutunu kovalıyor ve kara düşüyor; damlacıklar yine görünmez buhara dönüşüyor. Yazın hava sıcak olduğu için bulut çıkmaz. "
                 "Evde sıcak çay içerken kimse üflemeden fincanın yanındaki pencere buğulanıyor: çayın üstünde ve odanın sıcak havasında da buhar var, sıcak çorbadan da çok buhar çıkar. Buğulu camda parmakla resim çiziyoruz: damlacıklar birleşip ağırlaşıyor ve aşağı akıyor, cam açılıyor; sonra resim kayboluyor. "
                 "Güvenlik: çaydanlığın buharı sıcaktır ve yakar; sıcak çaydanlığa ve buhara uzanmayız, çaydanlığı sadece büyükler tutar. Pencereyi kendimiz açmayız, pencere kenarına çıkmayız: yüksektir, düşebilirsin; pencereyi sadece büyükler açar. "
                 "Buhar ve buğulu cam hakkında bilmeceler ve “Buğulanır mı, buğulanmaz mı?” oyunu. "
                 "Akşam Ron boş bir odada sesleniyor ve biri ona cevap veriyor! "
                 "Peki boş odada kim cevap verir?\n\n"
                 "Nefes, buhar, minicik damlalar, buğulu cam ve evde güvenlik hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış")},
 'id': {'title': "🪟 JENDELA BEREMBUN?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 62",
        'desc': ("🪟 Ron berlari ke Barsik membawa sendok — lalu jatuh! Buk! Kakinya terpeleset. Filya meniup jendela, dan jendelanya berembun. Kenapa jendela berembun?\n\n"
                 "Tiga tebakan: jendelanya berkeringat seperti Ron habis lari (Ron), kacanya kotor karena Ron menyentuhnya pakai hidung (Topa), napas Filya membuat awan kecil (Filya). "
                 "Ron berlari membawa sendok, tapi sendoknya tetap kering: sendok dan kaca tidak berkeringat seperti kita. "
                 "Pik meniup sendok bersih yang dingin dari kulkas — dan sendoknya berembun: jadi bukan karena kotor. Sendok hangat dari air hangat sama sekali tidak berembun, walaupun Ron ikut meniup: yang dingin berembun, yang hangat tidak. Di musim dingin jendela itu dingin, dan napas kita hangat. "
                 "Dengan kaca pembesar: tetes air kecil-kecil seperti manik-manik! Di napas hangat ada air yang tidak terlihat, yaitu uap air. Di sendok dingin uapnya menjadi dingin dan berubah jadi tetes air kecil; di sendok hangat uapnya tetap tidak terlihat. Awan di langit juga dari tetes air kecil — jadi tebakan Filya hampir betul: ada awan kecil langsung di kaca! "
                 "Di luar saat dingin, dari mulut semua keluar awan putih: udara dingin seperti sendok dingin. Ron jadi kereta kecil, tut-tut, mengejar awannya dan jatuh ke salju; tetes airnya jadi uap lagi yang tidak terlihat. Waktu musim panas udaranya hangat, jadi tidak ada awan. "
                 "Di rumah, sambil minum teh hangat, jendela dekat cangkir berembun walaupun tidak ada yang meniup: ada uap di atas teh dan di udara hangat kamar, dan sup panas mengeluarkan banyak uap. Kita menggambar di jendela berembun pakai jari: tetes air berkumpul, jadi berat dan mengalir ke bawah, kacanya jadi bening; lalu gambarnya hilang. "
                 "Aturan aman: uap dari teko itu panas dan bisa melepuh — teko panas dan uapnya jangan didekati; teko cuma boleh dipegang orang dewasa. Jendela tidak kita buka sendiri dan jangan naik ke ambang jendela: tinggi, bisa jatuh; jendela cuma dibuka orang dewasa. "
                 "Teka-teki tentang uap dan jendela berembun, dan permainan “Berembun atau tidak?”. "
                 "Malam hari, Ron memanggil di kamar kosong — dan ada yang menjawab! "
                 "Lalu siapa yang menjawab di kamar kosong?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang napas, uap air, tetes air kecil, jendela berembun, dan aturan aman di rumah.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
