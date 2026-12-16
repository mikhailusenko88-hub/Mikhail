# Названия и описания серии 72 «Апчхи?!» (почему мы чихаем) на 10 языках для YouTube. В perevod/<сборка>.json → ключ "yt".
# Русское: «🤧 АПЧХИ?! Кто щекочет в носу | Кот Барсик | Новая серия 72». Первая часть названия (до « | ») — она же на обложке, чих — как его пишут в языке:
#   ACHOO?! / ¡ACHÍS?! / ATCHIM?! / आक्छीं?! / HATSCHI?! / ATCHOUM ?! / هاتشو؟! / ハクション？！ / HAPŞU?! / HACIH?!  (в репликах ar чих — словами «أنا أعطس!»: звук голос не прочтёт, на обложке — звуком).
# Вид — как yt71.py: {язык: {'title', 'desc'}}, дальше в названии — бренд | главный запрос | «серия» N (trTitle в lang_lib.js). Вопрос серии — как в tr72.py; последний вопрос — вопрос серии 73 (шапка tr73.py).
# tr: первая строка описания — строка lang_lib.js, чтобы trDesc её не задвоил; мытьё — просто «sabunla yıkarız». ja: первая строка — 子供向けアニメ：…（日本語）。
#   id: без строки поиска, без строки о голосе, без хэштегов и без «é». ar — без строки 🐱. Пятый хэштег — тема серии (чих).
# Наука и правила — как в репликах: носу щекотно — чих выдувает пылинку; чихаем в локоток или в платочек; моем руки с мылом; нос не зажимаем; перец близко не нюхаем; при простуде с чихом вылетают микробы.
# Сюрприз Фили — просто подарок с бантом, что внутри, не говорим. Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt72.py печатает обе длины).
YT = {
 'en': {'title': "🤧 ACHOO?! | Barsik the Cat | Cartoon for Kids | Episode 72",
        'desc': ("🤧 “Achoo!” Topa sneezes so hard that Ron falls over! He sneezed yesterday, and again today. Why do we sneeze?\n\n"
                 "Three guesses: the nose is saying hello (Ron), Topa got cold (Filya), something flew into his nose (Topa). "
                 "Ron tries to sneeze on purpose, even with a jump — no luck! The nose sneezes by itself, when it needs to. "
                 "The friends stand in the frost and count to five: they're all cold, but only Ron sneezes — a snowflake tickled his nose! So it's not the cold. "
                 "At home, a feather flies out of Topa's pillow. Filya tickles his nose with it — achoo! — and the feather flies all the way to the closet! Topa guessed right! "
                 "Inside the nose there are tiny hairs, like guards. A speck of dust touches a hair, the nose tickles, we take a deep breath — and the sneeze blows the dust out! A vacuum cleaner sucks things in, and a sneeze blows them out. "
                 "Try it at home: put a little piece of paper on your palm and blow. It'll fly away! "
                 "Important: we don't sniff pepper up close — it stings your nose and eyes. And we don't pinch our noses when we sneeze: the sneeze is very strong, and your ears will hurt. "
                 "Did you know? When we sneeze, our eyes close by themselves. Cats sneeze, and so do elephants! And puppies sneeze when they play, to say: I'm just playing! "
                 "When we have a cold, germs fly out with the sneeze in tiny drops, right across the room. So we sneeze into our elbow or into a tissue, and then wash our hands with soap. We also let fresh air into the room and wipe away the dust. And if someone sneezes, we say: bless you! "
                 "Riddles (Ron? No, a sneeze! An octopus? No, soap!) and the game “Achoo or no achoo?”: dust in your nose, a snowflake, a fridge (Ron gets it wrong and does a somersault!), a ball under the sofa, soup with pepper, sleeping Topa and a cold. "
                 "In the evening, Filya brings a gift with a bow: it's a Christmas surprise! Who brings the gifts in different countries?\n\n"
                 "A kind educational cartoon for kids about sneezing: why we sneeze, how the nose cleans itself, and why we sneeze into our elbow and wash our hands.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #sneeze #learningforkids")},
 'es': {'title': "🤧 ¡ACHÍS?! | Barsik el Gato | Dibujos animados para niños | Episodio 72",
        'desc': ("🤧 «¡Achís!» Topa estornuda tan fuerte que Ron se cae. Ayer estornudó, ¡y hoy otra vez! ¿Por qué estornudamos?\n\n"
                 "Tres ideas: es la nariz que saluda (Ron), Topa tiene frío (Filya), se le metió algo en la nariz (Topa). "
                 "Ron intenta estornudar a propósito, hasta con un salto, ¡y no le sale! La nariz estornuda sola, cuando le hace falta. "
                 "Los amigos esperan en el frío y cuentan hasta cinco: todos tienen frío, pero solo estornuda Ron, ¡porque un copo le hizo cosquillas en la nariz! Entonces no es por el frío. "
                 "En casa, de la almohada de Topa sale una plumita. Filya le hace cosquillas en la nariz… ¡achís! ¡Y la plumita vuela hasta el armario! ¡Topa acertó! "
                 "Dentro de la nariz hay pelitos chiquititos, como guardias. El polvito toca un pelito, da cosquillas, respiramos hondo, ¡y el estornudo saca el polvito soplando! La aspiradora aspira, y el estornudo sopla. "
                 "Háganlo en casa: pongan un papelito en la mano y soplen. ¡Saldrá volando! "
                 "Importante: no olemos la pimienta de cerca, porque pica en la nariz y en los ojos. Y no nos tapamos la nariz al estornudar: el estornudo es muy fuerte, y dolerán los oídos. "
                 "¿Sabían que al estornudar los ojos se cierran solos? ¡Los gatos también estornudan, y los elefantes! Y los cachorritos estornudan al jugar, para decir: ¡solo estoy jugando! "
                 "Con un resfrío, los microbios salen con el estornudo en gotitas y pueden cruzar todo el cuarto. Por eso estornudamos en el codo o en un pañuelo, y nos lavamos las manos con jabón. También ventilamos el cuarto y limpiamos el polvo. Y si alguien estornuda, le decimos: ¡salud! "
                 "Adivinanzas (¿Ron? ¡No, el estornudo! ¿Un pulpo? ¡No, el jabón!) y el juego «¿Achís o no achís?»: polvito en la nariz, un copo de nieve, un refrigerador (¡Ron se equivoca y da una voltereta!), una pelota bajo el sofá, sopa con pimienta, Topa dormido y un resfrío. "
                 "De noche, Filya trae un regalo con lacito: ¡es una sorpresa de Navidad! ¿Quién trae los regalos en cada país?\n\n"
                 "Dibujos animados educativos para niños sobre el estornudo: por qué estornudamos, cómo se limpia la nariz y por qué estornudamos en el codo y nos lavamos las manos.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #estornudo #niños")},
 'pt': {'title': "🤧 ATCHIM?! | Barsik o Gato | Desenho animado infantil | Episódio 72",
        'desc': ("🤧 “Atchim!” O Topa espirra tão forte que o Ron cai! Ontem ele espirrou, e hoje de novo. Por que a gente espirra?\n\n"
                 "Três palpites: é o nariz que cumprimenta (Ron), o Topa está com frio (Filya), entrou alguma coisa no nariz dele (Topa). "
                 "O Ron tenta espirrar de propósito, até pulando — e não sai! O nariz espirra sozinho, quando precisa. "
                 "Os amigos ficam no frio e contam até cinco: todo mundo sente frio, mas só o Ron espirra — um floco de neve fez cócegas no nariz dele! Então não é por causa do frio. "
                 "Em casa, sai uma peninha do travesseiro do Topa. O Filya faz cócegas no nariz dele — atchim! — e a peninha voa até o armário! O Topa acertou! "
                 "Dentro do nariz tem pelinhos bem pequenos, que nem guardas. A poeirinha toca num pelinho, dá cócegas, a gente respira fundo — e o espirro sopra a poeirinha para fora! O aspirador puxa, e o espirro sopra. "
                 "Façam em casa: coloquem um papelzinho na mão e soprem. Ele sai voando! "
                 "Importante: a gente não cheira pimenta de perto, ela arde no nariz e nos olhos. E não tapa o nariz na hora de espirrar: o espirro é bem forte, e o ouvido dói. "
                 "Vocês sabiam? Quando a gente espirra, os olhos fecham sozinhos. Os gatos também espirram, e os elefantes! E os cachorrinhos espirram brincando, para dizer: é só brincadeira! "
                 "No resfriado, os micróbios saem com o espirro em gotinhas e podem atravessar o quarto todo. Por isso a gente espirra no cotovelo ou no lencinho, e lava as mãos com sabão. Também areja o quarto e tira o pó. E se alguém espirrar, a gente diz: saúde! "
                 "Adivinhas (o Ron? Não, o espirro! Um polvo? Não, o sabão!) e o jogo “Atchim ou não atchim?”: poeirinha no nariz, um floco de neve, uma geladeira (o Ron erra e dá uma cambalhota!), uma bola debaixo do sofá, sopa com pimenta, o Topa dormindo e o resfriado. "
                 "À noite, o Filya traz um presente com lacinho: é uma surpresa de Natal! Quem traz os presentes em cada país?\n\n"
                 "Desenho educativo para crianças sobre o espirro: por que a gente espirra, como o nariz se limpa e por que espirramos no cotovelo e lavamos as mãos.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #espirro")},
 'hi': {'title': "🤧 आक्छीं?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 72",
        'desc': ("🤧 “आक्छीं!” टोपा इतने ज़ोर से छींकता है कि रॉन गिर जाता है! कल भी छींका था, और आज फिर! हमें छींक क्यों आती है?\n\n"
                 "तीन अंदाज़े: नाक नमस्ते करती है (रॉन), टोपा को ठंड लगी है (फ़िल्या), नाक में कुछ घुस गया (टोपा)। "
                 "रॉन जानबूझकर छींकने की कोशिश करता है, कूदकर भी — पर छींक नहीं आती! नाक ख़ुद छींकती है, जब उसे ज़रूरत हो। "
                 "दोस्त ठंड में खड़े होकर पाँच तक गिनते हैं: ठंड सबको लगती है, पर छींकता सिर्फ़ रॉन है — बर्फ़ के फाहे ने उसकी नाक में गुदगुदी की! यानी ठंड की बात नहीं है। "
                 "घर पर टोपा के तकिए से एक पंख निकलता है। फ़िल्या उससे टोपा की नाक में गुदगुदी करता है — आक्छीं! — और पंख अलमारी तक उड़ जाता है! टोपा सही था! "
                 "नाक के अंदर नन्हे-नन्हे बाल होते हैं, पहरेदार जैसे। धूल का कण बाल को छूता है, गुदगुदी होती है, हम गहरी साँस लेते हैं — और छींक धूल को बाहर उड़ा देती है! वैक्यूम क्लीनर खींचता है, और छींक बाहर उड़ाती है। "
                 "घर पर करके देखो: हथेली पर काग़ज़ का टुकड़ा रखो और फूँको। वो उड़ जाएगा! "
                 "ज़रूरी बात: काली मिर्च को पास से नहीं सूँघते, वो नाक और आँखों में जलती है। और छींकते समय नाक नहीं दबाते: छींक बहुत तेज़ होती है, कानों में दर्द होगा। "
                 "क्या तुम जानते हो? छींकते समय आँखें ख़ुद बंद हो जाती हैं। बिल्लियाँ भी छींकती हैं, और हाथी भी! और पिल्ले खेलते समय छींकते हैं, यानी: मैं बस खेल रहा हूँ! "
                 "ज़ुकाम में छींक के साथ कीटाणु नन्ही बूँदों में उड़ते हैं और पूरे कमरे के पार जा सकते हैं। इसलिए कोहनी में या रूमाल में छींकते हैं, और साबुन से हाथ धोते हैं। कमरे में ताज़ी हवा भी लाते हैं और धूल पोंछते हैं। और कोई छींके, तो कहते हैं: जीते रहो! "
                 "पहेलियाँ (रॉन? नहीं, छींक! ऑक्टोपस? नहीं, साबुन!) और खेल “आक्छीं या नहीं?”: नाक में धूल, बर्फ़ का फाहा, फ़्रिज (रॉन ग़लती करता है और गुलाटी मारता है!), सोफ़े के नीचे गेंद, काली मिर्च वाला सूप, सोता हुआ टोपा और ज़ुकाम। "
                 "शाम को फ़िल्या फ़ीते वाला तोहफ़ा लाता है: ये क्रिसमस का सरप्राइज़ है! अलग-अलग देशों में तोहफ़े कौन लाता है?\n\n"
                 "छींक के बारे में बच्चों का प्यारा शैक्षिक कार्टून: हमें छींक क्यों आती है, नाक ख़ुद को कैसे साफ़ करती है, और कोहनी में क्यों छींकते हैं और हाथ क्यों धोते हैं।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #छींक")},
 'de': {'title': "🤧 HATSCHI?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 72",
        'desc': ("🤧 „Hatschi!“ Topa niest so stark, dass Ron umfällt! Gestern hat er geniest, und heute schon wieder. Warum niesen wir?\n\n"
                 "Drei Ideen: Die Nase begrüßt uns (Ron), Topa ist kalt (Filya), ihm ist was in die Nase geflogen (Topa). "
                 "Ron will mit Absicht niesen, sogar mit Hüpfen – es klappt nicht! Die Nase niest von allein, wenn sie muss. "
                 "Die Freunde stehen im Frost und zählen bis fünf: Kalt ist allen, aber nur Ron niest – eine Schneeflocke hat seine Nase gekitzelt! Am Frost liegt's also nicht. "
                 "Zu Hause fliegt eine Feder aus Topas Kissen. Filya kitzelt ihm damit die Nase – hatschi! – und die Feder fliegt bis zum Schrank! Topa hatte recht! "
                 "In der Nase sind winzige Härchen, wie Wächter. Ein Staubkorn berührt ein Härchen, es kitzelt, wir atmen tief ein – und der Nieser pustet das Staubkorn raus! Der Staubsauger saugt ein, und der Nieser pustet raus. "
                 "Probiert das zu Hause: Legt ein Stückchen Papier auf die Hand und pustet. Es fliegt davon! "
                 "Wichtig: An Pfeffer schnuppern wir nicht nah dran, er brennt in der Nase und in den Augen. Und beim Niesen halten wir die Nase nicht zu: So ein Nieser ist sehr stark, sonst tun die Ohren weh. "
                 "Wusstet ihr das? Beim Niesen gehen die Augen von selbst zu. Katzen niesen auch, und Elefanten! Und Welpen niesen beim Spielen und sagen damit: Ich spiel doch nur! "
                 "Bei Schnupfen fliegen die Keime beim Niesen mit kleinen Tröpfchen raus, bis quer durchs ganze Zimmer. Darum niesen wir in die Armbeuge oder ins Taschentuch und waschen die Hände mit Seife. Wir lüften auch das Zimmer und wischen den Staub weg. Und wenn jemand niest, sagen wir: Gesundheit! "
                 "Rätsel (Ron? Nein, der Nieser! Ein Krake? Nein, die Seife!) und das Spiel „Hatschi oder nicht hatschi?“: Staub in der Nase, eine Schneeflocke, ein Kühlschrank (Ron irrt sich und macht einen Purzelbaum!), ein Ball unterm Sofa, Suppe mit Pfeffer, Topa im Schlaf und ein Schnupfen. "
                 "Am Abend bringt Filya ein Geschenk mit Schleife: eine Weihnachtsüberraschung! Wer bringt die Geschenke in anderen Ländern?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über das Niesen: warum wir niesen, wie sich die Nase putzt und warum wir in die Armbeuge niesen und die Hände waschen.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #niesen")},
 'fr': {'title': "🤧 ATCHOUM ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 72",
        'desc': ("🤧 « Atchoum ! » Topa éternue si fort que Ron tombe ! Hier, il a éternué, et aujourd'hui, encore. Pourquoi on éternue ?\n\n"
                 "Trois idées : c'est le nez qui dit bonjour (Ron), Topa a froid (Filya), quelque chose est entré dans son nez (Topa). "
                 "Ron essaie d'éternuer exprès, même en sautant… et ça ne vient pas ! Le nez éternue tout seul, quand il en a besoin. "
                 "Les amis attendent dans le froid et comptent jusqu'à cinq : tout le monde a froid, mais seul Ron éternue… un flocon lui a chatouillé le nez ! Ce n'est donc pas le froid. "
                 "À la maison, une plume sort de l'oreiller de Topa. Filya lui chatouille le nez avec… atchoum ! Et la plume vole jusqu'à l'armoire ! Topa avait raison ! "
                 "Dans le nez, il y a de tout petits poils, comme des gardiens. Une poussière touche un petit poil, ça chatouille, on inspire à fond… et l'éternuement souffle la poussière dehors ! L'aspirateur aspire, et l'éternuement souffle. "
                 "Essayez chez vous : mettez un petit papier sur votre main et soufflez. Il s'envole ! "
                 "Important : on ne sent pas le poivre de près, il pique le nez et les yeux. Et on ne se pince pas le nez quand on éternue : un éternuement, c'est très fort, et les oreilles font mal. "
                 "Le saviez-vous ? Quand on éternue, les yeux se ferment tout seuls. Les chats éternuent aussi, et les éléphants ! Et les chiots éternuent en jouant, pour dire : je joue, c'est tout ! "
                 "Avec un rhume, les microbes s'envolent dans des gouttelettes et peuvent traverser toute la pièce. Alors, on éternue dans son coude ou dans un mouchoir, et on se lave les mains avec du savon. On aère aussi la chambre, et on enlève la poussière. Et si quelqu'un éternue, on lui dit : à tes souhaits ! "
                 "Des devinettes (Ron ? Non, l'éternuement ! Une pieuvre ? Non, le savon !) et le jeu « Atchoum, ou pas atchoum ? » : une poussière dans le nez, un flocon, un frigo (Ron se trompe et fait une roulade !), une balle sous le canapé, une soupe au poivre, Topa qui dort et un rhume. "
                 "Le soir, Filya apporte un cadeau avec un nœud : c'est une surprise de Noël ! Qui apporte les cadeaux dans chaque pays ?\n\n"
                 "Un dessin animé éducatif pour enfants sur l'éternuement : pourquoi on éternue, comment le nez se nettoie, et pourquoi on éternue dans son coude et on se lave les mains.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #éternuer")},
 'ar': {'title': "🤧 هاتشو؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 72",
        'desc': ("🤧 هاتشو! يعطس توبا بقوة فيقع رون! عطس أمس، واليوم مرة أخرى. لماذا نعطس؟\n\n"
                 "ثلاث أفكار: الأنف يسلم علينا (رون)، توبا بردان (فيليا)، دخل شيء في أنفه (توبا). "
                 "يحاول رون أن يعطس حين يريد، حتى مع القفز، فلا يستطيع! الأنف يعطس وحده عند الحاجة. "
                 "يقف الأصدقاء في الصقيع ويعدون إلى خمسة: كلهم بردوا، لكن رون وحده عطس، لأن ندفة ثلج دغدغت أنفه! إذن ليس السبب البرد. "
                 "في البيت تخرج ريشة من وسادة توبا. يدغدغ فيليا أنفه بها، هاتشو! فتطير الريشة إلى الخزانة! فكرة توبا صحيحة! "
                 "في الأنف شعيرات صغيرة، مثل الحراس. حبة غبار تلمس شعيرة فتدغدغ الأنف، فنأخذ شهيقا عميقا، والعطسة تنفخ الغبار خارجا! المكنسة تسحب، والعطسة تنفخ. "
                 "جربوا في البيت: ضعوا ورقة صغيرة على أيديكم وانفخوا، فتطير! "
                 "مهم: لا نشم الفلفل عن قرب، فهو يحرق الأنف والعينين. ولا نسد أنفنا عند العطس: العطسة قوية، وستؤلمنا آذاننا. "
                 "هل تعلمون؟ حين نعطس تنغلق عيوننا وحدها. القطط تعطس أيضا، والفيلة كذلك! والجراء تعطس وهي تلعب، لتقول: أنا ألعب فقط! "
                 "في الزكام تخرج الجراثيم مع العطسة في قطرات صغيرة، وقد تعبر الغرفة كلها. لذلك نعطس في الكوع أو في منديل، ونغسل أيدينا بالصابون. وندخل إلى الغرفة هواء نقيا ونمسح الغبار. وإذا عطس أحد، نقول له: صحة! "
                 "ألغاز (رون؟ لا، العطاس! أخطبوط؟ لا، الصابون!)، ولعبة «نعطس أم لا؟»: غبار في الأنف، ندفة ثلج، ثلاجة (رون يخطئ فيتشقلب!)، كرة تحت الأريكة، حساء بالفلفل، توبا النائم، والزكام. "
                 "وفي المساء يأتي فيليا بهدية عليها شريط: إنها مفاجأة العيد! من يجلب الهدايا في كل بلد؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن العطس: لماذا نعطس، وكيف ينظف الأنف نفسه، ولماذا نعطس في الكوع ونغسل أيدينا، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #العطس")},
 'ja': {'title': "🤧 ハクション？！ | ねこのバルシク | 子供向けアニメ | 第72話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🤧 「ハクション！」トパの、おおきな、くしゃみで、ロンが、ころんじゃった！きのうも、きょうも、くしゃみ。どうして、くしゃみが、でるのでしょう？"
                 "考えは三つ：はなの、ごあいさつ（ロン）、トパは、さむい（フィーリャ）、はなに、なにか、はいった（トパ）。"
                 "ロンは、わざと、くしゃみを、しようとして、ジャンプ！でも、でません。いつ、くしゃみするかは、はなが、きめるのです。"
                 "さむい、そとで、いつつ、かぞえて、まちます。みんな、さむいのに、くしゃみが、でたのは、ロンだけ。はなに、ゆきが、のって、くすぐったかったのです！さむさの、せいでは、ありません。"
                 "おうちで、トパの、まくらから、はねが、でてきました。フィーリャが、はねで、トパの、はなを、くすぐると…ハクション！はねは、タンスまで、とんでいきました。トパの考えが、あたり！"
                 "はなの、なかには、みはりばんみたいな、ちいさな、けが、あります。ほこりが、けに、さわると、くすぐったい。おおきく、すって、くしゃみで、ほこりを、ふきとばします！そうじきは、すいこんで、くしゃみは、ふきだすのです。"
                 "おうちで、やってみてね：ちいさな、かみを、てのひらに、のせて、ふいてみよう。とんでいくよ！"
                 "たいせつな、こと：こしょうは、ちかくで、かがないでね。はなも、おめめも、ひりひりします。くしゃみの、とき、はなを、つままないでね。くしゃみは、とても、つよいので、みみが、いたくなります。"
                 "しってた？くしゃみを、すると、おめめは、かってに、とじます。ねこも、ぞうも、くしゃみを、します！こいぬは、あそぶ、ときも、くしゃみを、して、「あそびだよ」って、いっているのです。"
                 "かぜを、ひくと、ばいきんが、くしゃみの、しぶきと、いっしょに、おへやの、はしまで、とどくことも、あります。だから、くしゃみは、ひじの、うちがわか、ハンカチに。そのあと、せっけんで、てを、あらおうね。おへやの、くうきを、いれかえて、ほこりも、ふこう。だれかが、くしゃみを、したら、「おだいじに」！"
                 "なぞなぞ（ロン？いいえ、くしゃみ！タコ？いいえ、せっけん！）と、「くしゃみ、でる？でない？」ゲーム。はなの、ほこり、ゆき、れいぞうこ（ロンは、まちがえて、でんぐりがえり！）、ソファの、したの、ボール、こしょうの、スープ、ねてる、トパ、そして、かぜ。"
                 "よる、フィーリャが、リボンつきの、プレゼントを、もってきました。クリスマスの、サプライズ！いろんな、くにで、プレゼントを、とどけるのは、だれ？\n\n"
                 "どうして、くしゃみが、でるのか、はなは、どうやって、きれいに、なるのか、どうして、ひじの、うちがわで、くしゃみを、して、てを、あらうのかを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #くしゃみ")},
 'tr': {'title': "🤧 HAPŞU?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 72",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🤧 “Hapşu!” Topa öyle kuvvetli hapşırıyor ki Ron yere düşüyor! Dün hapşırdı, bugün yine. Neden hapşırırız?\n\n"
                 "Üç tahmin: burun selam veriyor (Ron), Topa üşüdü (Filya), burnuna bir şey kaçtı (Topa). "
                 "Ron bilerek hapşırmaya çalışıyor, zıplıyor bile, ama olmuyor! Burun gerektiğinde kendi hapşırır. "
                 "Arkadaşlar soğukta durup beşe kadar sayıyor: hepsi üşüyor, ama sadece Ron hapşırıyor, çünkü bir kar tanesi burnunu gıdıkladı! Demek soğuktan değil. "
                 "Evde Topa'nın yastığından bir tüy uçuyor. Filya bu tüyle onun burnunu gıdıklıyor: hapşu! Tüy dolaba kadar uçuyor! Topa'nın tahmini doğru! "
                 "Burnun içinde bekçi gibi minicik kıllar var. Toz tanesi kıla değer, burun gıdıklanır, derin bir nefes alırız ve hapşırık tozu dışarı üfler! Elektrik süpürgesi içine çeker, hapşırık dışarı üfler. "
                 "Bunu evde deneyin: avucunuza küçük bir kâğıt koyup üfleyin. Uçup gider! "
                 "Önemli: karabiberi yakından koklamayız, burnu da gözleri de yakar. Hapşırırken burnumuzu sıkmayız: hapşırık çok güçlüdür, kulaklarımız ağrır. "
                 "Biliyor muydunuz? Hapşırınca gözlerimiz kendi kapanır. Kediler de hapşırır, filler de! Köpek yavruları ise oynarken hapşırır, yani: sadece oynuyorum! "
                 "Nezle olunca mikroplar hapşırıkla, damlacıklarla uçar ve bütün odayı geçebilir. O yüzden dirseğimizin içine ya da mendile hapşırırız, ellerimizi de sabunla yıkarız. Odayı havalandırır, tozu sileriz. Biri hapşırırsa “Çok yaşa!” deriz. "
                 "Bilmeceler (Ron mu? Hayır, hapşırık! Ahtapot mu? Hayır, sabun!) ve “Hapşu mu, değil mi?” oyunu: burunda toz, kar tanesi, buzdolabı (Ron yanılıyor ve takla atıyor!), kanepenin altındaki top, karabiberli çorba, uyuyan Topa ve nezle. "
                 "Akşam Filya kurdeleli bir hediye getiriyor: bir Noel sürprizi! Farklı ülkelerde hediyeleri kim getirir?\n\n"
                 "Hapşırık hakkında sevimli, eğitici bir çizgi film: neden hapşırırız, burun kendini nasıl temizler, neden dirseğimizin içine hapşırır ve ellerimizi yıkarız.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #hapşırık")},
 'id': {'title': "🤧 HACIH?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 72",
        'desc': ("🤧 “Hacih!” Topa bersin keras sekali sampai Ron jatuh! Kemarin dia bersin, hari ini lagi. Kenapa kita bersin?\n\n"
                 "Tiga tebakan: hidung sedang menyapa kita (Ron), Topa kedinginan (Filya), ada yang masuk ke hidungnya (Topa). "
                 "Ron mencoba bersin dengan sengaja, sampai melompat — tetap tidak bisa! Hidung bersin sendiri kalau perlu. "
                 "Mereka berdiri di luar yang dingin dan menghitung sampai lima: semua kedinginan, tapi cuma Ron yang bersin — hidungnya digelitik salju! Jadi bukan karena dingin. "
                 "Di rumah, ada bulu terbang dari bantal Topa. Filya menggelitik hidung Topa — hacih! — dan bulunya terbang sampai ke lemari! Tebakan Topa betul! "
                 "Di dalam hidung ada rambut halus, seperti penjaga. Debu menyentuh rambut halus, hidung jadi geli, kita tarik napas dalam — dan bersin meniup debunya keluar! Penyedot debu menyedot, bersin meniup. "
                 "Coba di rumah: taruh sobekan kertas di tangan, lalu tiup. Pasti terbang! "
                 "Penting: lada jangan dicium dari dekat, perih di hidung dan di mata. Waktu bersin, hidung jangan dipencet: bersin itu kuat sekali, nanti telinga sakit. "
                 "Tahukah kalian? Waktu bersin, mata kita tertutup sendiri. Kucing juga bersin, gajah juga! Anak anjing bersin waktu bermain, artinya: aku cuma main-main! "
                 "Kalau pilek, kuman keluar bersama percikan bersin dan bisa sampai ke ujung kamar. Makanya kita bersin ke dalam siku atau ke tisu, lalu cuci tangan pakai sabun. Udara kamar diganti dan debunya dilap. Kalau ada yang bersin, kita bilang: semoga sehat! "
                 "Teka-teki (Ron? Bukan, bersin! Gurita? Bukan, sabun!) dan permainan “Hacih atau tidak?”: debu di hidung, salju, kulkas (Ron salah dan harus koprol!), bola di bawah sofa, sup pakai lada, Topa yang tidur, dan pilek. "
                 "Malam hari, Filya membawa kado berpita: ini kejutan Natal! Siapa yang membawa kado di tiap negara?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang bersin: kenapa kita bersin, bagaimana hidung membersihkan diri, dan kenapa kita bersin ke dalam siku dan mencuci tangan.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
