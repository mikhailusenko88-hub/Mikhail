# 16.12.2026 — Михаил: «назовём не «почему зеваем», а «хочется зевать»… почему не использовать». Русское: «🥱 ХОЧЕТСЯ ЗЕВАТЬ?! Зевота прыгает от одного к другому | Кот Барсик | Новая серия 70»; на языках — «хочется зевать?!».
# Названия и описания серии 70 «Почему мы зеваем?!» на 10 языках для YouTube (15.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🥱 ЗЕВОТА ПРЫГАЕТ?! Почему мы зеваем | Кот Барсик | Новая серия 70».
#   В названиях на языках — картинка-удивление «ВСЕ ЗЕВАЮТ?!» на языке, дальше как в yt68.py (бренд | главный запрос | «серия» N), как делает trTitle (lang_lib.js):
#   EVERYBODY YAWNS?! / ¿TODOS BOSTEZAN?! / TODO MUNDO BOCEJA?! / सबको जम्हाई?! / ALLE GÄHNEN?! / TOUT LE MONDE BÂILLE ?! / الكل يتثاءب؟! / みんな、あくび？！ / HERKES ESNİYOR?! / SEMUA MENGUAP?!
#   — те же слова, что в реплике Барсика «Зевнул один — зевают все!» в tr70.py. (tr — заглавная от «i» — «İ»: esniyor → ESNİYOR.)
# Вид — как yt68.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос серии — как в tr70.py, в первом абзаце описания; последний вопрос — название 71-й («Почему мёд липкий?»), как в конце tr70.py.
#   ja в описании — …でるのでしょう？ / …べたべたなのでしょう？
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил. ja: первая строка — 子供向けアニメ：…（日本語）。 id: без строки поиска, без строки о голосе и без хэштегов
#   (их добавит trDesc), без «é» (знак нужен только голосу). ar — без строки 🐱. Пятый хэштег — тема серии (зевота).
# Наука и безопасность — как в репликах: зеваем, когда хотим спать, только проснулись или скучаем; не от голода и не от нехватки воздуха; зевота заразительна — почему, учёные ещё разгадывают; малыши ловят её реже взрослых;
#   рот прикрываем; вечером зеваем — пора спать; перед сном экран выключаем.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt70.py печатает обе длины).
YT = {
 'en': {'title': "🥱 FEEL LIKE YAWNING?! | Barsik the Cat | Cartoon for Kids | Episode 70",
        'desc': ("🥱 Morning. Topa runs in with a pillow: “Oh, I'm so sleepy!” And Ron yawns, and Filya yawns too! One yawns, and everybody yawns! Why do we yawn?\n\n"
                 "Three guesses: a yawn is an invisible ball, and we throw it to each other (Ron), we're hungry (Topa), we're sleepy and want to wake up (Filya). "
                 "Filya throws the ball to Ron, and the ball is gone. But when Ron “throws” a yawn to Topa, the yawn stays with Ron too! Topa eats Mom's pie right up to his ears — and still yawns. So it isn't hunger. "
                 "What if there's not enough air at home? In the yard, there's air right up to the sky, but Ron yawns again. Scientists checked this too: they gave people extra air, and people yawned just like before! "
                 "Ron yawns slowly, and everyone watches: the mouth opens wide, the neck and cheeks stretch, a deep breath. A yawn is like a little workout! When we just woke up or got tired, a yawn helps the sleepy body wake up. Filya was right! And when we're bored, the body starts to fall asleep — and a yawn wakes it up. "
                 "On the snowy hill, the yawn jumps from one to another. Topa sees it and yawns, Filya clenches his teeth and yawns, Barsik only hears it — and yawns too! Yawning is contagious: you see it, hear it, or just think about it, and you yawn. Why? Scientists are still figuring that out. Little kids catch yawns less often than grown-ups. Try yawning in front of Mom or Dad! "
                 "Who else yawns? Cats, bears, birds, and dogs, and fish open their mouths so wide that it looks like a yawn. "
                 "Good manners: when we yawn, we cover our mouths — so a fly doesn't fly in! And a little tear when you yawn is normal: our eyes squeeze shut. "
                 "Riddles (the dentist? No, a yawn!) and the game “Yawns or doesn't yawn?”: a cat on the sofa, a car in the yard, a puppy after a walk, a pillow on the bed (Ron gets it wrong and dances!), Grandma with a story — and Ron at bedtime. "
                 "And if you yawn in the evening, it's time to sleep: we turn off the screen and listen to a story. In our sleep, we grow and get strong! "
                 "At night, Topa licks Mom's honey, and his paw gets stuck. Why is honey sticky?\n\n"
                 "A kind educational cartoon for kids about yawning: why we yawn, why it's contagious, why we cover our mouths, and why sleep is important.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #yawn #learningforkids")},
 'es': {'title': "🥱 ¿GANAS DE BOSTEZAR?! | Barsik el Gato | Dibujos animados para niños | Episodio 70",
        'desc': ("🥱 Es de mañana. Topa entra corriendo con una almohada: «¡Ay, qué sueño tengo!». ¡Y Ron bosteza, y Filya también! ¡Bosteza uno, y bostezan todos! ¿Por qué bostezamos?\n\n"
                 "Tres ideas: el bostezo es una pelota invisible y nos la lanzamos (Ron), tenemos hambre (Topa), tenemos sueño y queremos despertar (Filya). "
                 "Filya le lanza la pelota a Ron, y ya no la tiene. Pero Ron le «lanza» un bostezo a Topa… ¡y el bostezo también se queda con Ron! Topa come el pastel de mamá hasta las orejas, y sigue bostezando. No es el hambre. "
                 "¿Y si en casa falta aire? En el patio hay aire hasta el cielo, pero Ron bosteza otra vez. Los científicos también lo probaron: dieron aire de sobra, ¡y la gente bostezó igual! "
                 "Ron bosteza despacito y todos miran: la boca bien abierta, el cuello y los cachetes se estiran, respira hondo. ¡El bostezo es una pequeña gimnasia! Recién despiertos o cansados, el bostezo ayuda al cuerpo a despertar. ¡Filya acertó! Y si nos aburrimos, el cuerpo se duerme, y el bostezo lo despierta. "
                 "En la colina con nieve, el bostezo salta de uno a otro. Topa lo ve y bosteza, Filya aprieta los dientes y bosteza, Barsik solo lo oye… ¡y también! El bostezo se contagia: lo ves, lo oyes o lo piensas, y bostezas. ¿Por qué? Los científicos aún lo estudian. A los pequeños se les pega menos que a los grandes. ¡Bostecen delante de mamá o papá! "
                 "¿Quién más bosteza? Los gatos, los osos, los pajaritos y los perros; y los peces abren tanto la boca que parece un bostezo. "
                 "Buenos modales: al bostezar, nos tapamos la boca, ¡para que no entre una mosca! Y si sale una lagrimita, es normal: los ojitos se aprietan. "
                 "Adivinanzas (¿el dentista? ¡No, el bostezo!) y el juego «¿Bosteza o no bosteza?»: un gato en el sofá, un auto en el patio, un cachorrito tras el paseo, una almohada en la cama (¡Ron se equivoca y baila!), la abuelita cuando lee un cuento… y Ron a la hora de dormir. "
                 "Y si bostezan de noche, a dormir: apagamos la pantalla y oímos un cuento. ¡Al dormir crecemos y juntamos fuerzas! "
                 "De noche, Topa prueba la miel de mamá, ¡y se le pega la patita! ¿Por qué la miel es pegajosa?\n\n"
                 "Dibujos animados educativos para niños sobre el bostezo: por qué bostezamos, por qué se contagia, por qué nos tapamos la boca y por qué es importante dormir.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #bostezo #niños")},
 'pt': {'title': "🥱 VONTADE DE BOCEJAR?! | Barsik o Gato | Desenho animado infantil | Episódio 70",
        'desc': ("🥱 É de manhã. O Topa entra correndo com um travesseiro: “Nossa, estou com tanto sono!” E o Ron boceja, e o Filya também! Um boceja, e todo mundo boceja! Por que a gente boceja?\n\n"
                 "Três palpites: o bocejo é uma bola invisível, e a gente joga um para o outro (Ron), é fome (Topa), é sono, e a gente quer despertar (Filya). "
                 "O Filya joga a bola para o Ron e fica sem ela. Mas o Ron “joga” um bocejo no Topa — e o bocejo fica com o Ron também! O Topa come a torta da mamãe até as orelhinhas — e boceja mesmo assim. Então não é a fome. "
                 "E se em casa tem pouco ar? No quintal tem ar até o céu, mas o Ron boceja de novo. Os cientistas também testaram: deram ar de sobra às pessoas, e elas bocejaram igual! "
                 "O Ron boceja bem devagar, e todos olham: a boca abre bem grande, o pescoço e as bochechas esticam, ele respira fundo. O bocejo é uma ginastiquinha! Quando a gente acorda ou se cansa, o bocejo ajuda o corpo a despertar. O Filya acertou! E no tédio o corpo começa a dormir — e o bocejo acorda o corpo. "
                 "No morrinho de neve, o bocejo pula de um para o outro. O Topa vê e boceja, o Filya aperta os dentes e boceja, o Barsik só ouve — e boceja também! O bocejo é contagioso: viu, ouviu ou só pensou nele, e você também bocejou. Por quê? Os cientistas ainda estão descobrindo. Os pequenos pegam menos bocejo que os adultos. Bocejem na frente da mamãe ou do papai! "
                 "Quem mais boceja? Os gatos, os ursos, os passarinhos e os cachorros; e os peixes abrem tanto a boca que parece um bocejo. "
                 "Boas maneiras: ao bocejar, a gente cobre a boca — para não entrar uma mosca! E se sair uma lágrima, é normal: os olhinhos se apertam. "
                 "Adivinhas (o dentista? Não, o bocejo!) e o jogo “Boceja ou não boceja?”: um gato no sofá, um carro no quintal, um filhote depois do passeio, um travesseiro na cama (o Ron erra e dança!), a vovó quando lê uma história — e o Ron na hora de dormir. "
                 "E se bocejarem à noite, é hora de dormir: desligamos a tela e ouvimos uma história. Dormindo a gente cresce e fica forte! "
                 "À noite, o Topa prova o mel da mamãe, e a patinha gruda! Por que o mel gruda?\n\n"
                 "Desenho educativo para crianças sobre o bocejo: por que a gente boceja, por que ele é contagioso, por que cobrir a boca e por que é importante dormir.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #bocejo")},
 'hi': {'title': "🥱 जम्हाई आ रही है?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 70",
        'desc': ("🥱 सुबह टोपा तकिया लिए दौड़ता हुआ आता है: “ओह, कितनी नींद आ रही है!” रॉन जम्हाई लेता है, और फ़िल्या भी! एक ने जम्हाई ली, और सब लेने लगे! हमें जम्हाई क्यों आती है?\n\n"
                 "तीन अंदाज़े: जम्हाई ऐसी गेंद है, जो दिखती नहीं, और हम उसे एक-दूसरे को फेंकते हैं (रॉन), हम भूखे हैं (टोपा), हमें नींद आ रही है और हम जागना चाहते हैं (फ़िल्या)। "
                 "फ़िल्या रॉन को गेंद फेंकता है, और गेंद उसके पास नहीं रहती। पर रॉन टोपा को जम्हाई “फेंकता” है, तो जम्हाई रॉन के पास भी रह जाती है! टोपा माँ की पाई भरपेट खाता है, फिर भी उसे जम्हाई आती है। यानी ये भूख नहीं है। "
                 "कहीं घर में हवा कम तो नहीं? आँगन में हवा आसमान तक है, पर रॉन को फिर जम्हाई आती है। वैज्ञानिकों ने भी ये जाँचा: लोगों को ज़्यादा हवा दी, पर जम्हाई पहले जैसी ही आई! "
                 "रॉन धीरे-धीरे जम्हाई लेता है, और सब देखते हैं: मुँह बड़ा खुला, गर्दन और गाल खिंचे, गहरी साँस। जम्हाई छोटी-सी कसरत है! जब हम अभी जागे हों या थके हों, जम्हाई शरीर को जगाती है। फ़िल्या सही था! और बोर होने पर शरीर सोने लगता है, तो जम्हाई उसे जगाती है। "
                 "बर्फ़ की फिसलन पर जम्हाई एक से दूसरे पर कूदती है। टोपा देखता है और जम्हाई लेता है, फ़िल्या दाँत दबाता है और फिर भी लेता है, बार्सिक बस सुनता है — और उसे भी आ जाती है! जम्हाई एक से दूसरे को लगती है: देखी, सुनी या बस सोची, और ख़ुद को भी आ गई। ऐसा क्यों? वैज्ञानिक अभी भी पता कर रहे हैं। छोटे बच्चों को ये बड़ों से कम लगती है। मम्मी या पापा के सामने जम्हाई लेकर देखो! "
                 "और कौन जम्हाई लेता है? बिल्लियाँ, भालू, पंछी और कुत्ते; और मछलियाँ मुँह इतना बड़ा खोलती हैं कि जम्हाई जैसा लगता है। "
                 "अच्छी आदत: जम्हाई आए, तो मुँह ढकते हैं — ताकि मक्खी अंदर न घुस जाए! और जम्हाई में आँसू निकलना ठीक है: आँखें कसकर बंद होती हैं। "
                 "पहेलियाँ (दाँतों के डॉक्टर? नहीं, जम्हाई!) और खेल “जम्हाई लेता है या नहीं?”: सोफ़े पर बिल्ली, आँगन में गाड़ी, सैर के बाद पिल्ला, बिस्तर पर तकिया (रॉन ग़लती करता है और नाचता है!), कहानी पढ़ती दादी — और सोने के समय रॉन। "
                 "शाम को जम्हाई आए, तो सोने का समय है: स्क्रीन बंद करते हैं और कहानी सुनते हैं। नींद में हम बढ़ते हैं और ताक़त पाते हैं! "
                 "रात को टोपा माँ का शहद चखता है, और उसका पंजा चिपक जाता है! शहद चिपचिपा क्यों होता है?\n\n"
                 "जम्हाई के बारे में बच्चों का प्यारा शैक्षिक कार्टून: जम्हाई क्यों आती है, एक से दूसरे को क्यों लगती है, मुँह क्यों ढकते हैं और नींद क्यों ज़रूरी है।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #जम्हाई")},
 'de': {'title': "🥱 MUSST DU AUCH GÄHNEN?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 70",
        'desc': ("🥱 Es ist Morgen. Topa rennt mit einem Kissen herein: „Oh, bin ich müde!“ Da gähnt Ron, und Filya gähnt auch! Einer gähnt, und alle gähnen! Warum gähnen wir?\n\n"
                 "Drei Ideen: Das Gähnen ist ein unsichtbarer Ball, und wir werfen ihn uns zu (Ron), wir haben Hunger (Topa), wir sind müde und wollen munter werden (Filya). "
                 "Filya wirft Ron den Ball zu – und hat ihn nicht mehr. Aber als Ron Topa ein Gähnen „zuwirft“, bleibt es auch bei Ron! Topa isst Mamas Kuchen, bis er satt ist bis zu den Ohren – und gähnt trotzdem. Der Hunger ist es also nicht. "
                 "Und wenn zu Hause zu wenig Luft ist? Im Hof ist Luft bis zum Himmel, aber Ron gähnt schon wieder. Forscher haben das auch geprüft: Sie gaben den Leuten extra viel Luft, und die gähnten wie vorher! "
                 "Ron gähnt ganz langsam, und alle schauen zu: Der Mund geht weit auf, Hals und Backen strecken sich, er atmet tief ein. Gähnen ist wie kleine Gymnastik! Sind wir gerade aufgewacht oder erschöpft, macht Gähnen den Körper munter. Filya hatte recht! Und bei Langeweile schläft der Körper langsam ein – und Gähnen weckt ihn auf. "
                 "Auf dem Schneehügel springt das Gähnen von einem zum anderen. Topa sieht es und gähnt, Filya beißt die Zähne zusammen und gähnt, Barsik hört es nur – und gähnt auch! Gähnen ist ansteckend: Man sieht es, hört es oder denkt nur dran, und schon gähnt man selbst. Warum? Das rätseln die Forscher noch. Kleine Kinder stecken sich seltener an als Erwachsene. Gähnt mal vor Mama oder Papa! "
                 "Wer gähnt noch? Katzen, Bären, Vögel und Hunde – und Fische reißen den Mund so weit auf, dass es wie Gähnen aussieht. "
                 "Gutes Benehmen: Beim Gähnen halten wir die Hand vor den Mund – damit keine Fliege reinfliegt! Und eine kleine Träne beim Gähnen ist ganz normal: Wir kneifen die Augen fest zu. "
                 "Rätsel (der Zahnarzt? Nein, das Gähnen!) und das Spiel „Gähnt oder gähnt nicht?“: eine Katze auf dem Sofa, ein Auto im Hof, ein Welpe nach dem Spaziergang, ein Kissen auf dem Bett (Ron irrt sich und tanzt!), Oma, wenn sie ein Märchen vorliest – und Ron, wenn er ins Bett muss. "
                 "Wenn ihr abends gähnt, ist Schlafenszeit: Wir schalten den Bildschirm aus und hören ein Märchen. Im Schlaf wachsen wir und sammeln Kraft! "
                 "Am Abend schleckt Topa Mamas Honig, und seine Pfote klebt fest! Warum ist Honig klebrig?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über das Gähnen: warum wir gähnen, warum es ansteckend ist, warum wir die Hand vor den Mund halten und warum Schlaf wichtig ist.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #gähnen")},
 'fr': {'title': "🥱 ENVIE DE BÂILLER ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 70",
        'desc': ("🥱 C'est le matin. Topa arrive en courant avec un oreiller : « Oh là là, que j'ai sommeil ! » Et Ron bâille, et Filya aussi ! Un seul bâille, et tout le monde bâille ! Pourquoi on bâille ?\n\n"
                 "Trois idées : le bâillement est une balle invisible, et on se la lance (Ron), on a faim (Topa), on a sommeil et on veut se réveiller (Filya). "
                 "Filya lance la balle à Ron, et il ne l'a plus. Mais quand Ron « lance » un bâillement à Topa, il en reste à Ron ! Topa mange le gâteau de maman jusqu'aux oreilles… et il bâille quand même. Ce n'est donc pas la faim. "
                 "Et si, à la maison, il n'y a pas assez d'air ? Dans la cour, il y a de l'air jusqu'au ciel, mais Ron bâille encore. Les savants l'ont testé aussi : ils ont donné plus d'air aux gens, et ils ont bâillé comme avant ! "
                 "Ron bâille tout doucement, et on regarde : la bouche s'ouvre très grand, le cou et les joues s'étirent, il inspire très fort. Un bâillement, c'est une petite gymnastique ! Quand on vient de se réveiller ou qu'on est fatigué, bâiller aide le corps à se réveiller. Filya avait raison ! Et quand on s'ennuie, le corps s'endort, et le bâillement le réveille. "
                 "Sur la butte de neige, le bâillement saute de l'un à l'autre. Topa le voit et bâille, Filya serre les dents et bâille, Barsik l'entend seulement… et il bâille aussi ! Bâiller, c'est contagieux : on le voit, on l'entend ou on y pense, et on bâille. Pourquoi ? Les savants cherchent encore. Les petits attrapent moins le bâillement que les grands. Bâillez devant maman ou papa ! "
                 "Qui d'autre bâille ? Les chats, les ours, les oiseaux et les chiens ; et les poissons ouvrent si grand la bouche qu'on dirait un bâillement. "
                 "La politesse : quand on bâille, on cache sa bouche… pour qu'une mouche n'entre pas ! Et une petite larme, c'est normal : les yeux se ferment fort. "
                 "Des devinettes (le dentiste ? Non, le bâillement !) et le jeu « Ça bâille, ou pas ? » : un chat sur le canapé, une voiture dans la cour, un chiot après la promenade, un oreiller sur le lit (Ron se trompe et danse !), mamie quand elle lit une histoire… et Ron quand il doit dormir. "
                 "Et si vous bâillez le soir, c'est l'heure de dormir : on éteint l'écran et on écoute une histoire. En dormant, on grandit et on prend des forces ! "
                 "Le soir, Topa goûte le miel de maman, et sa patte est collée ! Pourquoi le miel colle ?\n\n"
                 "Un dessin animé éducatif pour enfants sur le bâillement : pourquoi on bâille, pourquoi c'est contagieux, pourquoi on cache sa bouche et pourquoi il est important de dormir.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #bâiller")},
 'ar': {'title': "🥱 هل تريد التثاؤب؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 70",
        'desc': ("🥱 في الصباح يركض توبا ومعه وسادة: كم أشعر بالنعاس! فيتثاءب رون، ثم فيليا! تثاءب واحد، فتثاءب الكل! لماذا نتثاءب؟\n\n"
                 "ثلاث أفكار: التثاؤب كرة خفية نرميها لبعضنا (رون)، نحن جائعون (توبا)، نشعر بالنعاس ونريد أن ننشط (فيليا). "
                 "يرمي فيليا الكرة إلى رون، فلا تبقى معه. لكن رون «يرمي» التثاؤب لتوبا، فيبقى التثاؤب عنده أيضا! ويأكل توبا فطيرة أمه حتى يشبع، وما زال يتثاءب. إذن ليس الجوع هو السبب. "
                 "ربما الهواء قليل في البيت؟ في الفناء هواء يصل إلى السماء، ورون يتثاءب ثانية. جرب العلماء ذلك أيضا: أعطوا الناس هواء أكثر، فتثاءبوا كالعادة! "
                 "يتثاءب رون ببطء والجميع ينظرون: انفتح فمه واسعا، وتمدد عنقه وخداه، وأخذ نفسا عميقا. التثاؤب رياضة صغيرة! حين نستيقظ أو نتعب ينعس الجسم، والتثاؤب ينشطه. فكرة فيليا صحيحة! وحين نمل ينعس الجسم، فيوقظه التثاؤب. "
                 "على تلة الثلج يقفز التثاؤب من واحد إلى آخر: توبا يراه فيتثاءب، وفيليا يشد أسنانه ويتثاءب، وبارسيك يسمعه فقط فيتثاءب أيضا! التثاؤب ينتقل بيننا: تراه أو تسمعه أو تفكر فيه، فتتثاءب. لماذا؟ ما زال العلماء يبحثون عن السبب. وينتقل إلى الصغار أقل من الكبار. تثاءبوا أمام أمكم أو أبيكم، وانظروا ماذا يحدث! "
                 "ومن يتثاءب أيضا؟ القطط والدببة والطيور والكلاب، والسمك يفتح فمه واسعا كأنه يتثاءب. "
                 "من الأدب أن نغطي الفم عند التثاؤب، حتى لا تدخله ذبابة! وإذا نزلت دمعة فهذا طبيعي، لأن التثاؤب يغمض العين بقوة. "
                 "ألغاز (طبيب الأسنان؟ لا، التثاؤب!)، ولعبة «يتثاءب أم لا؟»: قطة على الأريكة، سيارة في الفناء، جرو بعد النزهة، وسادة على السرير (رون يخطئ ويرقص!)، جدتي حين تقرأ حكاية، ورون وقت النوم. "
                 "وإن تثاءبتم مساء فهذا وقت النوم: نطفئ الشاشة ونسمع حكاية. في النوم نكبر ونقوى! "
                 "وفي المساء يلعق توبا عسل أمه، فتلتصق يده! لماذا العسل لزج؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن التثاؤب: لماذا نتثاءب، ولماذا ينتقل بيننا، ولماذا نغطي الفم، ولماذا النوم مهم، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #التثاؤب")},
 'ja': {'title': "🥱 あくび、しちゃう？！ | ねこのバルシク | 子供向けアニメ | 第70話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🥱 あさ。トパが、まくらを、もって、はしってきて、「すごく、ねむたい！」すると、ロンも、フィーリャも、あくび！ひとりが、あくびしたら、みんなも、あくび！どうして、あくびが、でるのでしょう？"
                 "考えは三つ：あくびは、見えない、ボールで、みんなで、なげあう（ロン）、おなかが、すいた（トパ）、ねむくて、しゃきっと、したい（フィーリャ）。"
                 "フィーリャが、ロンに、ボールを、なげると、もう、てには、ない。でも、ロンが、トパに、あくびを「なげて」も、ロンにも、のこってる！トパは、ママの、パイを、たべて、おなか、いっぱい。なのに、あくびが、でる。おなかが、すいたからでは、ありません。"
                 "おうちの、くうきが、たりないの？にわの、くうきは、おそらまで。でも、ロンは、また、あくび。はかせたちも、しらべました。くうきを、たっぷり、あげても、あくびは、おなじでした！"
                 "ロンが、ゆっくり、あくびすると、くちが、おおきく、ひらいて、くびと、ほっぺが、のびて、ふかく、いきを、すいました。あくびは、ちいさな、たいそう！おきた、ばかりや、つかれた、ときは、あくびで、しゃきっと、します。フィーリャの考えが、あたり！つまんない、ときも、ねむくなる、からだを、あくびが、おこしてくれます。"
                 "ゆきの、おかでは、あくびが、つぎつぎ、とんでいきます。トパは、見て、あくび。フィーリャは、歯を、ぎゅっと、かんでも、あくび。バルシクは、きいた、だけで、あくび！あくびは、うつるのです。見たり、きいたり、かんがえたり、するだけで、でちゃう。どうしてかは、はかせたちも、まだ、しらべています。ちいさい、こには、おとなより、うつりにくいのです。ママか、パパの、まえで、あくびしてみてね！"
                 "ほかに、だれが、あくびするの？ねこ、くま、とり、いぬ。おさかなも、くちを、おおきく、あけて、あくびに、そっくり！"
                 "マナー：あくびの、ときは、くちを、かくそう。ハエが、はいらないようにね！なみだが、でても、だいじょうぶ。目が、ぎゅっと、とじるからです。"
                 "なぞなぞ（はいしゃさん？いいえ、あくび！）と、「あくびする？しない？」ゲーム。ソファの、ねこ、にわの、くるま、さんぽの、あとの、こいぬ、ベッドの、まくら（ロンは、まちがえて、おどる！）、おはなしを、よむ、おばあちゃん、そして、ねる、じかんの、ロン。"
                 "よる、あくびが、でたら、ねる、じかん。がめんを、けして、おはなしを、きこう。ねてる、あいだに、おおきく、つよく、なるよ！"
                 "よる、トパが、ママの、はちみつを、なめようと、したら、てが、くっついた！はちみつは、どうして、べたべたなのでしょう？\n\n"
                 "どうして、あくびが、でるのか、どうして、うつるのか、くちを、かくす、マナー、そして、ねることの、たいせつさを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #あくび")},
 'tr': {'title': "🥱 ESNEYESİN Mİ GELDİ?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 70",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🥱 Sabah Topa yastığıyla koşarak geliyor: “Of, çok uykum var!” Ron esniyor, Filya da esniyor! Biri esnedi, herkes esniyor! Neden esneriz?\n\n"
                 "Üç tahmin: esneme görünmez bir top, onu birbirimize atıyoruz (Ron), karnımız aç (Topa), uykuluyuz ve canlanmak istiyoruz (Filya). "
                 "Filya topu Ron'a atıyor, top artık onda değil. Ron Topa'ya esneme “atıyor”, ama esneme Ron'da da kalıyor! Topa annesinin böreğini yiyip doyuyor, ama yine esniyor. Demek açlıktan değil. "
                 "Belki evde hava az? Bahçe ta göğe kadar hava dolu, ama Ron yine esniyor. Bilim insanları bunu da denedi: bol hava verdiler, insanlar yine esnedi! "
                 "Ron yavaş yavaş esniyor, herkes bakıyor: ağzı kocaman açılıyor, boynu ve yanakları geriliyor, derin nefes alıyor. Esneme küçük bir jimnastik gibi! Yeni uyanınca ya da yorulunca esneme uykulu vücudu canlandırır. Filya'nın tahmini doğru! Sıkılınca da vücut uykuya dalar, esneme onu uyandırır. "
                 "Karlı tepede esneme birinden öbürüne zıplıyor. Topa görüp esniyor, Filya dişlerini sıkıyor ama yine esniyor, Barsik sadece duyuyor ve o da esniyor! Esneme bulaşıcıdır: görürsün, duyarsın ya da düşünürsün, sen de esnersin. Neden böyle, bilim insanları hâlâ araştırıyor. Küçüklere, büyüklere göre daha az bulaşır. Annenizin ya da babanızın yanında esneyin, bakın ne olacak! "
                 "Başka kim esner? Kediler, ayılar, kuşlar ve köpekler. Balıklar da ağzını kocaman açar, esnemeye çok benzer. "
                 "Kibarlık: esnerken ağzımızı kapatırız, sinek girmesin diye! Esnerken gözden yaş gelmesi normaldir, çünkü gözlerimiz sıkıca kapanır. "
                 "Bilmeceler (diş doktoru mu? Hayır, esneme!) ve “Esner mi, esnemez mi?” oyunu: kanepedeki kedi, bahçedeki araba, gezmeden dönen yavru köpek, yataktaki yastık (Ron yanılıyor ve dans ediyor!), masal okuyan büyükanne ve uyku vaktinde Ron. "
                 "Akşam esniyorsanız uyku vaktidir: ekranı kapatırız, masal dinleriz. Uykuda büyür, güçleniriz! "
                 "Akşam Topa annesinin balını yalamak istiyor, ama patisi yapışıyor! Bal neden yapışkan?\n\n"
                 "Esneme hakkında sevimli, eğitici bir çizgi film: neden esneriz, esneme neden bulaşıcıdır, neden ağzımızı kapatırız ve uyku neden önemlidir.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #esneme")},
 'id': {'title': "🥱 INGIN MENGUAP?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 70",
        'desc': ("🥱 Pagi hari. Topa berlari masuk membawa bantal: “Aduh, aku ngantuk sekali!” Ron menguap, Filya juga menguap! Satu menguap, semua ikut menguap! Kenapa kita menguap?\n\n"
                 "Tiga tebakan: menguap itu bola tak terlihat, kita saling lempar (Ron), kita lapar (Topa), kita ngantuk dan ingin segar lagi (Filya). "
                 "Filya melempar bola ke Ron, dan bolanya tidak ada lagi padanya. Tapi waktu Ron “melempar” menguap ke Topa, Ron masih menguap juga! Topa makan kue buatan ibu sampai kenyang — tapi tetap menguap. Jadi bukan karena lapar. "
                 "Jangan-jangan udara di rumah kurang? Di halaman udaranya sampai ke langit, tapi Ron menguap lagi. Ilmuwan juga sudah mengecek: orang-orang diberi udara lebih, tapi mereka tetap menguap! "
                 "Ron menguap pelan-pelan, dan semua melihat: mulutnya terbuka lebar, leher dan pipinya meregang, dia tarik napas dalam sekali. Menguap itu seperti olahraga kecil! Waktu baru bangun atau lelah, menguap membuat badan segar. Tebakan Filya betul! Kalau bosan, badan mulai tertidur — dan menguap membangunkannya. "
                 "Di bukit salju, menguap melompat dari satu ke yang lain. Topa melihat lalu menguap, Filya merapatkan gigi tapi tetap menguap, Barsik cuma mendengar — dan ikut menguap! Menguap itu menular: melihat, mendengar, atau membayangkan saja, kita ikut menguap. Kenapa begitu? Ilmuwan masih menelitinya. Anak kecil lebih jarang tertular daripada orang dewasa. Coba menguap di depan ibu atau ayah! "
                 "Siapa lagi yang menguap? Kucing, beruang, burung, dan anjing. Ikan juga membuka mulut lebar, mirip sekali dengan menguap. "
                 "Sopan santun: kalau menguap, tutup mulut — supaya lalat tidak masuk! Kalau keluar air mata, itu biasa: mata kita terpejam kuat. "
                 "Teka-teki (dokter gigi? Bukan, menguap!) dan permainan “Menguap atau tidak?”: kucing di sofa, mobil di halaman, anak anjing habis jalan-jalan, bantal di kasur (Ron salah dan harus menari!), nenek yang baca dongeng — dan Ron waktu jam tidur. "
                 "Kalau malam menguap, waktunya tidur: layar dimatikan, lalu dengar dongeng. Saat tidur kita tumbuh dan jadi kuat! "
                 "Malam hari, Topa mau menjilat madu ibu, dan tangannya lengket! Kenapa madu lengket?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang menguap: kenapa kita menguap, kenapa menular, kenapa mulut ditutup, dan kenapa tidur itu penting.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
