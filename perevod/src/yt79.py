# Названия и описания серии 79 «Ёлка не мёрзнет?!» на 10 языках для YouTube (выход 28.12). В perevod/<сборка>.json → ключ "yt".
# Русское: «🌲 ЁЛКА НЕ МЁРЗНЕТ?! Секрет зелёных иголок | Кот Барсик | Новая серия 79». Первая часть названия (до « | ») — она же на обложке, поэтому коротко:
#   FIR TREE NEVER FREEZES?! / ¿ABETO SIN FRÍO?! / PINHEIRO NÃO CONGELA?! / देवदार को ठंड नहीं?! / FRIERT DER TANNENBAUM?! / LE SAPIN GÈLE-T-IL ?! / ألا يبرد التنوب؟! / もみの、きは、さむくない？！ / LADİN ÜŞÜMEZ Mİ?! / CEMARA TAK KEDINGINAN?!
# СЮРПРИЗ НЕ РАСКРЫВАЕМ: ни в названии, ни в описании не сказано, что иголки узкие, твёрдые и в восковой плёнке и поэтому почти не теряют воду, а берёза сбрасывает листья. Подсказки названы, но без отгадок: мёрзлая земля, опыт с тарелкой и чашкой, блестящая плёнка на иголках.
#   Отгадки загадок (ёлка, берёза) не называем: сказано «загадки».
# Вид — как yt77.py: {язык: {'title', 'desc'}}, дальше в названии — бренд | главный запрос | «серия» N (trTitle в lang_lib.js). Слова — как в tr79.py; последний вопрос — вопрос серии 80 «Почему шёрстка встаёт дыбом?» (конец tr79.py), он же заканчивает основной текст описания.
# Первая строка описания — фраза поиска: вопрос серии + «мультик для детей»; tr и ja — сначала строка lang_lib.js, чтобы trDesc её не задвоил. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Правила — как в репликах: живую ёлку не копаем, пусть растёт; яблоко сначала моют.
# Названия ≤ 100 знаков по len() и в UTF-16, первая часть ≤ 24 знаков (python3 yt79.py печатает длины).
YT = {
 'en': {'title': "🌲 FIR TREE NEVER FREEZES?! | Barsik the Cat | Cartoon for Kids | Episode 79",
        'desc': ("Why is the fir tree green in winter? Cartoon for kids\n\n"
                 "🌲 Ron wants to dig up a fir tree and carry it home to warm up. “Wait, Ron!” And the fir tree pricks, too: “Ouch! It bites!” Why is the fir tree green in winter, while the birch is bare?\n\n"
                 "Three hints: the frozen ground, an experiment with a plate and a cup, and a shiny film on the needles. "
                 "Along the way: Ron guards the experiment and falls asleep, snow slides down the branches like down a hill, a cone hides seeds, and there are two riddles, one about the fir tree and one about the birch, and the game “Does it drop its leaves or not?” (Ron gets one wrong and has to spin like a leaf!). "
                 "Important: a living fir tree must not be dug up, let it grow and bring joy to everyone, and we always wash an apple before eating it. "
                 "Why does fur stand on end?\n\n"
                 "A kind educational cartoon for kids about trees in winter: why a fir tree stays green, why we take care of living trees, and how to do a fair experiment at home with mom.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #firtree #learningforkids")},
 'es': {'title': "🌲 ¿ABETO SIN FRÍO?! | Barsik el Gato | Dibujos animados para niños | Episodio 79",
        'desc': ("¿Por qué el abeto es verde en invierno? Dibujos animados para niños\n\n"
                 "🌲 Ron quiere desenterrar un abeto y llevárselo a casa para que entre en calor. «¡Espera, Ron!» Y el abeto además pica: «¡Ay! ¡Muerde!» ¿Por qué el abeto es verde en invierno, mientras el abedul está pelado?\n\n"
                 "Tres ayuditas: la tierra congelada, un experimento con un plato y una taza, y una capita brillante en las agujas. "
                 "Por el camino: Ron vigila el experimento y se queda dormido, la nieve resbala por las ramas como por una colina, una piña esconde semillas, y hay dos adivinanzas, una del abeto y otra del abedul, y el juego «¿Suelta las hojas o no?» (¡Ron se equivoca y tiene que dar vueltas como una hoja!). "
                 "Importante: un abeto vivo no se desentierra, que crezca y alegre a todos, y la manzana siempre se lava antes de comerla. "
                 "¿Por qué se eriza el pelo?\n\n"
                 "Dibujos animados educativos para niños sobre los árboles en invierno: por qué el abeto sigue verde, por qué cuidamos los árboles vivos y cómo hacer en casa un experimento justo con mamá.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #abeto #niños")},
 'pt': {'title': "🌲 PINHEIRO NÃO CONGELA?! | Barsik o Gato | Desenho animado infantil | Episódio 79",
        'desc': ("Por que o pinheirinho é verde no inverno? Desenho animado para crianças\n\n"
                 "🌲 O Ron quer desenterrar um pinheirinho e levar pra casa pra ele se esquentar. “Espera, Ron!” E o pinheirinho ainda espeta: “Ai! Ele morde!” Por que o pinheirinho é verde no inverno, e a bétula fica pelada?\n\n"
                 "Três dicas: a terra congelada, um experimento com um prato e uma xícara, e uma camadinha brilhante nas agulhas. "
                 "No caminho: o Ron vigia o experimento e cai no sono, a neve escorrega dos galhos como num morrinho, uma pinha guarda sementes, e tem duas adivinhas, uma do pinheirinho e outra da bétula, e o jogo “Solta as folhas ou não?” (o Ron erra e tem que girar que nem uma folha!). "
                 "Importante: pinheirinho vivo não se desenterra, deixe ele crescer e alegrar todo mundo, e a gente sempre lava a maçã antes de comer. "
                 "Por que o pelo fica arrepiado?\n\n"
                 "Desenho educativo para crianças sobre as árvores no inverno: por que o pinheirinho continua verde, por que a gente cuida das árvores vivas e como fazer em casa um experimento justo com a mamãe.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #pinheirinho")},
 'hi': {'title': "🌲 देवदार को ठंड नहीं?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 79",
        'desc': ("देवदार सर्दियों में हरा क्यों रहता है? बच्चों का कार्टून\n\n"
                 "🌲 रॉन एक देवदार को खोदकर घर ले जाना चाहता है, ताकि वो गरम हो जाए। “रुको, रॉन!” और देवदार चुभता भी है: “आउच! ये तो काटता है!” देवदार सर्दियों में हरा क्यों रहता है, जबकि बर्च का पेड़ नंगा है?\n\n"
                 "तीन इशारे: जमी हुई ज़मीन, प्लेट और कप वाला प्रयोग, और सुइयों पर चमकती परत। "
                 "रास्ते में: रॉन प्रयोग का पहरा देता है और सो जाता है, बर्फ़ डालियों से पहाड़ी की तरह फिसलती है, शंकु में बीज छिपे हैं, दो पहेलियाँ हैं — एक देवदार की, एक बर्च की — और खेल “पत्ते गिराएगा या नहीं?” (रॉन ग़लती करता है और पत्ते की तरह घूमता है!)। "
                 "ज़रूरी बात: जीवित देवदार को नहीं खोदते, उसे बढ़ने दो और सबको खुश करने दो, और सेब खाने से पहले हमेशा धोते हैं। "
                 "रोएँ क्यों खड़े हो जाते हैं?\n\n"
                 "सर्दियों में पेड़ों के बारे में बच्चों का प्यारा शैक्षिक कार्टून: देवदार हरा क्यों रहता है, जीवित पेड़ों का ध्यान क्यों रखते हैं, और मम्मी के साथ घर पर ईमानदार प्रयोग कैसे करें।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #देवदार")},
 'de': {'title': "🌲 FRIERT DER TANNENBAUM?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 79",
        'desc': ("Warum ist der Tannenbaum im Winter grün? Zeichentrick für Kinder\n\n"
                 "🌲 Ron will einen Tannenbaum ausgraben und mit nach Hause nehmen, damit er sich aufwärmt. „Halt, Ron!“ Und der Tannenbaum piekst auch noch: „Aua! Er beißt!“ Warum ist der Tannenbaum im Winter grün, während die Birke kahl ist?\n\n"
                 "Drei Tipps: der gefrorene Boden, ein Versuch mit Teller und Tasse und eine glänzende Schicht auf den Nadeln. "
                 "Unterwegs: Ron bewacht den Versuch und schläft ein, Schnee rutscht von den Zweigen wie von einem Hügel, ein Zapfen versteckt Samen, und es gibt zwei Rätsel, eins über den Tannenbaum und eins über die Birke, und das Spiel „Wirft er die Blätter ab oder nicht?“ (Ron irrt sich und muss sich drehen wie ein Blatt!). "
                 "Wichtig: Einen lebenden Tannenbaum gräbt man nicht aus, er soll wachsen und alle erfreuen, und einen Apfel waschen wir immer vor dem Essen. "
                 "Warum stellt sich das Fell auf?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Bäume im Winter: warum der Tannenbaum grün bleibt, warum wir lebende Bäume schützen und wie man mit Mama zu Hause einen fairen Versuch macht.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #tannenbaum")},
 'fr': {'title': "🌲 LE SAPIN GÈLE-T-IL ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 79",
        'desc': ("Pourquoi le sapin est-il vert en hiver ? Dessin animé pour enfants\n\n"
                 "🌲 Ron veut déterrer un sapin et l'emporter chez lui pour le réchauffer. « Attends, Ron ! » Et en plus, le sapin pique : « Aïe ! Il mord ! » Pourquoi le sapin est-il vert en hiver, alors que le bouleau est nu ?\n\n"
                 "Trois pistes : la terre gelée, une expérience avec une assiette et une tasse, et une pellicule brillante sur les aiguilles. "
                 "En chemin : Ron garde l'expérience et s'endort, la neige glisse des branches comme d'une colline, une pomme de pin cache des graines, et il y a deux devinettes, une sur le sapin et une sur le bouleau, et le jeu « Il perd ses feuilles, ou pas ? » (Ron se trompe et doit tourner comme une feuille !). "
                 "Important : on ne déterre pas un sapin vivant, qu'il pousse et fasse plaisir à tout le monde, et on lave toujours la pomme avant de la manger. "
                 "Pourquoi le poil se hérisse-t-il ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les arbres en hiver : pourquoi le sapin reste vert, pourquoi on prend soin des arbres vivants et comment faire une expérience honnête à la maison avec maman.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #sapin")},
 'ar': {'title': "🌲 ألا يبرد التنوب؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 79",
        'desc': ("لماذا التنوب أخضر في الشتاء؟ كرتون للأطفال\n\n"
                 "🌲 رون يريد أن يقتلع شجرة تنوب ويأخذها إلى البيت لتدفأ. «انتظر يا رون!» والتنوب يخز أيضا: «آي! إنه يعض!» لماذا التنوب أخضر في الشتاء بينما البتولا عارية؟\n\n"
                 "ثلاثة تلميحات: الأرض المتجمدة، وتجربة بطبق وكوب، وطبقة لامعة على الإبر. "
                 "وفي الطريق: رون يحرس التجربة وينام، والثلج ينزلق عن الأغصان كالتلة، وكوز يخبئ البذور، ولغزان، واحد عن التنوب وواحد عن البتولا، ولعبة «تسقط الأوراق أم لا؟» (رون يخطئ فيدور كالورقة!). "
                 "مهم: لا نقتلع شجرة حية، نتركها تنمو وتسعد الجميع، ونغسل التفاحة دائما قبل أكلها. "
                 "ولماذا ينتصب الفرو؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الأشجار في الشتاء: لماذا يبقى التنوب أخضر، ولماذا نحافظ على الأشجار الحية، وكيف نجري تجربة عادلة في البيت مع أمنا.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #التنوب")},
 'ja': {'title': "🌲 もみの、きは、さむくない？！ | ねこのバルシク | 子供向けアニメ | 第79話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "どうして、もみの、きは、ふゆも、みどりなの？子供向けアニメ\n\n"
                 "🌲 ロンは、もみの、きを、ほって、おうちへ、もって、かえりたい。あっためて、あげたいんだ。「まって、ロン！」しかも、もみの、きは、ちくちく：「いたっ！かんだ！」どうして、もみの、きは、ふゆも、みどりで、しらかばは、はだかなの？"
                 "ヒントは、みっつ：こおった、じめん、おさらと、コップの、じっけん、はりに、ついた、ひかる、まく。"
                 "とちゅうで、ロンは、じっけんを、みはりながら、ねてしまい、ゆきが、えだから、おかみたいに、すべり、まつぼっくりには、たねが、かくれています。もみの、きと、しらかばの、なぞなぞが、ふたつ、それから、「はを、おとす？おとさない？」ゲーム（ロンは、まちがえて、はっぱみたいに、くるくる！）。"
                 "たいせつな、こと：いきている、もみの、きは、ほらないで、そだてて、みんなで、よろこぼうね。りんごは、たべる、まえに、あらおう。"
                 "では、どうして、けが、さかだつのでしょうか？\n\n"
                 "ふゆの、きの、ふしぎ、いきている、きを、だいじに、する、わけ、おうちで、ママと、こうへいな、じっけんを、する、ほうほうを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #もみのき")},
 'tr': {'title': "🌲 LADİN ÜŞÜMEZ Mİ?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 79",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Ladin kışın neden yeşil? Çocuklar için çizgi film\n\n"
                 "🌲 Ron bir ladini kazıp eve götürmek istiyor, ısınsın diye. “Dur Ron!” Üstelik ladin batıyor da: “Ay! Isırıyor!” Ladin kışın neden yeşil, huş ağacı ise çıplak?\n\n"
                 "Üç ipucu: donmuş toprak, tabak ve fincanla bir deney, bir de iğnelerin üstündeki parlak tabaka. "
                 "Yolda: Ron deneyi bekliyor ve uyuyakalıyor, kar dallardan tepeden kayar gibi kayıyor, bir kozalak tohumları saklıyor, biri ladin, biri huş hakkında iki bilmece var, bir de “Yapraklarını döker mi, dökmez mi?” oyunu (Ron yanılıyor ve yaprak gibi dönüyor!). "
                 "Önemli: canlı ladin kazılmaz, büyüsün ve herkesi sevindirsin, elmayı da yemeden önce hep yıkarız. "
                 "Tüyler neden diken diken olur?\n\n"
                 "Kışın ağaçlar hakkında sevimli, eğitici bir çizgi film: ladin neden yeşil kalır, canlı ağaçları neden koruruz, evde anneyle adil bir deney nasıl yapılır.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #ladin")},
 'id': {'title': "🌲 CEMARA TAK KEDINGINAN?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 79",
        'desc': ("Kenapa cemara hijau di musim dingin? Kartun untuk anak\n\n"
                 "🌲 Ron mau menggali pohon cemara dan membawanya pulang supaya hangat. “Tunggu, Ron!” Cemaranya juga menusuk: “Aduh! Dia menggigit!” Kenapa cemara hijau di musim dingin, sedangkan pohon birch gundul?\n\n"
                 "Tiga petunjuk: tanah yang membeku, percobaan dengan piring dan cangkir, dan lapisan mengilap di jarum cemara. "
                 "Di tengah cerita: Ron menjaga percobaan dan ketiduran, salju meluncur dari ranting seperti dari bukit, buah cemara menyimpan biji, ada dua teka-teki, satu tentang cemara dan satu tentang birch, dan permainan “Daunnya gugur atau tidak?” (Ron salah dan harus berputar seperti daun!). "
                 "Penting: pohon cemara hidup tidak boleh digali, biarkan tumbuh dan membahagiakan semua orang, dan apel selalu dicuci sebelum dimakan. "
                 "Kenapa bulu berdiri?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang pohon di musim dingin: kenapa cemara tetap hijau, kenapa kita menjaga pohon yang hidup, dan cara membuat percobaan yang adil di rumah bersama ibu.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| первая часть', len(h), h, '| описание', len(v['desc']))
