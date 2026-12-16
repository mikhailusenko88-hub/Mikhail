# Названия и описания серии 73 «Кто приносит подарки?!» (Рождество 25.12) на 10 языках для YouTube (16.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское (73c): «🎄 С РОЖДЕСТВОМ! Кто приносит подарки в разных странах | Кот Барсик | Новая серия 73» — Михаил 16.12: «поздравь их с Рождеством… можешь и название Рождество сделать, в разных странах она хорошо зайдёт». ar, tr, id — прежнее нейтральное.
# Вид — как yt70.py / yt57.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Первая часть названия до « | » — на обложку; вопрос серии и имена гостей — как в tr73.py,
#   но Joulupukki — настоящим написанием (в репликах es, pt, tr, id — Youlupukki, fr — Youloupouki: это для голоса).
# Праздник: en Christmas, es Navidad, pt Natal, de Weihnachten, fr Noël — в названии и описании; ar, hi, ja, tr, id — нейтрально (подарки, Новый год), «Рождество» — только в сюжете описания.
#   trTitle (studio_js/lang_lib.js) не трогает название, только если в нём слово в слово есть главный запрос (Cartoon for Kids / Dibujos animados para niños / Desenho animado infantil /
#   Zeichentrickfilme für Kinder / Dessin animé pour enfant) — поэтому «Dibujos animados DE NAVIDAD para niños» писать нельзя: слово праздника пропадёт. es, de, fr — «Navidad con / Weihnachten mit / Noël avec Barsik».
# Первая строка описания — праздничный запрос, как в yt57.py; tr и ja — сначала строка lang_lib.js (TR_CFG). id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Волшебство не разрушаем; чем был сюрприз Фили (обнимашки), в описании не говорим — «узнаете в конце». Последний вопрос — следующая новогодняя серия («Где Новый год раньше?!»), как в конце tr73.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt73.py печатает обе длины).
YT = {
 'en': {'title': "🎄 MERRY CHRISTMAS! | Christmas Around the World | Barsik the Cat | Cartoon for Kids | Episode 73",
        'desc': ("Christmas cartoon for kids\n\n"
                 "🎁 Filya runs in with a gift — and falls! “Good thing the surprise can't break!” So who brings the gifts in different countries?\n\n"
                 "Three guesses: mail birds (Topa), one grandpa for the whole world (Filya), every country has its own guest (Ron). "
                 "But a real bird is smaller than a gift! So the friends go on a trip. "
                 "Santa Claus comes to America and England: kids hang a big stocking by the fireplace and leave him cookies and a glass of milk. "
                 "In Germany, kids polish a boot on the sixth of December, and Saint Nicholas puts treats in it. "
                 "The Three Kings come to Spain, and the kind grandma La Befana comes to Italy. And in Finland, kids wait for Joulupukki — can you say it? "
                 "At New Year, Grandfather Frost and the Snow Maiden come to Barsik and his friends, and on January 7 they have Christmas too. Ron guessed right: every country has its own kind guest! "
                 "And we can give gifts too! You don't even need a piggy bank: Ron gives Pik his favorite bone, Barsik sings a song for Topa, Topa washes the dishes, Pik draws a picture for Filya — and the birds get seeds. Giving feels just as good as getting! "
                 "Good rules: we go near fireplaces and candles only with grown-ups, we brush our teeth if we eat before bed, we don't peek into other people's gifts early, and we say thank you for any gift. "
                 "Riddles and the game “Who visits whom?”: a stocking in America, a boot in Germany, shoes in Spain — and who comes to the fridge at night? "
                 "And what's inside Filya's surprise, so light that it can't break? You'll find out at the end! "
                 "And why does everything look bendy in the ball on the tree?\n\n"
                 "A kind Christmas cartoon for kids about gifts, Santa Claus and winter holidays around the world.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #christmas #learningforkids")},
 'es': {'title': "🎄 ¡FELIZ NAVIDAD! | Navidad en el mundo con Barsik | Dibujos animados para niños | Episodio 73",
        'desc': ("Dibujos animados de Navidad para niños\n\n"
                 "🎁 Filya entra corriendo con un regalo… ¡y se cae! «¡Por suerte, la sorpresa no se rompe!». ¿Quién trae los regalos en cada país?\n\n"
                 "Tres ideas: los pajaritos carteros (Topa), un solo abuelito para todo el mundo (Filya), cada país tiene su visitante (Ron). "
                 "¡Pero un pajarito de verdad es más chico que un regalo! Entonces los amigos juegan a viajar. "
                 "A Estados Unidos y a Inglaterra llega Papá Noel: los niños cuelgan un calcetín grande en la chimenea y le dejan galletas y un vaso de leche. "
                 "En Alemania, el 6 de diciembre, los niños lustran una bota, y San Nicolás le pone dulces. "
                 "A España llegan los tres Reyes Magos, y a Italia, una abuelita buena, la Befana. Y en Finlandia esperan a Joulupukki, ¿lo puedes decir? "
                 "En Año Nuevo, a Barsik y a sus amigos los visitan el Abuelo Frío y la Niña de Nieve, y el 7 de enero también tienen Navidad. ¡Ron adivinó: cada país tiene su buen visitante! "
                 "¡Y nosotros también sabemos regalar! Sin alcancía: Ron le regala a Pik su huesito favorito, Barsik le canta una canción a Topa, Topa lava los platos, Pik le regala un dibujo a Filya… y los pajaritos reciben granitos. ¡Dar es tan lindo como recibir! "
                 "Buenas reglas: a la chimenea y a las velas, solo con adultos; si comemos de noche, nos lavamos los dientes; los regalos ajenos no se espían; y por cualquier regalo damos las gracias. "
                 "Adivinanzas y el juego «¿Quién visita a quién?»: un calcetín en Estados Unidos, una bota en Alemania, zapatitos en España… ¿y quién va al refrigerador de noche? "
                 "¿Y qué hay en la sorpresa de Filya, tan livianita que no se rompe? ¡Lo sabrán al final! "
                 "¿Y por qué en la bola del arbolito todo se ve torcido?\n\n"
                 "Dibujos animados de Navidad para niños sobre los regalos, Papá Noel, los Reyes Magos y las fiestas de invierno en el mundo.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #navidad #niños")},
 'pt': {'title': "🎄 FELIZ NATAL! | Natal pelo mundo com o Barsik | Desenho animado infantil | Episódio 73",
        'desc': ("Desenho animado de Natal\n\n"
                 "🎁 O Filya entra correndo com um presente — e cai! “Que bom, a surpresa não quebra!” Quem traz os presentes em cada país?\n\n"
                 "Três palpites: os passarinhos carteiros (Topa), um só vovô para o mundo todo (Filya), cada país tem o seu visitante (Ron). "
                 "Mas um passarinho de verdade é menor que um presente! Então os amigos brincam de viajar. "
                 "Nos Estados Unidos e na Inglaterra chega o Papai Noel: as crianças penduram uma meia grande na lareira e deixam para ele biscoitos e um copo de leite. "
                 "Na Alemanha, no dia 6 de dezembro, as crianças limpam uma botinha, e São Nicolau põe doces nela. "
                 "Na Espanha chegam os três Reis Magos, e na Itália, uma vovó boazinha, a Befana. E na Finlândia esperam o Joulupukki — você consegue falar? "
                 "No Ano Novo, o Vovô Gelo e a Menina de Neve visitam o Barsik e os amigos dele, e em 7 de janeiro eles também têm Natal. O Ron acertou: cada país tem um visitante bonzinho! "
                 "E a gente também sabe dar presentes! Até sem cofrinho: o Ron dá à Pik o seu ossinho favorito, o Barsik canta uma musiquinha para o Topa, o Topa lava a louça, a Pik dá um desenho ao Filya — e os passarinhos ganham grãozinhos. Dar é tão gostoso quanto ganhar! "
                 "Boas regras: perto da lareira e das velas, só com adultos; comeu à noite, escova os dentes; não se espia o presente dos outros; e por qualquer presente a gente agradece. "
                 "Adivinhas e o jogo “Quem visita quem?”: uma meia nos Estados Unidos, uma botinha na Alemanha, sapatinhos na Espanha — e quem vai à geladeira de noite? "
                 "E o que tem na surpresa do Filya, tão levinha que não quebra? Vocês vão descobrir no final! "
                 "E por que na bola da árvore tudo fica torto?\n\n"
                 "Desenho de Natal para crianças sobre presentes, Papai Noel e as festas de inverno pelo mundo.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #natal")},
 'hi': {'title': "🎄 मेरी क्रिसमस! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 73",
        'desc': ("क्रिसमस कार्टून बच्चों के लिए\n\n"
                 "🎁 फ़िल्या तोहफ़ा लेकर दौड़ता हुआ आता है — और गिर जाता है! “अच्छा है, सरप्राइज़ टूटता नहीं!” अलग-अलग देशों में तोहफ़े कौन लाता है?\n\n"
                 "तीन अंदाज़े: डाकिया चिड़ियाँ (टोपा), पूरी दुनिया के लिए एक ही दादाजी (फ़िल्या), हर देश का अपना मेहमान (रॉन)। "
                 "पर असली चिड़िया तो तोहफ़े से छोटी होती है! तो दोस्त सफ़र वाला खेल खेलते हैं। "
                 "अमेरिका और इंग्लैंड में सांता क्लॉज़ आते हैं: बच्चे अंगीठी के पास बड़ा मोज़ा टाँगते हैं और सांता के लिए बिस्कुट और दूध का गिलास रखते हैं। "
                 "जर्मनी में 6 दिसंबर को बच्चे एक बूट चमकाते हैं, और निकोलस उसमें मिठाइयाँ रखते हैं। "
                 "स्पेन में तीन जादुई राजा आते हैं, इटली में प्यारी दादी बेफ़ाना। और फ़िनलैंड में यौलुपुक्की — क्या तुम ये नाम बोल सकते हो? "
                 "नए साल पर बार्सिक और उसके दोस्तों के पास बर्फ़ दादा और बर्फ़ परी आते हैं। रॉन ने सही बताया: हर देश का अपना प्यारा मेहमान है! "
                 "और तोहफ़े हम भी दे सकते हैं, गुल्लक के बिना भी: रॉन पिक को अपनी पसंदीदा हड्डी देता है, बार्सिक टोपा के लिए गाना गाता है, टोपा बर्तन धोता है, फ़िल्या को तस्वीर मिलती है — और चिड़ियों को दाने। देना भी उतना ही अच्छा लगता है, जितना पाना! "
                 "अच्छी आदतें: अंगीठी और मोमबत्तियों के पास सिर्फ़ बड़ों के साथ; रात को खाया, तो दाँत साफ़ करते हैं; दूसरों के तोहफ़ों में समय से पहले नहीं झाँकते; और हर तोहफ़े के लिए शुक्रिया कहते हैं। "
                 "पहेलियाँ और खेल “कौन किसके पास आता है?”: अमेरिका में मोज़ा, जर्मनी में बूट, स्पेन में जूते — और रात को फ़्रिज के पास कौन आता है? "
                 "और फ़िल्या के सरप्राइज़ में क्या है, जो इतना हल्का है और टूटता नहीं? अंत में पता चलेगा! "
                 "और पेड़ के गोले में सब टेढ़ा क्यों दिखता है?\n\n"
                 "तोहफ़ों, दोस्ती और दुनिया भर के सर्दी के त्योहारों के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #क्रिसमस")},
 'de': {'title': "🎄 FROHE WEIHNACHTEN! | Weihnachten mit Barsik | Zeichentrickfilme für Kinder | Folge 73",
        'desc': ("Weihnachts-Zeichentrick für Kinder\n\n"
                 "🎁 Filya rennt mit einem Geschenk herein – und fällt hin! „Gut, dass die Überraschung nicht zerbricht!“ Wer bringt die Geschenke in anderen Ländern?\n\n"
                 "Drei Ideen: die Postvögel (Topa), ein einziger Opa für die ganze Welt (Filya), jedes Land hat seinen eigenen Gast (Ron). "
                 "Aber ein echter Vogel ist kleiner als ein Geschenk! Also spielen die Freunde Reisen. "
                 "Nach Amerika und England kommt der Weihnachtsmann: Die Kinder hängen eine große Socke an den Kamin und stellen ihm Kekse und ein Glas Milch hin. "
                 "In Deutschland putzen die Kinder zum sechsten Dezember einen Stiefel blitzblank, und der Nikolaus steckt Süßigkeiten rein. "
                 "Nach Spanien kommen die Heiligen Drei Könige und nach Italien die liebe Oma Befana. Und in Finnland wartet man auf Joulupukki – könnt ihr das sagen? "
                 "An Silvester besuchen Väterchen Frost und Schneeflöckchen Barsik und seine Freunde, und am 7. Januar ist bei ihnen auch Weihnachten. Ron hatte recht: Jedes Land hat seinen eigenen lieben Gast! "
                 "Und schenken können wir auch, sogar ohne Sparschwein: Ron schenkt Pik seinen Lieblingsknochen, Barsik singt Topa ein Lied, Topa wäscht das Geschirr ab, Pik schenkt Filya ein Bild – und die Vögel bekommen Körner. Schenken ist so schön wie Geschenke kriegen! "
                 "Gute Regeln: an den Kamin und an Kerzen nur mit Erwachsenen; abends gegessen – dann Zähne putzen; in fremde Geschenke schaut man nicht vorher rein; und für jedes Geschenk sagen wir Danke. "
                 "Rätsel und das Spiel „Wer kommt zu wem?“: eine Socke in Amerika, ein Stiefel in Deutschland, Schuhe in Spanien – und wer kommt nachts zum Kühlschrank? "
                 "Und was steckt in Filyas Überraschung, die so leicht ist und nicht zerbricht? Das seht ihr am Ende! "
                 "Und warum ist in der Baumkugel alles krumm?\n\n"
                 "Ein lieber Weihnachts-Zeichentrick für Kinder über Geschenke, den Weihnachtsmann, den Nikolaus und Winterfeste in aller Welt.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #weihnachten")},
 'fr': {'title': "🎄 JOYEUX NOËL ! | Noël dans le monde avec Barsik | Dessin animé pour enfant | Épisode 73",
        'desc': ("Dessin animé de Noël pour enfants\n\n"
                 "🎁 Filya arrive en courant avec un cadeau… et tombe ! « Heureusement, la surprise ne casse pas ! » Qui apporte les cadeaux dans chaque pays ?\n\n"
                 "Trois idées : les oiseaux facteurs (Topa), un seul papi pour le monde entier (Filya), chaque pays a son visiteur (Ron). "
                 "Mais un vrai oiseau est plus petit qu'un cadeau ! Alors, les amis jouent au voyage. "
                 "En Amérique et en Angleterre, c'est le Père Noël : les enfants accrochent une grande chaussette à la cheminée et lui laissent des biscuits et un verre de lait. "
                 "En Allemagne, le 6 décembre, les enfants cirent une botte, et Saint Nicolas y met des friandises. "
                 "En Espagne arrivent les trois Rois mages, et en Italie, la gentille mamie Befana. Et en Finlande, on attend Joulupukki : et vous, vous savez le dire ? "
                 "Au Nouvel An, Grand-père Gel et la Fille des neiges viennent chez Barsik et ses amis, et le 7 janvier, c'est aussi Noël chez eux. Ron a deviné : chaque pays a son gentil visiteur ! "
                 "Et nous aussi, on sait offrir, même sans tirelire : Ron offre à Pik son os préféré, Barsik chante une chanson à Topa, Topa fait la vaisselle, Pik offre un dessin à Filya… et les oiseaux reçoivent des graines. Offrir, c'est aussi agréable que recevoir ! "
                 "Les bonnes règles : la cheminée et les bougies, seulement avec les adultes ; si on mange le soir, on se brosse les dents ; on ne regarde pas les cadeaux des autres avant l'heure ; et pour chaque cadeau, on dit merci. "
                 "Des devinettes et le jeu « Qui vient chez qui ? » : une chaussette en Amérique, une botte en Allemagne, des souliers en Espagne… et qui vient au frigo la nuit ? "
                 "Et dans la surprise de Filya, si légère et qui ne casse pas, qu'y a-t-il ? Vous le saurez à la fin ! "
                 "Et pourquoi tout est tordu dans la boule du sapin ?\n\n"
                 "Un dessin animé de Noël tout doux pour enfants sur les cadeaux, le Père Noël, les Rois mages et les fêtes d'hiver dans le monde.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #noël")},
 'ar': {'title': "🎁 من يجلب الهدايا؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 73",
        'desc': ("كرتون رأس السنة للأطفال\n\n"
                 "🎁 يركض فيليا ومعه هدية… ويقع! لكن المفاجأة لا تنكسر! من يجلب الهدايا في كل بلد؟\n\n"
                 "ثلاث أفكار: عصافير البريد (توبا)، جد واحد للعالم كله (فيليا)، لكل بلد ضيف (رون). "
                 "لكن العصفور أصغر من الهدية! فيلعب الأصدقاء لعبة السفر. "
                 "يزور بابا نويل أمريكا وإنجلترا: يعلق الأطفال جوربا كبيرا عند المدفأة ويتركون له البسكويت والحليب. "
                 "وفي ألمانيا ينظف الأطفال حذاء في 6 ديسمبر، فيملؤه نيكولاس بالحلوى. "
                 "وإلى إسبانيا يأتي ثلاثة ملوك، وإلى إيطاليا جدة طيبة اسمها بيفانا. وفي فنلندا يولوبوكي، فهل تستطيعون نطق اسمه؟ "
                 "وفي رأس السنة يزور الجد صقيع وفتاة الثلج بارسيك وأصدقاءه. لقد أصاب رون: لكل بلد ضيف طيب! "
                 "ونحن أيضا نهدي، حتى بلا حصالة: رون يهدي بيك عظمته المفضلة، وبارسيك يغني لتوبا، وتوبا يغسل الصحون، وبيك تهدي فيليا رسمة، والعصافير تأكل الحبوب. العطاء جميل مثل الأخذ! "
                 "عادات جميلة: المدفأة والشموع مع الكبار فقط، ومن أكل ليلا ينظف أسنانه، ولا ننظر في هدايا غيرنا قبل الوقت، ونقول شكرا على كل هدية. "
                 "ألغاز ولعبة «من يزور من؟»: جورب في أمريكا، وحذاء في ألمانيا، وأحذية في إسبانيا، ومن يزور الثلاجة ليلا؟ "
                 "وماذا في مفاجأة فيليا الخفيفة التي لا تنكسر؟ ستعرفون في النهاية! "
                 "ولماذا كل شيء معوج في كرة الشجرة؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الهدايا والعطاء وأعياد الشتاء حول العالم، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #رأس_السنة")},
 'ja': {'title': "🎄 メリークリスマス！ | ねこのバルシク | 子供向けアニメ | 第73話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "クリスマスの子供向けアニメ\n\n"
                 "🎁 フィーリャが、プレゼントを、もって、はしってきて、ころんじゃった！「サプライズは、こわれないよ！」いろんな、くにで、プレゼントを、とどけるのは、だれでしょう？"
                 "考えは三つ：ゆうびんやの、とりさん（トパ）、せかいじゅうを、まわる、ひとりの、おじいさん（フィーリャ）、くにごとに、ちがう、おきゃくさん（ロン）。"
                 "でも、ほんものの、とりは、プレゼントより、ちいさいのです！そこで、みんなで、りょこうごっこ。"
                 "アメリカと、イギリスには、サンタさん。こどもは、だんろに、おおきな、くつしたを、つるして、クッキーと、ミルクを、おいておきます。"
                 "ドイツでは、12月6日に、ブーツを、ぴかぴかに、みがくと、ニコラウスさんが、おかしを、いれてくれます。"
                 "スペインには、さんにんの、まほうの、おうさま。イタリアには、やさしい、ベファーナおばあさん。フィンランドには、ヨウルプッキ。みんなも、いえるかな？"
                 "お正月、バルシクと、なかまの、ところには、マロースじいさんと、ゆきむすめが、きます。ロンの考えが、あたり！どの、くににも、やさしい、おきゃくさんが、いるのです。"
                 "ぼくたちも、プレゼントできるよ！ちょきんばこが、なくても、だいじょうぶ。ロンは、ピクに、だいすきな、ほねを、バルシクは、トパに、うたを、トパは、おさらあらいを、ピクは、フィーリャに、えを、あげます。とりさんには、たね。あげるのも、もらうのと、おなじくらい、うれしい！"
                 "やくそく：だんろと、ろうそくは、おとなと、いっしょに。よる、たべたら、歯みがき。ひとの、プレゼントは、じかんまで、のぞかない。どんな、プレゼントにも、ありがとう。"
                 "なぞなぞと、「だれが、どこに、くる？」ゲーム。アメリカの、くつした、ドイツの、ブーツ、スペインの、くつ。じゃあ、よる、れいぞうこに、くるのは、だれ？"
                 "かるくて、こわれない、フィーリャの、サプライズ。なかは、なにかな？さいごに、わかるよ！"
                 "では、もみの木の、たまの、なかは、どうして、ゆがむのでしょう？\n\n"
                 "プレゼントを、あげる、うれしさと、せかいの、冬のおいわいについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #クリスマス")},
 'tr': {'title': "🎁 HEDİYELERİ KİM GETİRİR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 73",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Çocuklar için yılbaşı çizgi filmi\n\n"
                 "🎁 Filya bir hediyeyle koşarak geliyor ve düşüyor! “İyi ki sürpriz kırılmaz!” Farklı ülkelerde hediyeleri kim getirir?\n\n"
                 "Üç tahmin: postacı kuşlar (Topa), bütün dünya için tek bir dede (Filya), her ülkenin konuğu ayrı (Ron). "
                 "Ama gerçek kuş hediyeden küçüktür! Arkadaşlar yolculuk oyunu oynuyor. "
                 "Amerika'ya ve İngiltere'ye Noel Baba gelir: çocuklar şömineye büyük bir çorap asar, ona kurabiye ve bir bardak süt bırakır. "
                 "Almanya'da çocuklar 6 Aralık'ta çizmesini parlatır, Aziz Nikola içine şeker koyar. "
                 "İspanya'ya üç sihirli kral, İtalya'ya iyi kalpli Befana Nine gelir. Finlandiya'da ise Joulupukki beklenir, sen de söyleyebilir misin? "
                 "Yılbaşında Barsik ve arkadaşlarına Ayaz Ata ile Kar Kızı gelir. Ron doğru bildi: her ülkenin kendi iyi konuğu var! "
                 "Biz de hediye verebiliriz, kumbarasız bile: Ron en sevdiği kemiği Pik'e veriyor, Barsik Topa'ya şarkı söylüyor, Topa bulaşıkları yıkıyor, Pik Filya'ya resim veriyor, kuşlar da yem alıyor. Vermek de almak kadar güzel! "
                 "Güzel kurallar: şömine ve mum sadece büyüklerle; gece yiyince diş fırçalarız; başkasının hediyesine vaktinden önce bakmayız; her hediyeye teşekkür ederiz. "
                 "Bilmeceler ve “Kim kime gelir?” oyunu: Amerika'da çorap, Almanya'da çizme, İspanya'da ayakkabı… Peki gece buzdolabına kim gelir? "
                 "Filya'nın hafif mi hafif, hiç kırılmayan sürprizinin içinde ne var? Sonunda öğreneceksiniz! "
                 "Peki ağaç topunda her şey neden eğri görünür?\n\n"
                 "Hediyeler, paylaşmak ve dünyanın kış bayramları hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #yılbaşı")},
 'id': {'title': "🎁 SIAPA YANG MEMBAWA KADO?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 73",
        'desc': ("Kartun Tahun Baru untuk anak\n\n"
                 "🎁 Filya berlari masuk membawa kado — dan jatuh! “Untung kejutannya tidak pecah!” Siapa yang membawa kado di tiap negara?\n\n"
                 "Tiga tebakan: burung pengantar pos (Topa), satu kakek untuk seluruh dunia (Filya), tiap negara punya tamunya sendiri (Ron). "
                 "Tapi burung asli lebih kecil dari kado! Jadi mereka main jalan-jalan. "
                 "Ke Amerika dan Inggris datang Sinterklas: anak-anak menggantung kaus kaki besar di perapian, lalu menaruh kue dan segelas susu untuknya. "
                 "Di Jerman, tanggal 6 Desember, anak-anak mengkilapkan sepatu bot, dan Santo Nikolas mengisinya dengan permen. "
                 "Ke Spanyol datang tiga raja ajaib, ke Italia datang Nenek Befana yang baik. Di Finlandia ada Joulupukki — bisakah kamu mengucapkannya? "
                 "Di Tahun Baru, Kakek Salju dan Gadis Salju datang ke rumah Barsik dan teman-temannya. Tebakan Ron betul: tiap negara punya tamu baiknya! "
                 "Kita juga bisa memberi, tanpa celengan pun bisa: Ron memberi Pik tulang kesukaannya, Barsik menyanyi untuk Topa, Topa mencuci piring, Pik memberi Filya gambar — dan burung-burung dapat biji-bijian. Memberi sama senangnya dengan menerima! "
                 "Kebiasaan baik: perapian dan lilin hanya bersama orang dewasa; habis makan malam-malam, gosok gigi; kado orang lain jangan diintip sebelum waktunya; dan untuk kado apa pun, bilang terima kasih. "
                 "Teka-teki dan permainan “Siapa datang ke mana?”: kaus kaki di Amerika, sepatu bot di Jerman, sepatu di Spanyol — dan siapa yang datang ke kulkas malam-malam? "
                 "Lalu apa isi kejutan Filya, yang ringan sekali dan tidak bisa pecah? Jawabannya ada di akhir! "
                 "Dan kenapa di bola pohon semuanya bengkok?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang kado, berbagi, dan perayaan akhir tahun di seluruh dunia.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
