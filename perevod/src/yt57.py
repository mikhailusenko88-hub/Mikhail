# Названия и описания серии 57 «Почему ёлку украшают огоньками?!» (к Рождеству 25.12) на 10 языках для YouTube (09.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🎄 ПОЧЕМУ ЁЛКУ УКРАШАЮТ ОГОНЬКАМИ?! Праздник света | Кот Барсик | Новая серия 57» (подзаголовок «Праздник света» в названия других языков не входит — вид как в yt54).
# Вид — как yt54.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 56 (tr56.py) и в начале 57 (tr57.py): Why do we put lights on the Christmas tree? /
#   ¿Por qué el árbol de Navidad tiene luces? / Por que a árvore de Natal tem luzinhas? / नए साल के पेड़ पर बत्तियाँ क्यों लगाते हैं? / Warum hängen Lichter am Weihnachtsbaum? /
#   Pourquoi on met des lumières sur le sapin de Noël ? / لماذا نزين الشجرة بالأضواء؟ / どうして、もみの木を、あかりで、かざるの？ / Yılbaşı ağacına neden ışık takarız? / Kenapa pohon cemara dihias lampu?
# Праздник в названии: en Christmas, es Navidad, pt Natal, de Weihnachten (Weihnachtsbaum), fr Noël (sapin de Noël); ar / hi / id / tr / ja — новогодняя ёлка и Новый год, без слова «Рождество»
#   (ar شجرة رأس السنة, hi नए साल, id pohon cemara, tr yılbaşı ağacı, ja もみの木). В сюжете описания «Рождество» — прямо, как в репликах (25 декабря во многих странах, у Барсика — 7 января).
# Первая строка описания после строки поиска языка — праздничный запрос: en «Christmas cartoon for kids», es «Dibujos animados de Navidad para niños», pt «Desenho animado de Natal»,
#   de «Weihnachts-Zeichentrick für Kinder», fr «Dessin animé de Noël pour enfants», ar «كرتون رأس السنة للأطفال», hi «नए साल का कार्टून बच्चों के लिए», id «Kartun Tahun Baru untuk anak»,
#   tr «Çocuklar için yılbaşı çizgi filmi», ja «お正月の子供向けアニメ». Для en/es/pt/de/fr/ar/hi/id строку поиска ставит trDesc (lang_lib.js) перед описанием — праздничная строка идёт сразу за ней.
# tr и ja: первая строка — нынешняя строка lang_lib.js (TR_CFG), чтобы trDesc её не задвоил; праздничный запрос — второй строкой, отдельным абзацем.
# id: без строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é». ar — без строки 🐱 (как в yt56).
# Хэштеги праздника: en #christmas, es #navidad, pt #natal, de #weihnachten, fr #noël, ar #رأس_السنة, hi #नयासाल, tr #yılbaşı, ja #お正月.
# Слова — как в tr57.py: огоньки = lights / luces / luzinhas / बत्तियाँ / Lichter / lumières / الأضواء / あかり / ışıklar / lampu; гирлянда = string of lights / guirnalda / pisca-pisca / झालर /
#   Lichterkette / guirlande / سلسلة الأضواء / イルミネーション / ışık zinciri / lampu kelap-kelip; ёлка (дерево) = fir tree / abeto / pinheiro / देवदार / Tanne / sapin / الصنوبرة / もみの木 / çam /
#   pohon cemara; Дед Мороз = Santa / Santa / Papai Noel / सांता / Weihnachtsmann / Père Noël / بابا نويل / サンタさん / Noel Baba / Sinterklas. Игра «Светится или не светится?» — как в tr57.py.
# Безопасность — как в репликах: гирлянду включают только взрослые; свечки на ёлку не ставим.
# Последний вопрос — название 58-й: Why do snowflakes fall slowly? / ¿Por qué los copos de nieve caen despacio? / Por que os flocos de neve caem devagar? / बर्फ़ के फाहे धीरे-धीरे क्यों गिरते हैं? /
#   Warum fallen Schneeflocken so langsam? / Pourquoi les flocons tombent lentement ? / لماذا تسقط ندف الثلج ببطء؟ / 雪は、どうして、ゆっくり、おちるの？ / Kar taneleri neden yavaş düşer? /
#   Kenapa kepingan salju turun pelan?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt57.py печатает обе длины; 🎄 в UTF-16 — 2 знака). Полный вопрос влез в en, pt, ar, ja, tr, id (ar — с «شجرة رأس السنة» вместо «الشجرة»). Не влез — сокращено:
#   es «¿POR QUÉ BRILLA EL ÁRBOL DE NAVIDAD?» (с полным вопросом «¿POR QUÉ EL ÁRBOL DE NAVIDAD TIENE LUCES?!» — 105/106; с «?!» — 100/101, поэтому один «?»);
#   de «WARUM LEUCHTET DER WEIHNACHTSBAUM?!» (полный «WARUM HÄNGEN LICHTER AM WEIHNACHTSBAUM?!» — 103/104);
#   fr «POURQUOI LE SAPIN DE NOËL BRILLE ?!» (полный «POURQUOI ON MET DES LUMIÈRES SUR LE SAPIN DE NOËL ?!» — 111/112);
#   hi «नए साल पर बत्तियाँ क्यों?!» (полный «नए साल के पेड़ पर बत्तियाँ क्यों लगाते हैं?!» — 115/116; «नए साल के पेड़ पर बत्तियाँ क्यों?!» — 105/106).
YT = {
 'en': {'title': "🎄 WHY DO WE PUT LIGHTS ON THE CHRISTMAS TREE?! | Barsik the Cat | Cartoon for Kids | Episode 57",
        'desc': ("Christmas cartoon for kids\n\n"
                 "🎄 Ron runs to the decorated Christmas tree — and falls! And lights are twinkling on the tree: red, blue, yellow. Why do we put lights on the Christmas tree?\n\n"
                 "Three guesses: so that Santa finds the house (Ron), so that the tree is warm (Topa), so that the night is bright and cheerful (Filya). "
                 "The lights hardly give any warmth — and the tree doesn't need warmth: it stays green all winter. "
                 "People light lights all over the world, not only for Santa. "
                 "Tangerines ripen in winter — that's why they're there at New Year; riddles about the fir tree and the string of lights. "
                 "Pik draws a tree with lights on the longest night: long, long ago, on the longest nights, people lit fires to make it bright and happy, and to wait for the sun to turn toward spring; "
                 "the fir tree is green all winter, the lights on it are like little stars, and the star on top is the brightest. "
                 "Long ago people put candles on the tree, and now electric lights — that's safer; only grown-ups turn on the string of lights. "
                 "In many countries, Christmas is on December 25; where Barsik lives, there's New Year, and Christmas on January 7. "
                 "The game “Does it glow or not?”. "
                 "And why do snowflakes fall slowly?\n\n"
                 "A kind educational cartoon for kids about lights, the Christmas tree and winter holidays.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #christmas #learningforkids")},
 'es': {'title': "🎄 ¿POR QUÉ BRILLA EL ÁRBOL DE NAVIDAD? | Barsik el Gato | Dibujos animados para niños | Episodio 57",
        'desc': ("Dibujos animados de Navidad para niños\n\n"
                 "🎄 Ron corre hacia el árbol de Navidad adornado… ¡y se cae! Y en el árbol parpadean luces: rojas, azules, amarillas. ¿Por qué el árbol de Navidad tiene luces?\n\n"
                 "Tres ideas: para que Santa encuentre la casa (Ron), para que el árbol tenga calor (Topa), para que de noche haya luz y alegría (Filya). "
                 "Las luces casi no calientan, y el árbol no necesita calor: está verde todo el invierno. "
                 "Las luces se encienden en todo el mundo, no solo para Santa. "
                 "Las mandarinas maduran en invierno, por eso están en Año Nuevo; adivinanzas sobre el abeto y la guirnalda. "
                 "Pik dibuja el árbol con luces en la noche más larga: hace mucho, en las noches más largas, se encendían fuegos para tener luz y alegría, y esperar que el sol vaya hacia la primavera; "
                 "el abeto está verde todo el invierno, sus luces son estrellitas, y la estrella de arriba es la más brillante. "
                 "Antes al árbol le ponían velas, y ahora luces eléctricas: es más seguro; la guirnalda la prenden solo los adultos. "
                 "En muchos países, el 25 de diciembre es Navidad; donde vive Barsik, hay Año Nuevo, y Navidad el 7 de enero. "
                 "El juego «¿Brilla o no brilla?». "
                 "¿Y por qué los copos de nieve caen despacio?\n\n"
                 "Dibujos animados educativos para niños sobre las luces, el árbol de Navidad y las fiestas de fin de año.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #navidad #niños")},
 'pt': {'title': "🎄 POR QUE A ÁRVORE DE NATAL TEM LUZINHAS?! | Barsik o Gato | Desenho animado infantil | Episódio 57",
        'desc': ("Desenho animado de Natal\n\n"
                 "🎄 O Ron corre até a árvore de Natal enfeitada — e cai! E na árvore piscam luzinhas: vermelhas, azuis, amarelas. Por que a árvore de Natal tem luzinhas?\n\n"
                 "Três palpites: pro Papai Noel achar a casa (Ron), pra árvore ficar quentinha (Topa), pra noite ficar clara e alegre (Filya). "
                 "As luzinhas quase não esquentam, e a árvore nem precisa de calor: ela é verde o inverno todo. "
                 "As luzinhas acendem no mundo todo, não só pro Papai Noel. "
                 "As tangerinas amadurecem no inverno, por isso tem tangerina no Ano Novo; adivinhas sobre o pinheiro e o pisca-pisca. "
                 "O Pik desenha a árvore com luzinhas na noite mais longa: há muito tempo, nas noites mais longas, acendiam fogos pra ter luz e alegria, e pra esperar o sol virar pra primavera; "
                 "o pinheiro é verde o inverno todo, as luzinhas são estrelinhas, e a estrela do topo brilha mais. "
                 "Antes punham velas na árvore, e agora luzinhas elétricas: é mais seguro; o pisca-pisca só os adultos ligam. "
                 "Em muitos países, 25 de dezembro é Natal; onde o Barsik mora, tem Ano Novo, e Natal em 7 de janeiro. "
                 "Brincadeira “Brilha ou não brilha?”. "
                 "E por que os flocos de neve caem devagar?\n\n"
                 "Desenho educativo para crianças sobre as luzinhas, a árvore de Natal e as festas de fim de ano.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #natal")},
 'hi': {'title': "🎄 नए साल पर बत्तियाँ क्यों?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 57",
        'desc': ("नए साल का कार्टून बच्चों के लिए\n\n"
                 "🎄 रॉन सजे हुए पेड़ की ओर दौड़ता है — और गिर जाता है! पेड़ पर बत्तियाँ टिमटिमा रही हैं: लाल, नीली, पीली। नए साल के पेड़ पर बत्तियाँ क्यों लगाते हैं?\n\n"
                 "तीन अंदाज़े: ताकि सांता घर ढूँढ ले (रॉन), ताकि पेड़ को गरमी मिले (टोपा), ताकि रात में उजाला और मज़ा रहे (फ़िल्या)। "
                 "बत्तियाँ लगभग गरम नहीं करतीं — और पेड़ को गरमी चाहिए भी नहीं, वो पूरी सर्दी हरा रहता है। "
                 "बत्तियाँ पूरी दुनिया में जलाई जाती हैं, सिर्फ़ सांता के लिए नहीं। "
                 "संतरे सर्दी में पकते हैं — इसलिए वो नए साल पर होते हैं; देवदार और झालर की पहेलियाँ। "
                 "पिक सबसे लंबी रात में बत्तियों वाला पेड़ बनाता है: बहुत पहले सबसे लंबी रातों में लोग आग जलाते थे, ताकि उजाला और ख़ुशी रहे, और सूरज के वसंत की ओर मुड़ने का इंतज़ार करते थे; "
                 "देवदार पूरी सर्दी हरा रहता है, उस पर बत्तियाँ तारों जैसी हैं, और सबसे ऊपर का तारा सबसे चमकीला है। "
                 "पहले पेड़ पर मोमबत्तियाँ लगाते थे, और अब बिजली की बत्तियाँ — ऐसे ज़्यादा सुरक्षित है; झालर सिर्फ़ बड़े ही जलाते हैं। "
                 "बहुत से देशों में 25 दिसंबर को क्रिसमस होता है; बार्सिक के यहाँ नया साल है, और क्रिसमस 7 जनवरी को। "
                 "खेल “चमकता है या नहीं चमकता?”। "
                 "और बर्फ़ के फाहे धीरे-धीरे क्यों गिरते हैं?\n\n"
                 "बत्तियों, नए साल के पेड़ और सर्दी के त्योहारों के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #नयासाल")},
 'de': {'title': "🎄 WARUM LEUCHTET DER WEIHNACHTSBAUM?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 57",
        'desc': ("Weihnachts-Zeichentrick für Kinder\n\n"
                 "🎄 Ron rennt zum geschmückten Weihnachtsbaum – und fällt hin! Am Baum blinken Lichter: rot, blau, gelb. Warum hängen Lichter am Weihnachtsbaum?\n\n"
                 "Drei Ideen: damit der Weihnachtsmann das Haus findet (Ron), damit dem Baum warm ist (Topa), damit es nachts hell und fröhlich ist (Filya). "
                 "Die Lichter wärmen fast nicht – und der Baum braucht keine Wärme, er ist den ganzen Winter grün. "
                 "Lichter macht man auf der ganzen Welt an, nicht nur für den Weihnachtsmann. "
                 "Mandarinen werden im Winter reif – darum gibt es sie zu Silvester; Rätsel über die Tanne und die Lichterkette. "
                 "Pik malt einen Baum mit Lichtern in der längsten Nacht: Vor langer Zeit haben die Menschen in den längsten Nächten Feuer angezündet, damit es hell und fröhlich ist, "
                 "und gewartet, bis die Sonne sich zum Frühling dreht; die Tanne ist den ganzen Winter grün, die Lichter daran sind wie Sternchen, und der Stern auf der Spitze ist der hellste. "
                 "Früher hat man Kerzen an den Baum gesteckt, heute elektrische Lichter – so ist es sicherer; die Lichterkette schalten nur Erwachsene an. "
                 "In vielen Ländern ist am 25. Dezember Weihnachten; bei Barsik gibt es Silvester, und Weihnachten am 7. Januar. "
                 "Das Spiel „Leuchtet es oder leuchtet es nicht?“. "
                 "Und warum fallen Schneeflocken so langsam?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Lichter, den Weihnachtsbaum und die Winterfeste.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #weihnachten")},
 'fr': {'title': "🎄 POURQUOI LE SAPIN DE NOËL BRILLE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 57",
        'desc': ("Dessin animé de Noël pour enfants\n\n"
                 "🎄 Ron court vers le sapin de Noël décoré… et tombe ! Sur le sapin, des lumières clignotent : rouges, bleues, jaunes. Pourquoi on met des lumières sur le sapin de Noël ?\n\n"
                 "Trois idées : pour que le Père Noël trouve la maison (Ron), pour que le sapin ait chaud (Topa), pour que la nuit soit claire et joyeuse (Filya). "
                 "Les lumières chauffent à peine, et le sapin n'a pas besoin de chaleur : il est vert tout l'hiver. "
                 "On allume des lumières partout dans le monde, pas seulement pour le Père Noël. "
                 "Les mandarines mûrissent en hiver, c'est pour ça qu'il y en a au Nouvel An ; des devinettes sur le sapin et la guirlande. "
                 "Pik dessine un sapin avec des lumières pendant la nuit la plus longue : il y a très longtemps, pendant les nuits les plus longues, les gens allumaient des feux pour que ce soit clair et joyeux, "
                 "et pour attendre que le soleil se tourne vers le printemps ; le sapin est vert tout l'hiver, ses lumières sont comme des étoiles, et l'étoile tout en haut est la plus brillante. "
                 "Avant, on mettait des bougies sur le sapin, et maintenant des lumières électriques : c'est plus sûr ; seuls les adultes allument la guirlande. "
                 "Dans beaucoup de pays, Noël, c'est le 25 décembre ; chez Barsik, il y a le Nouvel An, et Noël le 7 janvier. "
                 "Le jeu « Ça brille, ou ça ne brille pas ? ». "
                 "Et pourquoi les flocons tombent lentement ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les lumières, le sapin de Noël et les fêtes d'hiver.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #noël")},
 'ar': {'title': "🎄 لماذا نزين شجرة رأس السنة بالأضواء؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 57",
        'desc': ("كرتون رأس السنة للأطفال\n\n"
                 "🎄 رون يركض إلى الشجرة المزينة… ويقع! وعلى الشجرة تومض أضواء: حمراء وزرقاء وصفراء. لماذا نزين الشجرة بالأضواء؟\n\n"
                 "ثلاث أفكار: لكي يجد بابا نويل البيت (رون)، لكي تدفأ الشجرة (توبا)، لكي يكون الليل مضيئا ومرحا (فيليا). "
                 "الأضواء لا تدفئ تقريبا، والشجرة لا تحتاج الدفء، فهي خضراء طوال الشتاء. "
                 "الأضواء تضاء في العالم كله، لا لبابا نويل فقط. "
                 "اليوسفي ينضج في الشتاء، لذلك هو في رأس السنة؛ ألغاز عن الصنوبرة وسلسلة الأضواء. "
                 "بيك يرسم شجرة بالأضواء في أطول ليلة: قديما جدا، في أطول الليالي، أشعل الناس النيران ليكون الضوء والفرح، ولينتظروا أن تعود الشمس نحو الربيع؛ "
                 "الصنوبرة خضراء طوال الشتاء، وأضواؤها كالنجوم، ونجمة القمة هي الأسطع. "
                 "قديما وضعوا الشموع على الشجرة، والآن أضواء كهربائية، وهذا أكثر أمانا؛ الكبار فقط يشغلون سلسلة الأضواء. "
                 "في بلاد كثيرة عيد الميلاد في 25 ديسمبر؛ وعند بارسيك رأس السنة، وعيد الميلاد في 7 يناير. "
                 "ولعبة «يضيء أم لا يضيء؟». "
                 "ولماذا تسقط ندف الثلج ببطء؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الأضواء والشجرة وأعياد الشتاء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #رأس_السنة")},
 'ja': {'title': "🎄 どうして、もみの木を、あかりで、かざるの？！ | ねこのバルシク | 子供向けアニメ | 第57話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "お正月の子供向けアニメ\n\n"
                 "🎄 ロンが、かざった、もみの木に、走ってきて、ころんじゃった！もみの木には、あか、あお、きいろの、あかりがピカピカ。どうして、もみの木を、あかりで、かざるのでしょう？ "
                 "考えは三つ：サンタさんが、おうちを見つけるため（ロン）、もみの木が、あったかくなるため（トパ）、夜が、あかるくて、たのしくなるため（フィーリャ）。"
                 "あかりは、ほとんど、あったかくありません。でも、もみの木は、あったかくなくても、へいき。冬じゅう、みどりです。"
                 "あかりは、サンタさんのためだけじゃなく、せかいじゅうで、つけます。"
                 "みかんは冬にじゅくすので、お正月にあります。もみの木とイルミネーションのなぞなぞ。"
                 "ピクが、いちばんながい夜の、あかりのついた、もみの木を、かきます。ずっとむかし、いちばんながい夜に、ひとびとは火をともしました。あかるく、たのしくなるように、"
                 "そして、お日さまが春のほうへもどるのを、まつために。もみの木は冬じゅうみどりで、あかりは、おほしさまみたい。てっぺんのほしが、いちばんあかるいの。"
                 "むかしは、ろうそく。いまは、でんきのあかり。そのほうが、あんぜんです。イルミネーションをつけるのは、おとなだけ。"
                 "たくさんの国で、12月25日はクリスマス。バルシクのところでは、お正月と、1月7日のクリスマス。"
                 "「ひかる？ひからない？」ゲーム。"
                 "では、雪は、どうして、ゆっくり、おちるのでしょう？\n\n"
                 "あかりと、もみの木と、冬のおいわいについて学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #お正月")},
 'tr': {'title': "🎄 YILBAŞI AĞACINA NEDEN IŞIK TAKARIZ?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 57",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Çocuklar için yılbaşı çizgi filmi\n\n"
                 "🎄 Ron süslü yılbaşı ağacına koşuyor ve düşüyor! Ağaçta ışıklar yanıp sönüyor: kırmızı, mavi, sarı. Yılbaşı ağacına neden ışık takarız?\n\n"
                 "Üç tahmin: Noel Baba evi bulsun diye (Ron), ağaç ısınsın diye (Topa), gece aydınlık ve neşeli olsun diye (Filya). "
                 "Işıklar neredeyse ısıtmaz, ağacın da sıcağa ihtiyacı yok: o bütün kış yeşil. "
                 "Işıklar sadece Noel Baba için değil, bütün dünyada yanar. "
                 "Mandalinalar kışın olgunlaşır, bu yüzden yılbaşında hep vardır; çam ve ışık zinciri bilmeceleri. "
                 "Pik en uzun gecede ışıklı ağacı çiziyor: çok eskiden en uzun gecelerde insanlar ateş yakardı, aydınlık ve neşe olsun, güneşin bahara dönmesini beklemek için; "
                 "çam bütün kış yeşil, ışıkları yıldız gibi, tepedeki yıldız en parlak. "
                 "Eskiden ağaca mum konurdu, şimdi elektrikli ışıklar, böylesi daha güvenli; ışık zincirini sadece büyükler açar. "
                 "Birçok ülkede 25 Aralık'ta Noel kutlanır; Barsik'in yaşadığı yerde yılbaşı ve 7 Ocak'ta Noel var. "
                 "“Parlar mı, parlamaz mı?” oyunu. "
                 "Peki kar taneleri neden yavaş düşer?\n\n"
                 "Işıklar, yılbaşı ağacı ve kış bayramları hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #yılbaşı")},
 'id': {'title': "🎄 KENAPA POHON CEMARA DIHIAS LAMPU?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 57",
        'desc': ("Kartun Tahun Baru untuk anak\n\n"
                 "🎄 Ron berlari ke pohon cemara yang dihias — dan jatuh! Di pohon, lampu berkedip-kedip: merah, biru, kuning. Kenapa pohon cemara dihias lampu?\n\n"
                 "Tiga tebakan: supaya Sinterklas menemukan rumah (Ron), supaya pohonnya hangat (Topa), supaya malam jadi terang dan ceria (Filya). "
                 "Lampu hampir tidak hangat, dan pohon cemara tidak perlu hangat: dia hijau sepanjang musim dingin. "
                 "Lampu dinyalakan di seluruh dunia, bukan cuma untuk Sinterklas. "
                 "Jeruk matang di musim dingin, makanya selalu ada waktu Tahun Baru; teka-teki tentang pohon cemara dan lampu kelap-kelip. "
                 "Pik menggambar pohon cemara berlampu di malam paling panjang: dahulu kala, di malam-malam paling panjang, orang menyalakan api supaya terang dan gembira, "
                 "dan untuk menunggu matahari berbalik ke musim semi; pohon cemara hijau sepanjang musim dingin, lampunya seperti bintang kecil, dan bintang di puncak paling terang. "
                 "Dulu di pohon dipasang lilin, sekarang lampu listrik, begitu lebih aman; lampu kelap-kelip hanya dinyalakan orang dewasa. "
                 "Di banyak negara, Natal dirayakan tanggal 25 Desember; di tempat Barsik ada Tahun Baru, dan Natal tanggal 7 Januari. "
                 "Permainan “Bersinar atau tidak?”. "
                 "Lalu kenapa kepingan salju turun pelan?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang lampu, pohon cemara, dan perayaan akhir tahun.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
