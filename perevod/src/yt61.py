# Названия и описания серии 61 «Почему язык прилипает к железу?!» на 10 языках для YouTube (13.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское (новая схема из заметки 12.12 «названия и запас»): «👅 ЯЗЫК ПРИЛИП К ЛОПАТКЕ?! Почему язык прилипает к железу | Кот Барсик | Новая серия 61».
#   В названиях на языках — картинка-удивление «ЯЗЫК ПРИЛИП К ЛОПАТКЕ?!» на языке, дальше как в yt60.py (бренд | главный запрос | «серия» N), как делает trTitle (lang_lib.js):
#   пояснение «Почему язык прилипает к железу» в названия других языков не входит. ja — «？！», ar — «؟!», fr — пробел перед «?!», es — «¿…?!».
#   Картинка: TONGUE STUCK TO THE SHOVEL?! / ¿LA LENGUA PEGADA A LA PALA?! / LÍNGUA GRUDADA NA PAZINHA?! / जीभ फावड़े से चिपक गई?! / ZUNGE KLEBT AN DER SCHAUFEL?! /
#   LA LANGUE COLLÉE À LA PELLE ?! / اللسان التصق بالمجرفة؟! / べろが、スコップに、くっついた？！ / DİL KÜREĞE YAPIŞTI?! / LIDAH MENEMPEL DI SEKOP?!
# Вид — как yt60.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос серии — как в конце 60 (tr60.py) и в tr61.py, в первом абзаце описания:
#   Why does your tongue stick to metal in the frost? / ¿Por qué la lengua se pega al metal cuando hiela? / Por que a língua gruda no metal no frio? / ठंड में जीभ लोहे से क्यों चिपक जाती है? /
#   Warum bleibt die Zunge bei Frost am Metall kleben? / Pourquoi la langue colle au métal quand il gèle ? / لماذا يلتصق اللسان بالحديد في الصقيع؟ / べろは、どうして、さむいと、てつに、くっつくの？ /
#   Ayazda dil neden demire yapışır? / Kenapa lidah menempel di besi saat dingin?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; завязка с вопросом — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, завязка, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr61.py: железо = metal / metal / metal / लोहा / Metall / métal / الحديد / てつ / demir / besi; язык = tongue / lengua / língua / जीभ / Zunge / langue / اللسان / べろ / dil / lidah;
#   лопатка = shovel / pala / pazinha / फावड़ा / Schaufel / pelle / المجرفة / スコップ / kürek / sekop; прилипать = stick / pegarse / grudar / चिपकना / kleben / coller / يلتصق / くっつく / yapışmak / menempel;
#   варежка = mitten / guante / luva / दस्ताना / Handschuh / moufle / القفاز / てぶくろ / eldiven / sarung tangan; мороз = frost / helada / frio / ठंड / Frost / gel / الصقيع / さむさ / soğuk / dingin;
#   игра «Прилипнет или не прилипнет?» — как в tr61.py.
# Безопасность — как в репликах: на морозе железо не лижем (и сосульки, и снег); если прилип — не тянуть, не плакать и не дёргаться, дышать тёплым воздухом и сразу звать взрослых
#   (маму, папу, воспитателя), взрослые польют тёплой, не горячей водой; если прилип друг — не тянуть его и бежать за взрослыми; на улице — сухие варежки, мокрой голой лапкой железо не трогать.
# Последний вопрос — название 62-й: Why does the window fog up? / ¿Por qué se empaña la ventana? / Por que a janela embaça? / खिड़की धुंधली क्यों हो जाती है? / Warum beschlägt das Fenster? /
#   Pourquoi la fenêtre fait de la buée ? / لماذا تتغبش النافذة؟ / まどは、どうして、くもるの？ / Pencere neden buğulanır? / Kenapa jendela berembun?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt61.py печатает обе длины; 👅 — 1 знак по len() и 2 в UTF-16). Картинка короче вопроса — номер серии влез во всех 10 языках.
YT = {
 'en': {'title': "👅 TONGUE STUCK TO THE SHOVEL?! | Barsik the Cat | Cartoon for Kids | Episode 61",
        'desc': ("👅 Filya runs to Barsik, slips and falls! Boom! Ron picks up a shiny metal shovel: it shines like a lollipop, and he wants to lick it. Stop, Ron! Your tongue will stick! Why does your tongue stick to metal in the frost?\n\n"
                 "Three guesses: metal is sticky like honey (Ron), the frost glues it on (Topa), the tongue is wet and wet things freeze (Filya). "
                 "Barsik touches the shovel with a dry mitten — it doesn't stick. And in summer Ron's shovel in the sandbox didn't stick either: metal itself isn't sticky. "
                 "The experiment in the kitchen: a metal spoon from the freezer. A dry leaf just falls off, but a wet leaf sticks tight! The water on the cold spoon freezes in a second and turns into icy glue. Our tongue is always wet, and the frost turns that water into ice — so Topa and Filya were both right. "
                 "But why doesn't a wooden spoon stick? Pik draws metal and wood in the frost: warmth runs into metal fast (big arrows) and into wood slowly (a small arrow). Metal takes warmth away quickly, so the water on the tongue freezes at once; a wet leaf slides right off a cold wooden spoon. "
                 "What if your tongue gets stuck? Don't pull — it hurts, and you can hurt your tongue! Don't cry or jerk: breathe warm air onto the metal and call grown-ups right away — mom, dad or your teacher. Grown-ups pour on warm, not hot, water, the ice melts, and the tongue comes free. If a friend gets stuck, don't pull him: tell him to breathe warm air and run for grown-ups. "
                 "Riddles about metal in the frost and about the frost itself. In the evening on the playground: swings, a slide, railings, keys, a bench — everything metal is cold in winter. We never lick metal in the frost, or icicles and snow; outside we wear dry mittens and don't touch metal with wet bare paws. The game “Will it stick or not?”. "
                 "Filya breathes on the window, and it fogs up! "
                 "And why does the window fog up?\n\n"
                 "A kind educational cartoon for kids about metal and wood in the frost, ice, warmth and staying safe in winter.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #learningforkids")},
 'es': {'title': "👅 ¿LA LENGUA PEGADA A LA PALA?! | Barsik el Gato | Dibujos animados para niños | Episodio 61",
        'desc': ("👅 Filya corre hacia Barsik… ¡se resbala y se cae! ¡Pum! Ron toma una pala de metal brillante: brilla como un caramelo, y la quiere lamer. ¡Quieto, Ron! ¡Se te pega la lengua! ¿Por qué la lengua se pega al metal cuando hiela?\n\n"
                 "Tres ideas: el metal es pegajoso como la miel (Ron), la helada lo pega (Topa), la lengua está mojada y lo mojado se congela (Filya). "
                 "Barsik toca la pala con un guante seco: no se pega. Y en verano, la pala de Ron en el arenero tampoco se pegaba: el metal solo no es pegajoso. "
                 "El experimento en la cocina: una cuchara de metal del congelador. La hojita seca se cae, ¡pero la hojita mojada se pega bien fuerte! El agua en la cuchara fría se congela en un segundito y se vuelve pegamento de hielo. La lengua siempre está mojada, y la helada convierte esa agua en hielo: ¡Topa y Filya acertaron los dos! "
                 "¿Y por qué no se pega la cuchara de madera? Pik dibuja el metal y la madera con la helada: el calor se va al metal rápido (flechitas grandes) y a la madera despacio (una flechita chica). El metal se lleva el calor rápido, por eso el agua de la lengua se congela enseguida; la hojita mojada se resbala de la cuchara de madera. "
                 "¿Y si la lengua ya se pegó? ¡No jalar! Duele y te puedes lastimar la lengua. No llores ni te muevas: echa aire tibio al metal y llama enseguida a un adulto: mamá, papá o la maestra. Los adultos echan agua tibia, no caliente; el hielo se derrite y la lengua se suelta. Si se pega un amigo, no lo jales: dile que eche aire tibio y corre por un adulto. "
                 "Adivinanzas sobre el metal con la helada y sobre la helada. Por la tarde, en el parque: columpios, tobogán, barandal, llaves, banca… todo el metal está frío en invierno. El metal no se lame cuando hiela, ni los carámbanos ni la nieve; afuera usamos guantes secos y no tocamos el metal con las patitas mojadas. El juego «¿Se pega o no se pega?». "
                 "Filya sopla en la ventana, ¡y se empaña! "
                 "¿Y por qué se empaña la ventana?\n\n"
                 "Dibujos animados educativos para niños sobre el metal y la madera con la helada, el hielo, el calor y cómo cuidarse en invierno.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "👅 LÍNGUA GRUDADA NA PAZINHA?! | Barsik o Gato | Desenho animado infantil | Episódio 61",
        'desc': ("👅 O Filya corre até o Barsik — escorrega e cai! Bum! O Ron pega uma pazinha de metal brilhante: ela brilha que nem pirulito, e ele quer lamber. Para, Ron! A língua vai grudar! Por que a língua gruda no metal no frio?\n\n"
                 "Três palpites: o metal é grudento que nem mel (Ron), o frio gruda (Topa), a língua está molhada e o que é molhado congela (Filya). "
                 "O Barsik pega a pazinha de luva seca: não gruda. E no verão, a pazinha do Ron na areia também não grudava: o metal sozinho não é grudento. "
                 "A experiência na cozinha: uma colher de metal do freezer. A folhinha seca cai, mas a folhinha molhada gruda com força! A água na colher gelada congela num segundinho e vira cola de gelo. A língua está sempre molhada, e o frio transforma essa água em gelo — o Topa e o Filya acertaram juntos! "
                 "E por que a colher de pau não gruda? O Pik desenha o metal e a madeira no frio: o calor foge para o metal rápido (setinhas grandes) e para a madeira devagar (uma setinha pequena). O metal puxa o calor rápido, por isso a água na língua congela na hora; a folhinha molhada escorrega da colher de pau. "
                 "E se a língua já grudou? Não puxe — dói e pode machucar a língua! Não chore nem se mexa: sopre ar quentinho no metal e chame logo um adulto — a mamãe, o papai ou a professora. Os adultos jogam água morna, não quente; o gelo derrete e a língua solta. Se um amigo grudar, não puxe ele: diga para ele soprar ar quentinho e corra para chamar um adulto. "
                 "Adivinhas sobre o metal no frio e sobre o frio. De noitinha, no parquinho: balanço, escorregador, corrimão, chaves, banco — tudo de metal fica gelado no inverno. No frio, metal não se lambe, nem pingente de gelo, nem neve; lá fora a gente usa luvas secas e não toca no metal com as patinhas molhadas. Brincadeira “Gruda ou não gruda?”. "
                 "O Filya sopra na janela, e ela embaça! "
                 "E por que a janela embaça?\n\n"
                 "Desenho educativo para crianças sobre o metal e a madeira no frio, o gelo, o calor e como se cuidar no inverno.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "👅 जीभ फावड़े से चिपक गई?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 61",
        'desc': ("👅 फ़िल्या बार्सिक की ओर दौड़ता है — फिसलकर गिर जाता है! धप! रॉन लोहे का चमकता फावड़ा उठाता है: वो लॉलीपॉप जैसा चमकता है, और रॉन उसे चाटना चाहता है। रुको, रॉन! जीभ चिपक जाएगी! ठंड में जीभ लोहे से क्यों चिपक जाती है?\n\n"
                 "तीन अंदाज़े: लोहा शहद जैसा चिपचिपा है (रॉन), ठंड चिपका देती है (टोपा), जीभ गीली है और गीली चीज़ जम जाती है (फ़िल्या)। "
                 "बार्सिक सूखे दस्ताने से फावड़ा छूता है — नहीं चिपकता। और गर्मी में रेत में रॉन का फावड़ा भी नहीं चिपका था: लोहा अपने आप में चिपचिपा नहीं है। "
                 "रसोई में प्रयोग: फ़्रीज़र से लोहे का चम्मच। सूखा पत्ता गिर जाता है, पर गीला पत्ता कसकर चिपक जाता है! ठंडे चम्मच पर पानी एक पल में जमकर बर्फ़ का गोंद बन जाता है। जीभ हमेशा गीली रहती है, और ठंड उस पानी को बर्फ़ बना देती है — टोपा और फ़िल्या दोनों सही निकले! "
                 "तो लकड़ी का चम्मच क्यों नहीं चिपकता? पिक ठंड में लोहा और लकड़ी बनाता है: गरमी लोहे में तेज़ी से जाती है (बड़े तीर), और लकड़ी में धीरे-धीरे (छोटा तीर)। लोहा जल्दी गरमी खींच लेता है, इसलिए जीभ का पानी फ़ौरन जम जाता है; गीला पत्ता लकड़ी के चम्मच से फिसल जाता है। "
                 "अगर जीभ चिपक जाए तो? खींचना नहीं — दर्द होगा, जीभ को चोट लग सकती है! रोना और झटके मत देना: लोहे पर गरम साँस छोड़ो और फ़ौरन बड़ों को बुलाओ — मम्मी, पापा या टीचर को। बड़े गुनगुना पानी डालते हैं, गरम नहीं; बर्फ़ पिघलती है और जीभ छूट जाती है। अगर दोस्त चिपक जाए, तो उसे मत खींचो: उससे कहो कि गरम साँस छोड़े, और बड़ों को बुलाने दौड़ो। "
                 "ठंड में लोहे और ठंड की पहेलियाँ। शाम को खेल के मैदान में: झूला, फिसलपट्टी, रेलिंग, चाबियाँ, बेंच — सर्दी में लोहे की हर चीज़ ठंडी होती है। ठंड में लोहे को नहीं चाटते, बर्फ़ की डंडियों और बर्फ़ को भी नहीं; बाहर सूखे दस्ताने पहनते हैं और गीले नंगे पंजों से लोहा नहीं छूते। खेल “चिपकेगा या नहीं?”। "
                 "फ़िल्या खिड़की पर फूँकता है, और वो धुंधली हो जाती है! "
                 "और खिड़की धुंधली क्यों हो जाती है?\n\n"
                 "ठंड में लोहे और लकड़ी, बर्फ़, गरमी और सर्दी में सुरक्षा के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "👅 ZUNGE KLEBT AN DER SCHAUFEL?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 61",
        'desc': ("👅 Filya rennt zu Barsik – rutscht aus und fällt hin! Plumps! Ron nimmt eine glänzende Metallschaufel: Sie glänzt wie ein Bonbon, und er will daran lecken. Halt, Ron! Die Zunge bleibt kleben! Warum bleibt die Zunge bei Frost am Metall kleben?\n\n"
                 "Drei Ideen: Metall ist klebrig wie Honig (Ron), der Frost klebt fest (Topa), die Zunge ist nass, und Nasses friert (Filya). "
                 "Barsik fasst die Schaufel mit einem trockenen Handschuh an – nichts klebt. Und im Sommer hat Rons Schaufel im Sandkasten auch nicht geklebt: Metall selbst ist nicht klebrig. "
                 "Das Experiment in der Küche: ein Metalllöffel aus dem Gefrierfach. Ein trockenes Blatt fällt einfach runter, aber ein nasses Blatt klebt ganz fest! Das Wasser auf dem kalten Löffel friert in einer Sekunde und wird zu Eiskleber. Die Zunge ist immer nass, und der Frost macht aus dem Wasser Eis – Topa und Filya hatten beide recht! "
                 "Aber warum klebt ein Holzlöffel nicht? Pik malt Metall und Holz bei Frost: Die Wärme läuft schnell ins Metall (große Pfeile) und langsam ins Holz (ein kleiner Pfeil). Metall nimmt die Wärme schnell weg, darum friert das Wasser auf der Zunge sofort; vom kalten Holzlöffel rutscht das nasse Blatt einfach ab. "
                 "Und wenn die Zunge schon klebt? Nicht ziehen – das tut weh, und man kann sich die Zunge verletzen! Nicht weinen und nicht zappeln: das Metall warm anhauchen und sofort Erwachsene rufen – Mama, Papa oder die Erzieherin. Die Erwachsenen gießen warmes, nicht heißes Wasser drauf, das Eis taut, und die Zunge ist frei. Klebt ein Freund fest, nicht an ihm ziehen: Sag ihm, er soll warm hauchen, und lauf zu den Erwachsenen. "
                 "Rätsel über Metall bei Frost und über den Frost. Am Abend auf dem Spielplatz: Schaukel, Rutsche, Geländer, Schlüssel, Bank – alles aus Metall ist im Winter kalt. Bei Frost lecken wir nicht an Metall, auch nicht an Eiszapfen oder Schnee; draußen tragen wir trockene Handschuhe und fassen Metall nicht mit nassen, nackten Pfoten an. Das Spiel „Klebt es oder nicht?“. "
                 "Filya haucht ans Fenster, und es beschlägt! "
                 "Und warum beschlägt das Fenster?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Metall und Holz bei Frost, Eis, Wärme und Sicherheit im Winter.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "👅 LA LANGUE COLLÉE À LA PELLE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 61",
        'desc': ("👅 Filya court vers Barsik… il glisse et tombe ! Boum ! Ron prend une pelle en métal qui brille comme une sucette, et il veut la lécher. Ron, arrête ! Ta langue va coller ! Pourquoi la langue colle au métal quand il gèle ?\n\n"
                 "Trois idées : le métal est collant comme le miel (Ron), c'est le gel qui colle (Topa), la langue est mouillée, et ce qui est mouillé gèle (Filya). "
                 "Barsik touche la pelle avec une moufle sèche : ça ne colle pas. Et en été, la pelle de Ron dans le bac à sable ne collait pas non plus : le métal n'est pas collant tout seul. "
                 "L'expérience dans la cuisine : une cuillère en métal sortie du congélateur. La feuille sèche tombe, mais la feuille mouillée colle très fort ! L'eau sur la cuillère froide gèle en une seconde et devient une colle de glace. La langue est toujours mouillée, et le gel transforme cette eau en glace : Topa et Filya avaient raison tous les deux ! "
                 "Mais pourquoi la cuillère en bois ne colle pas ? Pik dessine le métal et le bois quand il gèle : la chaleur file vite dans le métal (de grandes flèches) et lentement dans le bois (une petite flèche). Le métal prend vite la chaleur, alors l'eau sur la langue gèle tout de suite ; la feuille mouillée glisse sur la cuillère en bois. "
                 "Et si la langue a déjà collé ? On ne tire pas : ça fait mal, et on peut se blesser la langue ! On ne pleure pas, on ne bouge pas : on souffle de l'air chaud sur le métal, et on appelle tout de suite un adulte — maman, papa ou la maîtresse. Les adultes versent de l'eau tiède, pas chaude ; la glace fond, et la langue se décolle. Si un copain colle, on ne le tire pas : on lui dit de souffler de l'air chaud, et on court chercher un adulte. "
                 "Des devinettes sur le métal quand il gèle et sur le gel. Le soir, sur l'aire de jeux : balançoire, toboggan, rampe, clés, banc… tout ce qui est en métal est froid l'hiver. Quand il gèle, on ne lèche pas le métal, ni les glaçons, ni la neige ; dehors, on met des moufles sèches, et on ne touche pas le métal avec les pattes mouillées. Le jeu « Ça colle, ou pas ? ». "
                 "Filya souffle sur la fenêtre, et elle fait de la buée ! "
                 "Et pourquoi la fenêtre fait de la buée ?\n\n"
                 "Un dessin animé éducatif pour enfants sur le métal et le bois quand il gèle, la glace, la chaleur et les règles de sécurité en hiver.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "👅 اللسان التصق بالمجرفة؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 61",
        'desc': ("👅 فيليا يركض إلى بارسيك… فينزلق ويقع! بوم! رون يأخذ مجرفة حديد لامعة تلمع مثل الحلوى، ويريد أن يلعقها. قف يا رون! سيلتصق لسانك! لماذا يلتصق اللسان بالحديد في الصقيع؟\n\n"
                 "ثلاث أفكار: الحديد لزج مثل العسل (رون)، الصقيع يلصقه (توبا)، اللسان مبلل والمبلل يتجمد (فيليا). "
                 "بارسيك يلمس المجرفة بقفاز جاف فلا تلتصق. وفي الصيف لم تلتصق مجرفة رون في صندوق الرمل أيضا: الحديد نفسه ليس لزجا. "
                 "التجربة في المطبخ: ملعقة حديد من الفريزر. الورقة الجافة تسقط، أما الورقة المبللة فتلتصق بقوة! الماء على الملعقة الباردة يتجمد في ثانية ويصير غراء من جليد. واللسان مبلل دائما، والصقيع يحول هذا الماء إلى جليد، فتوبا وفيليا كلاهما على حق! "
                 "ولماذا لا تلتصق ملعقة الخشب؟ يرسم بيك الحديد والخشب في الصقيع: الدفء يهرب إلى الحديد بسرعة (أسهم كبيرة)، وإلى الخشب ببطء (سهم صغير). الحديد يأخذ الدفء بسرعة، فيتجمد الماء على اللسان فورا، والورقة المبللة تنزلق عن ملعقة الخشب. "
                 "وإن التصق اللسان؟ لا تسحب، فهذا مؤلم وقد تجرح لسانك! لا تبك ولا تتحرك: انفخ هواء دافئا على الحديد وادع الكبار فورا: الأم أو الأب أو المعلمة. الكبار يصبون ماء دافئا لا ساخنا، فيذوب الجليد ويتحرر اللسان. وإن التصق صديق فلا تسحبه: قل له أن ينفخ هواء دافئا، واركض إلى الكبار. "
                 "ألغاز عن الحديد في الصقيع وعن الصقيع. في المساء في الملعب: الأرجوحة والزحليقة والدرابزين والمفاتيح والمقعد، كل ما هو حديد بارد في الشتاء. لا نلعق الحديد في الصقيع، ولا دلايات الجليد ولا الثلج، وفي الخارج نلبس قفازات جافة ولا نلمس الحديد بيد مبللة. ولعبة «يلتصق أم لا يلتصق؟». "
                 "فيليا ينفخ على النافذة فتتغبش! "
                 "ولماذا تتغبش النافذة؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الحديد والخشب في الصقيع، والجليد والدفء، وقواعد السلامة في الشتاء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "👅 べろが、スコップに、くっついた？！ | ねこのバルシク | 子供向けアニメ | 第61話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "👅 フィーリャが、バルシクのところへ走ってきて、つるっと、すべって、ドスン！ロンは、ぴかぴかの、てつの、スコップを、見つけました。あめみたいに、ひかってて、なめたくなっちゃう。まって、ロン！べろが、くっつくよ！べろは、どうして、さむいと、てつに、くっつくのでしょう？ "
                 "考えは三つ：てつは、はちみつみたいに、べたべた（ロン）、さむさが、くっつける（トパ）、べろが、ぬれてて、ぬれてると、こおる（フィーリャ）。"
                 "バルシクが、かわいた、てぶくろで、スコップを、さわると、くっつかない。夏に、すなばで、ロンが、つかった、スコップも、くっつかなかった。てつは、もともと、べたべたじゃないのです。"
                 "だいどころで、じっけん：れいとうこの、てつの、スプーン。かわいた、はっぱは、ぽろっと、おちるけど、ぬれた、はっぱは、しっかり、くっつきます！つめたい、スプーンの、みずが、いっしゅんで、こおって、こおりの、のりに、なるの。べろは、いつも、ぬれてて、さむさが、その、みずを、こおりに、する。トパも、フィーリャも、あたり！"
                 "では、木の、スプーンは、どうして、くっつかないの？ピクが、さむい日の、てつと、木を、かきます。あったかさは、てつへ、はやく（大きな、やじるし）、木へは、ゆっくり（ちいさな、やじるし）にげます。てつは、あったかさを、すぐ、とっちゃうから、べろの、みずが、すぐ、こおるの。木の、スプーンでは、ぬれた、はっぱが、すべって、おちます。"
                 "べろが、くっついちゃったら？ひっぱらないで。いたいし、けがを、しちゃう！なかないで、うごかないで、てつに、あったかい、いきを、はーっと、かけて、すぐ、おとなを、よぼう。ママか、パパか、せんせい。おとなが、ぬるい、おゆを、かけると、こおりが、とけて、べろが、はなれます。ともだちが、くっついたら、ひっぱらないで、「あったかい、いきを、かけて」と、いって、おとなを、よびに、はしろう。"
                 "さむい日の、てつと、さむさの、なぞなぞも。ゆうがたの、こうえんで：ブランコ、すべりだい、てすり、かぎ、ベンチ。てつの、ものは、冬は、みんな、つめたい。さむい日に、てつを、なめちゃ、だめ。つららや、雪も、なめないよ。そとでは、かわいた、てぶくろを、はめて、ぬれた、手で、てつを、さわらないでね。「くっつく？くっつかない？」ゲーム。"
                 "フィーリャが、まどに、はーっと、すると、まどが、くもった！"
                 "では、まどは、どうして、くもるのでしょう？\n\n"
                 "さむい日の、てつと、木、こおり、あったかさ、そして、冬の、あんぜんを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "👅 DİL KÜREĞE YAPIŞTI?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 61",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "👅 Filya, Barsik'e koşuyor, kayıp düşüyor! Güm! Ron parlak bir demir kürek buluyor: kürek şeker gibi parlıyor, Ron onu yalamak istiyor. Dur Ron, dilin yapışır! Ayazda dil neden demire yapışır?\n\n"
                 "Üç tahmin: demir bal gibi yapışkan (Ron), soğuk yapıştırıyor (Topa), dil ıslak ve ıslak şey donar (Filya). "
                 "Barsik küreğe kuru eldivenle dokunuyor: yapışmıyor. Yazın kum havuzunda Ron'un küreği de yapışmamıştı: demir kendi kendine yapışkan değil. "
                 "Mutfakta deney: buzluktan demir kaşık. Kuru yaprak düşüyor, ıslak yaprak ise sımsıkı yapışıyor! Soğuk kaşıktaki su bir saniyede donup buz yapıştırıcısı oluyor. Dil hep ıslaktır, soğuk da bu suyu buza çevirir: Topa ile Filya ikisi de bildi! "
                 "Peki tahta kaşık neden yapışmaz? Pik soğukta demir ve tahtayı çiziyor: sıcaklık demire hızlı kaçar (büyük oklar), tahtaya yavaş geçer (küçük ok). Demir sıcaklığı hızlı alır, bu yüzden dildeki su hemen donar; ıslak yaprak tahta kaşıktan kayıp düşer. "
                 "Dil yapışırsa ne yapmalı? Çekme, acır ve dilin yaralanabilir! Ağlama, kıpırdama: demire sıcak nefes ver ve hemen büyükleri çağır — anneni, babanı ya da öğretmenini. Büyükler sıcak ama kaynar olmayan su döker, buz erir, dil kurtulur. Arkadaşın yapışırsa onu çekme: ona sıcak nefes vermesini söyle ve büyüklere koş. "
                 "Soğukta demir ve soğuk hakkında bilmeceler. Akşam parkta: salıncak, kaydırak, korkuluk, anahtarlar, bank — kışın her demir soğuktur. Soğukta demir yalanmaz, buz sarkıtı ve kar da yalanmaz; dışarıda kuru eldiven giyeriz, demire ıslak, çıplak patiyle dokunmayız. “Yapışır mı, yapışmaz mı?” oyunu. "
                 "Filya cama üflüyor ve pencere buğulanıyor! "
                 "Peki pencere neden buğulanır?\n\n"
                 "Soğukta demir ve tahta, buz, sıcaklık ve kışın güvenlik hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış")},
 'id': {'title': "👅 LIDAH MENEMPEL DI SEKOP?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 61",
        'desc': ("👅 Filya berlari ke Barsik — terpeleset dan jatuh! Buk! Ron mengambil sekop besi yang berkilau seperti permen, dan dia mau menjilatnya. Berhenti, Ron! Lidahmu bisa menempel! Kenapa lidah menempel di besi saat dingin?\n\n"
                 "Tiga tebakan: besi itu lengket seperti madu (Ron), dingin yang merekatkan (Topa), lidah basah dan yang basah membeku (Filya). "
                 "Barsik memegang sekop dengan sarung tangan kering — tidak menempel. Waktu musim panas, sekop Ron di bak pasir juga tidak lengket: besi sendiri tidak lengket. "
                 "Percobaan di dapur: sendok besi dari freezer. Daun kering jatuh begitu saja, tapi daun basah menempel kuat sekali! Air di sendok dingin membeku dalam sedetik dan jadi lem es. Lidah selalu basah, dan dingin mengubah air itu jadi es — jadi tebakan Topa dan Filya sama-sama betul! "
                 "Lalu kenapa sendok kayu tidak menempel? Pik menggambar besi dan kayu saat dingin: hangat lari ke besi dengan cepat (panah besar) dan masuk ke kayu pelan-pelan (panah kecil). Besi cepat mengambil hangat, makanya air di lidah langsung membeku; daun basah merosot dari sendok kayu. "
                 "Kalau lidah sudah menempel? Jangan ditarik — sakit, lidah bisa luka! Jangan menangis dan jangan bergerak: tiup napas hangat ke besi dan langsung panggil orang dewasa — ibu, ayah, atau guru. Orang dewasa menyiram air hangat, bukan panas; esnya cair dan lidahnya lepas. Kalau teman yang menempel, jangan ditarik: bilang supaya dia meniup napas hangat, lalu lari memanggil orang dewasa. "
                 "Teka-teki tentang besi saat dingin dan tentang udara dingin. Sore hari di taman bermain: ayunan, perosotan, pegangan tangga, kunci, bangku — semua yang besi dingin di musim dingin. Saat dingin, besi jangan dijilat, es gantung dan salju juga jangan; di luar kita pakai sarung tangan kering dan tidak memegang besi dengan tangan basah. Permainan “Menempel atau tidak?”. "
                 "Filya meniup jendela, dan jendelanya berembun! "
                 "Lalu kenapa jendela berembun?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang besi dan kayu saat dingin, es, hangat, dan aturan aman di musim dingin.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
