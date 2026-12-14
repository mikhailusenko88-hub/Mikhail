# Названия и описания серии 63 «Кто отвечает в пустой комнате?!» на 10 языках для YouTube (14.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское (схема из заметки 12.12 «названия и запас»): «🪣 ВЕДРО ОТВЕЧАЕТ?! Почему бывает эхо | Кот Барсик | Новая серия 63».
#   В названиях на языках — картинка-удивление «ВЕДРО ОТВЕЧАЕТ?!» на языке, дальше как в yt62.py (бренд | главный запрос | «серия» N), как делает trTitle (lang_lib.js):
#   пояснение «Почему бывает эхо» в названия других языков не входит. ja — «？！», ar — «؟!», fr — пробел перед «?!», es — «¿…?!».
#   Картинка: THE BUCKET ANSWERS?! / ¿EL BALDE RESPONDE?! / O BALDE RESPONDE?! / बाल्टी जवाब देती है?! / DER EIMER ANTWORTET?! /
#   LE SEAU RÉPOND ?! / الدلو يجيب؟! / バケツが、こたえる？！ / KOVA CEVAP VERİYOR?! / EMBER MENJAWAB?!
# Вид — как yt62.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос серии — как в конце 62 (tr62.py) и в tr63.py, в первом абзаце описания:
#   Who answers in an empty room? / ¿Quién responde en un cuarto vacío? / Quem responde no quarto vazio? / ख़ाली कमरे में कौन जवाब देता है? / Wer antwortet im leeren Zimmer? /
#   Qui répond dans une pièce vide ? / من يجيب في الغرفة الفارغة؟ / からっぽの、へやで、だれが、こたえるの？ (в описании — …こたえるのでしょう？, как в yt62) / Boş odada kim cevap verir? /
#   Siapa yang menjawab di kamar kosong?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; завязка с вопросом — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, завязка, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr63.py: эхо = echo / eco / eco / गूँज / Echo / écho / الصدى / こだま / yankı / gema; ведро = bucket / balde / balde / बाल्टी / Eimer / seau / الدلو / バケツ / kova / ember;
#   зов «Ау!» = Hello! / ¡Hola! / Alô! / हैलो! / Hallo! / Coucou ! / يا هوو! / おーい！ / Hey, kim var? / Halo!; звук = sound / sonido / som / आवाज़ / Schall / son / الصوت / 音 / ses / suara;
#   невидимка = someone invisible / un invisible / um invisível / कोई अदृश्य / ein Unsichtbarer / un invisible / مخلوق خفي / とうめいにんげん / görünmez biri / makhluk tak kelihatan;
#   игра «Будет эхо или не будет?» — как в tr63.py. Пятый хэштег в 60–62 был про зиму (тема серии), здесь — про эхо (#echo, #eco, #गूँज, #écho, #الصدى, #こだま, #yankı).
# Безопасность — как в репликах: в ухо не кричим (громкий звук бьёт по ушкам, больно); рядом с малышами громко не кричим; кричать можно только в беде, чтобы позвать на помощь;
#   в пещеры и пустые дома одни не ходим (темно, можно споткнуться, упасть, заблудиться), только со взрослыми — мамой, папой или воспитателем.
# Последний вопрос — название следующей серии: Why do cats purr? / ¿Por qué ronronean los gatos? / Por que os gatos ronronam? / बिल्लियाँ घुर-घुर क्यों करती हैं? /
#   Warum schnurren Katzen? / Pourquoi les chats ronronnent ? / لماذا تخرخر القطط؟ / ねこは、どうして、ゴロゴロ、いうの？ / Kediler neden mırlar? / Kenapa kucing mendengkur?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt63.py печатает обе длины; 🪣 — 1 знак по len() и 2 в UTF-16). Картинка короткая — номер серии влез во всех 10 языках.
YT = {
 'en': {'title': "🪣 THE BUCKET ANSWERS?! | Barsik the Cat | Cartoon for Kids | Episode 63",
        'desc': ("🪣 Topa runs to Barsik — and falls! Boom! Ron picks up a bucket and calls into it: “Hello!” And the bucket answers quietly: “Hello…” Who answers in an empty room?\n\n"
                 "Three guesses: someone invisible is hiding there and teasing (Ron), it's a parrot, because parrots repeat everything (Topa), the voice got lost and came back (Filya). "
                 "Ron asks the invisible one: “Who are you?” — and only his own words come back: an invisible one would say his name. There's no parrot on the cupboard, under the table or on the window, and a parrot talks in its own funny, squeaky voice, but the bucket answered in Ron's voice, only quieter. "
                 "In the room nobody answers. Barsik becomes a hard wall, and the ball bounces right back to Ron; soft Topa becomes a pillow and catches it. Sound works the same way: it flies like a ball, hits a hard wall and bounces back into your ears. That's an echo — a sound that came back. Filya was almost right: the voice didn't get lost, it bounced off the wall like a ball. And sound flies faster than Ron runs! "
                 "Why is our room so quiet? The soft sofa, the fluffy rug, the curtains and the teddy bear catch the sound, and Ron's Hello into a pillow is barely heard. An empty room has only bare walls and a bare floor, so the sound bounces back and forth: an empty room is like a huge empty bucket. "
                 "Outside after a snowfall it's very quiet: soft, fluffy snow catches sound. The echo lives in the mountains among hard rocks (and answers late, because the sound has far to fly), under a big bridge, in a long empty tunnel and in a cave. A mitten in the bucket would catch the sound too. "
                 "Staying safe: we never shout into someone's ear — a loud sound hits your ears like a ball and hurts; we don't shout near little babies; you can shout only when you're in trouble, to call for help. We never go into caves or empty houses alone — it's dark, you can trip and fall or get lost; only with grown-ups: mom, dad or your teacher. "
                 "Riddles about the echo and the game “Will there be an echo or not?”. "
                 "In the evening, Ron hugs Barsik — and something rumbles inside him like a tiny motor! "
                 "And why do cats purr?\n\n"
                 "A kind educational cartoon for kids about sound, the echo, hard and soft things, and staying safe.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #echo #learningforkids")},
 'es': {'title': "🪣 ¿EL BALDE RESPONDE?! | Barsik el Gato | Dibujos animados para niños | Episodio 63",
        'desc': ("🪣 Topa corre hacia Barsik… ¡y se cae! ¡Pum! Ron toma un balde y llama adentro: «¡Hola!». Y el balde responde bajito: «Hola…». ¿Quién responde en un cuarto vacío?\n\n"
                 "Tres ideas: ahí se esconde un invisible que se burla (Ron), es un loro, porque los loros repiten todo (Topa), la voz se perdió y volvió (Filya). "
                 "Ron le pregunta al invisible: «¿Quién eres?», y solo vuelven sus propias palabras: un invisible diría su nombre. No hay loro en el armario, ni bajo la mesa, ni en la ventana; además, el loro tiene su propia voz, chistosa y chillona, y el balde respondió con la voz de Ron, pero más bajito. "
                 "En el cuarto nadie responde. Barsik es una pared dura, y la pelota rebota hacia Ron; Topa, blandito, es una almohada y la atrapa. Con el sonido pasa igual: vuela como una pelota, choca con la pared dura y vuelve a tus orejas. Eso es el eco: un sonido que vuelve. Filya casi acertó: la voz no se perdió, rebotó en la pared como una pelota. ¡Y el sonido vuela más rápido que Ron! "
                 "¿Por qué en nuestro cuarto hay silencio? El sofá blando, la alfombra, las cortinas y el osito atrapan el sonido, y el «¡Hola!» de Ron en la almohada casi no se oye. En un cuarto vacío solo hay paredes y piso, y el sonido rebota de un lado a otro: un cuarto vacío es como un balde vacío, pero enorme. "
                 "Afuera, después de una nevada, hay mucho silencio: la nieve blanda y esponjosa atrapa el sonido. El eco vive en las montañas, entre rocas duras (y responde tarde, porque el sonido vuela lejos), bajo un puente grande, en un túnel largo y vacío y en una cueva. Un guante en el balde también atraparía el sonido. "
                 "Para cuidarnos: en el oído no se grita, porque un sonido fuerte golpea las orejas como una pelota y duele; cerca de los bebés no gritamos; gritar se puede solo en peligro, para pedir ayuda. A cuevas y casas vacías no vamos solos: está oscuro, te puedes tropezar, caer o perder; solo con un adulto: mamá, papá o la maestra. "
                 "Adivinanzas sobre el eco y el juego «¿Hay eco o no hay eco?». "
                 "Por la tarde, Ron abraza a Barsik… ¡y algo ronronea dentro de él como un motorcito! "
                 "¿Y por qué ronronean los gatos?\n\n"
                 "Dibujos animados educativos para niños sobre el sonido, el eco, lo duro y lo blando, y cómo cuidarse.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #eco #niños")},
 'pt': {'title': "🪣 O BALDE RESPONDE?! | Barsik o Gato | Desenho animado infantil | Episódio 63",
        'desc': ("🪣 O Topa corre até o Barsik — e cai! Bum! O Ron pega um balde e chama lá dentro: “Alô!” E o balde responde baixinho: “Alô…” Quem responde no quarto vazio?\n\n"
                 "Três palpites: tem um invisível escondido lá, imitando (Ron), é um papagaio, porque papagaio repete tudo (Topa), a voz se perdeu e voltou (Filya). "
                 "O Ron pergunta ao invisível: “Quem é você?” — e só voltam as palavras dele: um invisível diria o nome. Não tem papagaio no armário, embaixo da mesa nem na janela; e o papagaio tem a voz dele, engraçada e esganiçada, mas o balde respondeu com a voz do Ron, só que mais baixinho. "
                 "No quarto ninguém responde. O Barsik vira uma parede dura, e a bola volta para o Ron; o Topa, macio, vira almofada e pega a bola. Com o som é igual: ele voa que nem bola, bate na parede dura e volta para as orelhinhas. Isso é o eco: o som que voltou. O Filya quase acertou: a voz não se perdeu, ela quicou na parede, que nem bola. E o som voa mais rápido que o Ron corre! "
                 "Por que o nosso quarto é silencioso? O sofá macio, o tapete fofinho, as cortinas e o ursinho pegam o som, e o Alô do Ron na almofada mal dá para ouvir. No quarto vazio só tem parede e chão, e o som vai e volta: o quarto vazio é que nem um balde vazio, só que enorme. "
                 "Lá fora, depois que neva, fica tudo quietinho: a neve macia e fofinha pega o som. O eco mora nas montanhas, entre rochas duras (e responde atrasado, porque o som voa longe), embaixo de uma ponte grande, num túnel comprido e vazio e numa caverna. Uma luva no balde também pegaria o som. "
                 "Para se cuidar: no ouvido não se grita — som alto bate na orelha que nem bola e dói; perto de bebê a gente não grita; só pode gritar quando está em perigo, para pedir ajuda. Em caverna e casa vazia a gente não vai sozinho: é escuro, dá para tropeçar, cair e se perder; só com um adulto — a mamãe, o papai ou a professora. "
                 "Adivinhas sobre o eco e a brincadeira “Tem eco ou não tem?”. "
                 "De noitinha, o Ron abraça o Barsik — e alguma coisa ronca dentro dele, que nem um motorzinho! "
                 "E por que os gatos ronronam?\n\n"
                 "Desenho educativo para crianças sobre o som, o eco, o duro e o macio, e como se cuidar.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #eco")},
 'hi': {'title': "🪣 बाल्टी जवाब देती है?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 63",
        'desc': ("🪣 टोपा बार्सिक की ओर दौड़ता है — और गिर जाता है! धप! रॉन बाल्टी उठाकर उसमें पुकारता है: “हैलो!” और बाल्टी धीरे से जवाब देती है: “हैलो…” ख़ाली कमरे में कौन जवाब देता है?\n\n"
                 "तीन अंदाज़े: वहाँ कोई अदृश्य छुपा है और चिढ़ा रहा है (रॉन), ये तोता है, क्योंकि तोते सब दोहराते हैं (टोपा), आवाज़ रास्ता भूलकर लौट आई (फ़िल्या)। "
                 "रॉन अदृश्य से पूछता है: “तुम कौन?” — और बस उसी के शब्द लौटते हैं: अदृश्य अपना नाम बताता। अलमारी पर, मेज़ के नीचे और खिड़की पर कोई तोता नहीं; और तोते की अपनी मज़ेदार, खरखरी आवाज़ होती है, पर बाल्टी ने रॉन की आवाज़ में जवाब दिया, बस धीरे से। "
                 "कमरे में कोई जवाब नहीं देता। बार्सिक सख़्त दीवार बनता है, और गेंद उछलकर रॉन के पास लौट आती है; नरम टोपा तकिया बनकर गेंद पकड़ लेता है। आवाज़ भी ऐसी ही है: गेंद की तरह उड़ती है, सख़्त दीवार से टकराकर कानों में लौट आती है। यही गूँज है — वो आवाज़, जो लौट आई। फ़िल्या लगभग सही था: आवाज़ भटकी नहीं, वो गेंद की तरह दीवार से लौटी। और आवाज़ रॉन के दौड़ने से भी तेज़ उड़ती है! "
                 "हमारा कमरा शांत क्यों है? नरम सोफ़ा, रोएँदार कालीन, पर्दे और टेडी बियर आवाज़ पकड़ लेते हैं, और तकिये में रॉन का हैलो मुश्किल से सुनाई देता है। ख़ाली कमरे में बस दीवारें और फ़र्श हैं, और आवाज़ इधर-उधर उछलती है: ख़ाली कमरा ख़ाली बाल्टी जैसा है, बस बहुत बड़ा। "
                 "बर्फ़बारी के बाद बाहर एकदम शांत होता है: नरम, रोएँदार बर्फ़ आवाज़ पकड़ लेती है। गूँज पहाड़ों की सख़्त चट्टानों में रहती है (और देर से जवाब देती है — आवाज़ को दूर उड़ना होता है), बड़े पुल के नीचे, लंबी ख़ाली सुरंग में और गुफा में। बाल्टी में दस्ताना रखें, तो वो भी आवाज़ पकड़ लेगा। "
                 "सुरक्षा: कान में नहीं चिल्लाते — तेज़ आवाज़ कानों पर गेंद की तरह लगती है और दर्द होता है; छोटे बच्चों के पास ज़ोर से नहीं चिल्लाते; चिल्लाना सिर्फ़ मुसीबत में ठीक है, मदद बुलाने के लिए। गुफाओं और ख़ाली घरों में अकेले नहीं जाते — वहाँ अँधेरा है, ठोकर खाकर गिर सकते हैं या रास्ता भटक सकते हैं; सिर्फ़ बड़ों के साथ: मम्मी, पापा या टीचर के साथ। "
                 "गूँज की पहेलियाँ और खेल “गूँज होगी या नहीं?”। "
                 "शाम को रॉन बार्सिक को गले लगाता है — और उसके अंदर कुछ छोटी मोटर की तरह घुरघुराता है! "
                 "और बिल्लियाँ घुर-घुर क्यों करती हैं?\n\n"
                 "आवाज़, गूँज, सख़्त और नरम चीज़ों और सुरक्षा के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #गूँज")},
 'de': {'title': "🪣 DER EIMER ANTWORTET?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 63",
        'desc': ("🪣 Topa rennt zu Barsik – und fällt hin! Plumps! Ron nimmt einen Eimer und ruft hinein: „Hallo!“ Und der Eimer antwortet leise: „Hallo …“ Wer antwortet im leeren Zimmer?\n\n"
                 "Drei Ideen: Da versteckt sich ein Unsichtbarer, der ihn ärgert (Ron), es ist ein Papagei, denn Papageien sprechen alles nach (Topa), die Stimme hat sich verlaufen und ist zurückgekommen (Filya). "
                 "Ron fragt den Unsichtbaren: „Wer bist du?“ – und nur seine eigenen Worte kommen zurück: Ein Unsichtbarer würde seinen Namen sagen. Kein Papagei auf dem Schrank, unter dem Tisch oder am Fenster; außerdem hat ein Papagei seine eigene, lustige, krächzende Stimme, aber der Eimer antwortete mit Rons Stimme, nur leiser. "
                 "Im Zimmer antwortet keiner. Barsik ist eine harte Wand, und der Ball springt zu Ron zurück; der weiche Topa ist ein Kissen und fängt ihn. Mit dem Schall ist es genauso: Er fliegt wie ein Ball, prallt an der harten Wand ab und kommt zurück in die Ohren. Das ist das Echo – Schall, der zurückkommt. Filya hatte fast recht: Die Stimme hat sich nicht verlaufen, sie prallte von der Wand ab wie ein Ball. Und der Schall ist schneller, als Ron rennt! "
                 "Warum ist es in unserem Zimmer so still? Das weiche Sofa, der flauschige Teppich, die Vorhänge und der Teddy fangen den Schall, und Rons Hallo ins Kissen ist kaum zu hören. Im leeren Zimmer gibt es nur kahle Wände und Boden, und der Schall springt hin und her: Ein leeres Zimmer ist wie ein riesiger leerer Eimer. "
                 "Draußen ist es nach dem Schneefall ganz still: Weicher, flauschiger Schnee fängt den Schall. Das Echo wohnt in den Bergen zwischen harten Felsen (und kommt später, weil der Schall weit fliegt), unter einer großen Brücke, in einem langen, leeren Tunnel und in einer Höhle. Ein Handschuh im Eimer würde den Schall auch fangen. "
                 "Sicherheit: Ins Ohr schreien wir nicht – lauter Schall trifft die Ohren wie ein Ball und tut weh; neben Babys schreien wir nicht; schreien darf man nur in Not, um Hilfe zu rufen. In Höhlen und leere Häuser gehen wir nicht allein – dort ist es dunkel, man kann stolpern, hinfallen oder sich verlaufen; nur mit Erwachsenen: Mama, Papa oder der Erzieherin. "
                 "Rätsel über das Echo und das Spiel „Gibt es ein Echo oder nicht?“. "
                 "Am Abend umarmt Ron Barsik – und in Barsik brummt etwas wie ein kleiner Motor! "
                 "Und warum schnurren Katzen?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Schall, das Echo, Hartes und Weiches und Sicherheit.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #echo")},
 'fr': {'title': "🪣 LE SEAU RÉPOND ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 63",
        'desc': ("🪣 Topa court vers Barsik… et il tombe ! Boum ! Ron prend un seau et appelle dedans : « Coucou ! » Et le seau répond tout bas : « Coucou… » Qui répond dans une pièce vide ?\n\n"
                 "Trois idées : un invisible se cache là et se moque de lui (Ron), c'est un perroquet, parce que les perroquets répètent tout (Topa), la voix s'est perdue, puis elle est revenue (Filya). "
                 "Ron demande à l'invisible : « Tu es qui ? » — et seuls ses propres mots reviennent : un invisible dirait son nom. Pas de perroquet sur l'armoire, sous la table ni sur la fenêtre ; en plus, un perroquet a sa propre voix, drôle et grinçante, mais le seau a répondu avec la voix de Ron, en plus doux. "
                 "Dans la pièce, personne ne répond. Barsik devient un mur tout dur, et la balle rebondit vers Ron ; Topa, tout mou, devient un coussin et l'attrape. Avec le son, c'est pareil : il vole comme une balle, rebondit sur le mur dur et revient dans les oreilles. C'est ça, l'écho : un son qui revient. Filya avait presque raison : la voix ne s'est pas perdue, elle a rebondi sur le mur, comme une balle. Et le son va plus vite que Ron quand il court ! "
                 "Pourquoi notre pièce est-elle si calme ? Le canapé tout mou, le tapis tout doux, les rideaux et le nounours attrapent le son, et le coucou de Ron dans le coussin s'entend à peine. Dans une pièce vide, il n'y a que des murs et un sol nus, et le son rebondit d'un mur à l'autre : une pièce vide, c'est comme un énorme seau vide. "
                 "Dehors, après la neige, tout est très calme : la neige molle et toute douce attrape le son. L'écho habite dans la montagne, entre les rochers durs (et il répond en retard, car le son vole loin), sous un grand pont, dans un long tunnel vide et dans une grotte. Une moufle dans le seau attraperait le son, elle aussi. "
                 "Les règles de sécurité : on ne crie pas dans l'oreille — un son fort tape les oreilles comme une balle et fait mal ; près des petits, on ne crie pas fort ; on peut crier seulement en cas de danger, pour appeler à l'aide. On ne va pas seul dans les grottes et les maisons vides : il fait noir, on peut trébucher, tomber ou se perdre ; seulement avec un adulte : maman, papa ou la maîtresse. "
                 "Des devinettes sur l'écho, et le jeu « De l'écho, ou pas ? ». "
                 "Le soir, Ron fait un câlin à Barsik… et quelque chose ronronne dans Barsik, comme un petit moteur ! "
                 "Et pourquoi les chats ronronnent ?\n\n"
                 "Un dessin animé éducatif pour enfants sur le son, l'écho, ce qui est dur et ce qui est mou, et les règles de sécurité.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #écho")},
 'ar': {'title': "🪣 الدلو يجيب؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 63",
        'desc': ("🪣 توبا يركض إلى بارسيك… فيقع! بوم! رون يأخذ دلوا وينادي فيه: يا هوو! فيجيب الدلو بهدوء: يا هوو… من يجيب في الغرفة الفارغة؟\n\n"
                 "ثلاث أفكار: مخلوق خفي يختبئ هناك ويقلده (رون)، إنه ببغاء لأن الببغاء يكرر كل شيء (توبا)، الصوت ضل طريقه ثم عاد (فيليا). "
                 "رون يسأل الخفي: من أنت؟ فلا تعود إلا كلماته هو، والخفي كان سيقول اسمه. لا ببغاء على الخزانة ولا تحت الطاولة ولا على النافذة، والببغاء يتكلم بصوته المضحك الخشن، أما الدلو فأجاب بصوت رون لكن أخفض. "
                 "في الغرفة لا يجيب أحد. بارسيك يصير حائطا صلبا فترتد الكرة إلى رون، وتوبا الطري يصير وسادة ويمسكها. والصوت كذلك: يطير مثل الكرة، يصطدم بالحائط الصلب ويعود إلى الأذنين. هذا هو الصدى: صوت عاد إلينا. فيليا كان على حق تقريبا: الصوت لم يضل، بل ارتد عن الحائط مثل الكرة. والصوت أسرع من ركض رون! "
                 "لماذا غرفتنا هادئة؟ الأريكة الطرية والسجادة الناعمة والستائر والدبدوب تمسك الصوت، ونداء رون في الوسادة بالكاد يسمع. في الغرفة الفارغة جدران وأرض فقط، فيرتد الصوت هنا وهناك: الغرفة الفارغة مثل دلو فارغ ضخم. "
                 "في الخارج بعد تساقط الثلج هدوء تام: الثلج الطري الناعم يمسك الصوت. الصدى يعيش في الجبال بين الصخور الصلبة (ويتأخر، لأن الصوت يطير بعيدا)، وتحت الجسر الكبير، وفي النفق الطويل الفارغ، وفي الكهف. والقفاز في الدلو يمسك الصوت أيضا. "
                 "السلامة: لا نصرخ في الأذن، فالصوت العالي يضرب الأذنين مثل الكرة ويؤلمهما؛ ولا نصرخ قرب الصغار؛ ونصرخ فقط عند الخطر لنطلب المساعدة. لا ندخل الكهوف والبيوت الفارغة وحدنا: هناك ظلام، وقد نتعثر ونسقط أو نضيع؛ نذهب مع الكبار فقط: الأم أو الأب أو المعلمة. "
                 "ألغاز عن الصدى، ولعبة «يكون صدى أم لا يكون؟». "
                 "في المساء يعانق رون بارسيك… فيهدر شيء داخله مثل محرك صغير! "
                 "ولماذا تخرخر القطط؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الصوت والصدى والصلب والطري، وقواعد السلامة، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الصدى")},
 'ja': {'title': "🪣 バケツが、こたえる？！ | ねこのバルシク | 子供向けアニメ | 第63話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🪣 トパが、バルシクのところへ、はしってきて、ドスン！ロンが、バケツに、「おーい！」と、よぶと、バケツが、ちいさな、こえで、「おーい…」と、こたえた！からっぽの、へやで、だれが、こたえるのでしょう？ "
                 "考えは三つ：とうめいにんげんが、かくれて、からかってる（ロン）、なんでも、まねする、オウムかも（トパ）、こえが、まいごに、なって、もどってきた（フィーリャ）。"
                 "ロンが、「きみは、だれ？」と、きくと、もどってくるのは、ロンの、ことばだけ。とうめいにんげんなら、なまえを、いうはずです。たなにも、テーブルの下にも、まどにも、オウムは、いません。それに、オウムは、じぶんの、キーキーごえで、しゃべるけど、バケツは、ロンの、こえで、ちいさく、こたえました。"
                 "へやでは、だれも、こたえません。バルシクが、かたい、かべに、なると、ボールは、ロンに、はねかえります。やわらかい、トパは、クッションに、なって、ボールを、とります。音も、おなじ。ボールみたいに、とんで、かたい、かべで、はねかえり、みみに、もどってくる。これが、こだま、もどってきた、音です。フィーリャも、おしい！こえは、まいごじゃなくて、かべで、はねかえったのです。音は、ロンより、ずっと、はやい！"
                 "どうして、ぼくたちの、へやは、しずかなの？やわらかい、ソファ、ふわふわの、じゅうたん、カーテン、くまさんが、音を、とるから。クッションに、いった、ロンの、おーいは、ほとんど、きこえません。からっぽの、へやには、かべと、ゆかしか、ないので、音が、あっちこっち、はねかえる。からっぽの、へやは、大きな、からっぽの、バケツと、おなじです。"
                 "雪が、ふった、あとの、そとは、しーんと、しずか。ふわふわの、雪が、音を、とるから。こだまが、すんでいるのは、かたい、いわの、やま（音が、とおくまで、とぶので、おくれて、こたえます）、大きな、はしの下、ながい、トンネル、どうくつ。バケツに、てぶくろを、入れても、音を、とります。"
                 "あんぜんも、だいじ：みみに、さけばないこと。大きな、音は、ボールみたいに、みみに、あたって、いたいよ。ちいさい子の、そばでも、さけばない。さけんで、いいのは、こまった、ときだけ、たすけを、よぶとき。どうくつや、からっぽの、いえには、こどもだけで、行かないでね。くらくて、つまずいて、ころんだり、まいごに、なったりするから。おとなと、いっしょだけ、ママか、パパか、せんせいと。"
                 "こだまの、なぞなぞと、「こだま、する？しない？」ゲーム。"
                 "ゆうがた、ロンが、バルシクを、ぎゅっと、すると、バルシクの、中で、なにかが、モーターみたいに、ゴロゴロ！"
                 "では、ねこは、どうして、ゴロゴロ、いうのでしょう？\n\n"
                 "音や、こだま、かたい、ものと、やわらかい、もの、そして、あんぜんを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #こだま")},
 'tr': {'title': "🪣 KOVA CEVAP VERİYOR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 63",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🪣 Topa Barsik'e koşuyor ve düşüyor! Güm! Ron bir kova alıp içine sesleniyor: “Hey, kim var?” Kova da kısık bir sesle cevap veriyor: “Hey, kim var…” Boş odada kim cevap verir?\n\n"
                 "Üç tahmin: orada görünmez biri saklanıp dalga geçiyor (Ron), bu bir papağan, çünkü papağanlar her şeyi tekrarlar (Topa), ses yolunu kaybedip geri döndü (Filya). "
                 "Ron görünmeze “Sen kimsin?” diye soruyor ve sadece kendi sözleri geri dönüyor: görünmez biri adını söylerdi. Dolapta, masanın altında, pencerede papağan yok; üstelik papağan kendi komik, cırlak sesiyle konuşur, kova ise Ron'un sesiyle, daha kısık cevap verdi. "
                 "Odada kimse cevap vermiyor. Barsik sert bir duvar oluyor ve top Ron'a geri sekiyor; yumuşak Topa yastık olup topu yakalıyor. Ses de öyle: top gibi uçar, sert duvara çarpar ve kulaklarımıza geri döner. İşte yankı bu, geri dönen ses. Filya neredeyse bildi: ses kaybolmadı, top gibi duvardan geri sekti. Ses, Ron'un koşmasından da hızlı! "
                 "Odamız neden sessiz? Yumuşak kanepe, tüylü halı, perdeler ve oyuncak ayı sesi yakalar; Ron'un yastığa seslenmesi zar zor duyulur. Boş odada sadece çıplak duvarlar ve zemin var, ses oraya buraya seker: boş oda, kocaman boş bir kova gibidir. "
                 "Dışarıda kar yağınca her yer sessiz mi sessiz olur: yumuşak, pofuduk kar sesi yakalar. Yankı dağlarda sert kayalar arasında yaşar (ve geç cevap verir, çünkü ses uzağa uçar), büyük bir köprünün altında, uzun boş bir tünelde ve mağarada. Kovaya eldiven koyarsak o da sesi yakalar. "
                 "Güvenlik: kulağa bağırılmaz, yüksek ses kulağa top gibi çarpar ve acıtır; bebeklerin yanında bağırmayız; sadece dertteyken, yardım çağırmak için bağırırız. Mağaralara ve boş evlere yalnız gitmeyiz: orası karanlıktır, takılıp düşebilir ya da kaybolabilirsin; sadece büyüklerle, annenle, babanla ya da öğretmeninle. "
                 "Yankı hakkında bilmeceler ve “Yankı olur mu, olmaz mı?” oyunu. "
                 "Akşam Ron, Barsik'e sarılıyor ve Barsik'in içinden küçük bir motor gibi bir ses geliyor! "
                 "Peki kediler neden mırlar?\n\n"
                 "Ses, yankı, sert ve yumuşak şeyler ve güvenlik hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #yankı")},
 'id': {'title': "🪣 EMBER MENJAWAB?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 63",
        'desc': ("🪣 Topa berlari ke Barsik — lalu jatuh! Buk! Ron mengambil ember dan memanggil ke dalamnya: “Halo!” Embernya menjawab pelan: “Halo…” Siapa yang menjawab di kamar kosong?\n\n"
                 "Tiga tebakan: ada makhluk tak kelihatan yang bersembunyi dan meniru (Ron), itu burung beo, karena burung beo suka meniru (Topa), suaranya tersesat lalu kembali (Filya). "
                 "Ron bertanya: “Kamu siapa?” — dan yang kembali hanya kata-katanya sendiri: makhluk itu pasti bilang namanya. Di lemari, di bawah meja, dan di jendela tidak ada burung beo; lagi pula, burung beo bicara dengan suaranya sendiri yang lucu dan melengking, sedangkan ember menjawab dengan suara Ron, hanya lebih pelan. "
                 "Di kamar tidak ada yang menjawab. Barsik jadi dinding keras, dan bola memantul kembali ke Ron; Topa yang empuk jadi bantal dan menangkap bola. Suara juga begitu: terbang seperti bola, menabrak dinding keras, lalu kembali ke telinga. Itulah gema: suara yang kembali. Tebakan Filya hampir betul: suaranya tidak tersesat, tapi memantul dari dinding seperti bola. Dan suara lebih cepat dari Ron berlari! "
                 "Kenapa kamar kita sepi? Sofa empuk, karpet lembut, tirai, dan boneka beruang menangkap suara, dan halo Ron ke bantal hampir tidak terdengar. Di kamar kosong hanya ada dinding dan lantai, jadi suara memantul bolak-balik: kamar kosong seperti ember kosong yang besar sekali. "
                 "Di luar, habis salju turun, sepi sekali: salju yang lembut menangkap suara. Gema tinggal di gunung di antara tebing batu yang keras (dan menjawab terlambat, karena suaranya terbang jauh), di bawah jembatan besar, di terowongan panjang yang kosong, dan di gua. Sarung tangan di dalam ember juga menangkap suara. "
                 "Aturan aman: jangan teriak di telinga — suara keras memukul telinga seperti bola dan sakit; di dekat adik bayi juga jangan teriak; teriak hanya boleh saat bahaya, untuk minta tolong. Ke gua dan rumah kosong jangan pergi sendiri: di sana gelap, bisa tersandung, jatuh, atau tersesat; hanya bersama orang dewasa — Ibu, Ayah, atau guru. "
                 "Teka-teki tentang gema dan permainan “Ada gema atau tidak?”. "
                 "Malam hari, Ron memeluk Barsik — dan di dalam Barsik ada yang berbunyi seperti mesin kecil! "
                 "Lalu kenapa kucing mendengkur?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang suara, gema, benda keras dan empuk, dan aturan aman.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
