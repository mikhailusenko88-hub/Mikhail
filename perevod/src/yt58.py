# Названия и описания серии 58 «Почему снежинки падают медленно?!» на 10 языках для YouTube (10.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «❄️ ПОЧЕМУ СНЕЖИНКИ ПАДАЮТ МЕДЛЕННО?! Секрет лёгкой снежинки | Кот Барсик | Новая серия 58» (подзаголовок «Секрет лёгкой снежинки» в названия других языков не входит — вид как в yt54).
# Вид — как yt56.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 57 (tr57.py) и в начале 58 (tr58.py): Why do snowflakes fall slowly? /
#   ¿Por qué los copos de nieve caen despacio? / Por que os flocos de neve caem devagar? / बर्फ़ के फाहे धीरे-धीरे क्यों गिरते हैं? / Warum fallen Schneeflocken so langsam? /
#   Pourquoi les flocons tombent lentement ? / لماذا تسقط ندف الثلج ببطء؟ / 雪は、どうして、ゆっくり、おちるの？ / Kar taneleri neden yavaş düşer? / Kenapa kepingan salju turun pelan?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (знак нужен только голосу). ar — без строки 🐱.
# Слова — как в tr58.py: снежинка = snowflake / copo / floco / बर्फ़ का फाहा / Schneeflocke / flocon / ندفة / 雪 (вблизи — 雪のけっしょう) / kar tanesi / kepingan salju;
#   пёрышко = feather / plumita / peninha / पंख / Feder / plume / ريشة / はね / tüy / bulu; камешек = pebble / piedrita / pedrinha / कंकड़ / Stein / caillou / حجر / いし / taş / batu;
#   лучики = points / puntitas / pontinhas / नोकें / Zacken / branches / أطراف / えだ / kollar / ujung; парашютик = parachute / paracaídas / paraquedas / पैराशूट / Fallschirm / parachute /
#   مظلة صغيرة / パラシュート / paraşüt / parasut; град = hail / granizo / granizo / ओले / Hagel / grêle / حبات البرد / あられ / dolu / hujan es; лупа = magnifying glass / lupa / lupa / लेंस /
#   Lupe / loupe / العدسة / 虫めがね / büyüteç / kaca pembesar. Игра «Быстро или медленно?» — как в tr58.py.
# Безопасность — как в репликах: снег не едим; на санках — только со взрослыми.
# Последний вопрос — название 59-й: Why do icicles grow downward? / ¿Por qué los carámbanos crecen hacia abajo? / Por que os pingentes de gelo crescem pra baixo? /
#   बर्फ़ की डंडियाँ नीचे की ओर क्यों बढ़ती हैं? / Warum wachsen Eiszapfen nach unten? / Pourquoi les glaçons poussent vers le bas ? / لماذا تنمو دلايات الجليد إلى الأسفل؟ /
#   つららは、どうして、下に、のびるの？ / Buz sarkıtları neden aşağı uzar? / Kenapa es gantung tumbuh ke bawah?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt58.py печатает обе длины; ❄️ — 2 знака и по len(), и в UTF-16). Полный вопрос влез в en, pt (ровно 100), ar, ja, tr, id. Не влез — сокращено:
#   es «¿POR QUÉ LOS COPOS CAEN DESPACIO?!» (полный «… LOS COPOS DE NIEVE …» — 107); de «WARUM FALLEN SCHNEEFLOCKEN LANGSAM?!» (с «SO» — 103);
#   fr «POURQUOI LE FLOCON TOMBE LENTEMENT ?!» (полный «POURQUOI LES FLOCONS TOMBENT LENTEMENT ?!» — 101); hi «बर्फ़ धीरे क्यों गिरती है?!» («почему снег падает медленно», 99;
#   полный «बर्फ़ के फाहे धीरे-धीरे क्यों गिरते हैं?!» — 113, «बर्फ़ के फाहे धीरे क्यों गिरते हैं?!» — 108).
YT = {
 'en': {'title': "❄️ WHY DO SNOWFLAKES FALL SLOWLY?! | Barsik the Cat | Cartoon for Kids | Episode 58",
        'desc': ("❄️ Topa runs to Barsik — and falls really fast! But the snowflakes fall slowly, slowly. Why do snowflakes fall slowly?\n\n"
                 "Three guesses: snowflakes are lazy (Ron), the wind holds them up (Topa), they are light like a feather (Filya). "
                 "A snowball is made of the same snow, but it falls right away — so snow isn't lazy. There's no wind at all, and the snowflakes still fall slowly. "
                 "At home, a feather and a pebble: the pebble falls right away, and the feather floats through the air like a little boat. "
                 "Pik draws a snowflake: thin points with empty spaces between them, flat like a little plate; the air holds it up from below, like a little parachute. "
                 "Barsik shows it with an umbrella. Raindrops and hail are heavier and fall fast, and a snowflake flies from the cloud for a long time — sometimes a whole hour! "
                 "Over tea: we don't eat snow — it has dust and germs in it; snowflakes are born high up in a cloud, point by point. Riddles about the snowflake and the feather. "
                 "Outside, a snowflake under the magnifying glass: six thin points with tiny branches, and inside, lots of air and just a little ice. "
                 "The game “Fast or slow?”; we sled only with grown-ups. "
                 "And why do icicles grow downward?\n\n"
                 "A kind educational cartoon for kids about snowflakes, air and winter.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #learningforkids")},
 'es': {'title': "❄️ ¿POR QUÉ LOS COPOS CAEN DESPACIO?! | Barsik el Gato | Dibujos animados para niños | Episodio 58",
        'desc': ("❄️ Topa corre hacia Barsik… ¡y se cae rapidísimo! Pero los copos caen despacito. ¿Por qué los copos de nieve caen despacio?\n\n"
                 "Tres ideas: los copos son perezosos (Ron), el viento los sostiene (Topa), son ligeros como una plumita (Filya). "
                 "La bola de nieve es de la misma nieve, pero cae enseguida: la nieve no es perezosa. No hay nada de viento, y los copos igual caen despacio. "
                 "En casa, una plumita y una piedrita: la piedrita cae enseguida, y la plumita flota en el aire como un barquito. "
                 "Pik dibuja un copo: puntitas finas y huecos entre ellas, plano como un platito; el aire lo sostiene desde abajo, como un paracaídas. "
                 "Barsik lo muestra con un paraguas. La gota de lluvia y el granizo pesan más y caen rápido, y el copo baja de la nube muy despacio: ¡a veces, una hora! "
                 "Con el té: la nieve no se come, tiene polvo y microbios; los copos nacen arriba, en la nube, puntita a puntita. Adivinanzas sobre el copo y la plumita. "
                 "Afuera, un copo con la lupa: seis puntitas finas con ramitas, y adentro, mucho aire y muy poquito hielo. "
                 "El juego «¿Rápido o despacio?»; en trineo, solo con adultos. "
                 "¿Y por qué los carámbanos crecen hacia abajo?\n\n"
                 "Dibujos animados educativos para niños sobre los copos de nieve, el aire y el invierno.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "❄️ POR QUE OS FLOCOS DE NEVE CAEM DEVAGAR?! | Barsik o Gato | Desenho animado infantil | Episódio 58",
        'desc': ("❄️ O Topa corre até o Barsik — e cai bem rapidinho! Mas os flocos caem devagarinho. Por que os flocos de neve caem devagar?\n\n"
                 "Três palpites: os flocos são preguiçosos (Ron), o vento segura eles (Topa), eles são leves como peninha (Filya). "
                 "A bola de neve é da mesma neve, mas cai na hora: a neve não é preguiçosa. Não tem vento nenhum, e os flocos caem devagar mesmo assim. "
                 "Em casa, uma peninha e uma pedrinha: a pedrinha cai na hora, e a peninha flutua no ar que nem barquinho. "
                 "O Pik desenha um floco: pontinhas finas e espaços vazios entre elas, plano que nem um pratinho; o ar segura o floco por baixo, que nem paraquedas. "
                 "O Barsik mostra com um guarda-chuva. A gota de chuva e o granizo são mais pesados e caem rápido, e o floco desce da nuvem bem devagar: às vezes, uma hora! "
                 "Na hora do chá: neve não se come, tem poeira e micróbio; os flocos nascem lá no alto, na nuvem, pontinha por pontinha. Adivinhas sobre o floco e a peninha. "
                 "Lá fora, um floco na lupa: seis pontinhas finas com raminhos, e dentro, muito ar e só um pouquinho de gelo. "
                 "Brincadeira “Rápido ou devagar?”; trenó, só com adultos. "
                 "E por que os pingentes de gelo crescem pra baixo?\n\n"
                 "Desenho educativo para crianças sobre os flocos de neve, o ar e o inverno.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "❄️ बर्फ़ धीरे क्यों गिरती है?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 58",
        'desc': ("❄️ टोपा बार्सिक की ओर दौड़ता है — और फट से गिर जाता है! पर बर्फ़ के फाहे धीरे-धीरे गिरते हैं। बर्फ़ के फाहे धीरे-धीरे क्यों गिरते हैं?\n\n"
                 "तीन अंदाज़े: फाहे आलसी हैं (रॉन), हवा उन्हें थामे रखती है (टोपा), वो पंख जैसे हल्के हैं (फ़िल्या)। "
                 "बर्फ़ का गोला उसी बर्फ़ से बना है, पर फ़ौरन गिर जाता है — मतलब बर्फ़ आलसी नहीं। हवा बिल्कुल नहीं चल रही, फिर भी फाहे धीरे गिरते हैं। "
                 "घर पर पंख और कंकड़: कंकड़ फ़ौरन गिरता है, और पंख नाव की तरह हवा में तैरता है। "
                 "पिक फाहा बनाता है: पतली नोकें, उनके बीच ख़ाली जगह, छोटी प्लेट जैसा चपटा; हवा उसे नीचे से थामती है, पैराशूट की तरह। "
                 "बार्सिक छाते से दिखाता है। बारिश की बूँद और ओले भारी होते हैं और तेज़ गिरते हैं, और फाहा बादल से बहुत देर तक उड़ता है — कभी-कभी पूरा एक घंटा! "
                 "चाय के साथ: बर्फ़ नहीं खाते — उसमें धूल और कीटाणु होते हैं; फाहे ऊपर बादल में बनते हैं, नोक के बाद नोक। फाहे और पंख की पहेलियाँ। "
                 "बाहर लेंस से फाहा: छह पतली नोकें, उन पर छोटी-छोटी टहनियाँ, और अंदर बहुत हवा और बस ज़रा-सी बर्फ़। "
                 "खेल “तेज़ या धीरे?”; स्लेज सिर्फ़ बड़ों के साथ। "
                 "और बर्फ़ की डंडियाँ नीचे की ओर क्यों बढ़ती हैं?\n\n"
                 "बर्फ़ के फाहों, हवा और सर्दी के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "❄️ WARUM FALLEN SCHNEEFLOCKEN LANGSAM?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 58",
        'desc': ("❄️ Topa rennt zu Barsik – und fällt ganz schnell hin! Aber die Schneeflocken fallen ganz langsam. Warum fallen Schneeflocken so langsam?\n\n"
                 "Drei Ideen: Schneeflocken sind faul (Ron), der Wind hält sie (Topa), sie sind leicht wie eine Feder (Filya). "
                 "Ein Schneeball ist aus demselben Schnee, aber er fällt sofort – Schnee ist also nicht faul. Es ist windstill, und die Schneeflocken fallen trotzdem langsam. "
                 "Zu Hause eine Feder und ein Stein: Der Stein fällt sofort, die Feder schwebt durch die Luft wie ein Boot. "
                 "Pik malt eine Schneeflocke: dünne Zacken, dazwischen leere Stellen, flach wie ein kleiner Teller; die Luft hält sie von unten, wie ein kleiner Fallschirm. "
                 "Barsik zeigt es mit einem Schirm. Regentropfen und Hagel sind schwerer und fallen schnell, und eine Schneeflocke fliegt ganz lange von der Wolke – manchmal eine ganze Stunde! "
                 "Beim Tee: Schnee essen wir nicht – da sind Staub und Bakterien drin; Schneeflocken entstehen hoch oben in der Wolke, Zacke um Zacke. Rätsel über die Schneeflocke und die Feder. "
                 "Draußen eine Schneeflocke unter der Lupe: sechs dünne Zacken mit kleinen Ästchen, und drinnen viel Luft und nur ganz wenig Eis. "
                 "Das Spiel „Schnell oder langsam?“; Schlitten fahren nur mit Erwachsenen. "
                 "Und warum wachsen Eiszapfen nach unten?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Schneeflocken, Luft und den Winter.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "❄️ POURQUOI LE FLOCON TOMBE LENTEMENT ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 58",
        'desc': ("❄️ Topa court vers Barsik… et tombe très vite ! Mais les flocons tombent tout doucement. Pourquoi les flocons tombent lentement ?\n\n"
                 "Trois idées : les flocons sont paresseux (Ron), le vent les retient (Topa), ils sont légers comme une plume (Filya). "
                 "Une boule de neige est faite de la même neige, mais elle tombe tout de suite : la neige n'est donc pas paresseuse. Il n'y a pas de vent du tout, et les flocons tombent quand même lentement. "
                 "À la maison, une plume et un caillou : le caillou tombe tout de suite, et la plume flotte dans l'air comme un petit bateau. "
                 "Pik dessine un flocon : de fines branches et du vide entre elles, plat comme une petite assiette ; l'air le porte par en dessous, comme un petit parachute. "
                 "Barsik le montre avec un parapluie. La goutte de pluie et la grêle sont plus lourdes et tombent vite, et un flocon met très longtemps à descendre du nuage : parfois une heure entière ! "
                 "Pendant le thé : on ne mange pas la neige, il y a de la poussière et des microbes ; les flocons naissent tout là-haut, dans le nuage, branche après branche. Des devinettes sur le flocon et la plume. "
                 "Dehors, un flocon à la loupe : six fines branches avec des petites branches, et dedans, beaucoup d'air et très peu de glace. "
                 "Le jeu « Vite, ou lentement ? » ; la luge, seulement avec les adultes. "
                 "Et pourquoi les glaçons poussent vers le bas ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les flocons, l'air et l'hiver.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "❄️ لماذا تسقط ندف الثلج ببطء؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 58",
        'desc': ("❄️ توبا يركض إلى بارسيك… ويقع بسرعة! لكن ندف الثلج تسقط ببطء. لماذا تسقط ندف الثلج ببطء؟\n\n"
                 "ثلاث أفكار: الندف كسولة (رون)، الريح تمسكها (توبا)، هي خفيفة مثل الريشة (فيليا). "
                 "كرة الثلج من الثلج نفسه لكنها تسقط فورا، إذن الثلج ليس كسولا. لا ريح أبدا، والندف تسقط ببطء رغم ذلك. "
                 "في البيت ريشة وحجر: الحجر يسقط فورا، والريشة تسبح في الهواء مثل قارب. "
                 "بيك يرسم ندفة: أطراف رفيعة وبينها فراغ، مسطحة مثل صحن صغير؛ والهواء يسندها من تحت مثل مظلة صغيرة. "
                 "بارسيك يشرح بالمظلة. قطرة المطر وحبات البرد أثقل وتسقط بسرعة، والندفة تطير من الغيمة وقتا طويلا، أحيانا ساعة كاملة! "
                 "مع الشاي: لا نأكل الثلج ففيه غبار وجراثيم؛ والندف تولد عاليا في الغيمة، طرفا بعد طرف. ألغاز عن الندفة والريشة. "
                 "في الخارج ندفة بالعدسة: ستة أطراف رفيعة عليها فروع صغيرة، وفي داخلها هواء كثير وجليد قليل. "
                 "ولعبة «سريع أم بطيء؟»؛ والتزلج مع الكبار فقط. "
                 "ولماذا تنمو دلايات الجليد إلى الأسفل؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن ندف الثلج والهواء والشتاء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "❄️ 雪は、どうして、ゆっくり、おちるの？！ | ねこのバルシク | 子供向けアニメ | 第58話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "❄️ トパが、バルシクのところへ走ってきて、すぐにころんじゃった。でも、雪は、ゆっくり、ゆっくり、おちてきます。雪は、どうして、ゆっくり、おちるのでしょう？ "
                 "考えは三つ：雪は、なまけもの（ロン）、かぜが、ささえている（トパ）、はねみたいに、かるい（フィーリャ）。"
                 "雪だまも、おなじ雪なのに、すぐにおちます。だから、雪は、なまけものじゃない。かぜがなくても、雪は、ゆっくりおちます。"
                 "おうちで、はねと、いし。いしは、すぐにおちて、はねは、ボートみたいに、くうきの中をふわふわ。"
                 "ピクが、雪のけっしょうを、かきます。ほそいえだと、あいだのすきま。おさらみたいに、ひらたくて、くうきが、下からささえるの。パラシュートみたいに。"
                 "バルシクは、かさで、ためします。雨のしずくや、あられは、おもいので、はやくおちます。雪は、くもから、ながーくとんで、いちじかんかかることも！"
                 "おちゃのとき：雪は、たべません。ほこりや、ばいきんがあるから。雪のけっしょうは、くもの中で、えだを、ひとつずつ、のばしてうまれます。雪と、はねのなぞなぞ。"
                 "そとで、虫めがねで見ると：ろっぽんのほそいえだに、ちいさなえだ。中は、くうきがいっぱいで、こおりは、ほんのちょっと。"
                 "「はやい？ゆっくり？」ゲーム。そりは、おとなと、いっしょにね。"
                 "では、つららは、どうして、下に、のびるのでしょう？\n\n"
                 "雪と、くうきと、冬について学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "❄️ KAR TANELERİ NEDEN YAVAŞ DÜŞER?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 58",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "❄️ Topa, Barsik'e koşuyor ve hızlıca düşüyor! Ama kar taneleri yavaş yavaş düşüyor. Kar taneleri neden yavaş düşer?\n\n"
                 "Üç tahmin: kar taneleri tembel (Ron), rüzgâr onları tutuyor (Topa), tüy gibi hafifler (Filya). "
                 "Kar topu da aynı kardan ama hemen düşer, demek kar tembel değil. Hiç rüzgâr yok, kar taneleri yine yavaş düşüyor. "
                 "Evde bir tüy ve bir taş: taş hemen düşer, tüy kayık gibi havada süzülür. "
                 "Pik bir kar tanesi çiziyor: ince kollar, aralarında boşluk, minik tabak gibi düz; hava onu alttan tutar, paraşüt gibi. "
                 "Barsik şemsiyeyle gösteriyor. Yağmur damlası ve dolu daha ağırdır, hızlı düşer; kar tanesi buluttan çok uzun uçar, bazen bir saat! "
                 "Çay içerken: kar yemeyiz, içinde toz ve mikrop var; kar taneleri yukarıda, bulutta doğar, kol üstüne kol. Kar tanesi ve tüy bilmeceleri. "
                 "Dışarıda büyüteçle kar tanesi: altı ince kol, üstlerinde minik dallar, içinde çok hava, azıcık buz. "
                 "“Hızlı mı, yavaş mı?” oyunu; kızağa sadece büyüklerle. "
                 "Peki buz sarkıtları neden aşağı uzar?\n\n"
                 "Kar taneleri, hava ve kış hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış")},
 'id': {'title': "❄️ KENAPA KEPINGAN SALJU TURUN PELAN?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 58",
        'desc': ("❄️ Topa berlari ke Barsik — dan jatuh cepat sekali! Tapi kepingan salju turun pelan-pelan. Kenapa kepingan salju turun pelan?\n\n"
                 "Tiga tebakan: kepingan salju itu malas (Ron), angin menahannya (Topa), ringan seperti bulu (Filya). "
                 "Bola salju dari salju yang sama, tapi langsung jatuh, jadi salju tidak malas. Tidak ada angin sama sekali, dan kepingan salju tetap turun pelan. "
                 "Di rumah, bulu dan batu: batu langsung jatuh, bulu melayang di udara seperti perahu. "
                 "Pik menggambar kepingan salju: ujung-ujung yang tipis dan ruang kosong di antaranya, pipih seperti piring kecil; udara menahannya dari bawah, seperti parasut. "
                 "Barsik menunjukkan dengan payung. Tetes hujan dan hujan es lebih berat dan jatuh cepat, sedangkan kepingan salju lama sekali terbang dari awan — kadang satu jam! "
                 "Sambil minum teh: salju tidak dimakan, ada debu dan kuman; kepingan salju lahir tinggi di awan, ujung demi ujung. Teka-teki tentang kepingan salju dan bulu. "
                 "Di luar, kepingan salju dilihat pakai kaca pembesar: enam ujung tipis dengan ranting kecil, di dalamnya banyak udara dan sedikit es. "
                 "Permainan “Cepat atau pelan?”; main kereta luncur hanya bersama orang dewasa. "
                 "Lalu kenapa es gantung tumbuh ke bawah?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang kepingan salju, udara, dan musim dingin.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
