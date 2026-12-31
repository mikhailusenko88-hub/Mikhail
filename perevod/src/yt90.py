# Названия и описания серии 90 «Зачем коту усы?!» на 10 языках для YouTube (31.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🐱 ВОЛШЕБНЫЕ УСЫ?! Секрет кошачьих усиков | Кот Барсик | Новая серия 90». Загадка — картинка-удивление без «почему/зачем» (правило 16.12, как SNOW IS WHITE?! в yt89); вопрос «зачем коту усы» — в первой строке описания.
# Вид названия (как yt89.py): «🐱 <ЗАГАДКА?!> | <бренд> | <эпизод 90>»; бренд и «эпизод» — как в yt89.py. Загадка до « | » — на обложку одной строкой (≤ 31 знака).
# Первая строка описания — запрос «зачем коту усы, мультик для детей»; tr и ja — сначала строка TR_CFG. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Последний вопрос — следующая серия («Зачем зайцу длинные уши?»), как в конце tr90.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt90.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "🐱 MAGIC WHISKERS?! | Barsik the Cat | Episode 90",
        'desc': ("Why do cats have whiskers? A cartoon for kids\n\n"
                 "🐱 Ron asks Barsik what his whiskers are for. To look pretty? Barsik promises three clues: a breeze and a box in the dark, a narrow gap behind a box, and a whisker mood game with a \"Boo!\" and a ball.\n\n"
                 "Whiskers are thicker and stronger than fur, with many nerves at the root, so a cat feels the lightest breeze or touch. In the dark they help it not bump into things nearby. They are about as wide as the cat's head and shoulders, so a cat can measure a gap. They also show mood: flat means scared or angry, forward means curious or hunting, out to the sides means all is well. Cats have whiskers above their eyes and on their chin, too.\n"
                 "Stay safe: never cut or pull a cat's whiskers, and don't touch a cat by its whiskers. Next time: why do bunnies have long ears?\n\n"
                 "A kind educational cartoon for kids about cats and their whiskers.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #cats #learningforkids")},
 'es': {'title': "🐱 ¿BIGOTES MÁGICOS?! | Barsik el Gato | Episodio 90",
        'desc': ("¿Para qué tienen bigotes los gatos? Dibujos animados para niños\n\n"
                 "🐱 Ron le pregunta a Barsik para qué son sus bigotes. ¿Para verse lindo? Barsik promete tres pistas: un airecito y una caja a oscuras, un hueco detrás de una caja y un juego sobre el humor, con un «¡Bu!» y una pelota.\n\n"
                 "Los bigotes son más gruesos y fuertes que el pelo y tienen muchos nervios en la raíz: el gato siente el airecito o el toque más suave. A oscuras le ayudan a no chocar con lo que está cerca. Son más o menos tan anchos como su cabeza y sus hombros, así que sirven para medir un hueco. Y muestran el humor: pegados es miedo o enojo, adelante es curiosidad o caza, a los lados es que todo va bien. También hay bigotes sobre los ojos y en la barbilla.\n"
                 "Con cuidado: los bigotes del gato no se cortan ni se jalan, y al gato no se le toca por los bigotes. La próxima: ¿para qué tienen orejas largas los conejos?\n\n"
                 "Dibujos animados educativos para niños sobre los gatos y sus bigotes.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #gatos #niños")},
 'pt': {'title': "🐱 BIGODES MÁGICOS?! | Barsik o Gato | Episódio 90",
        'desc': ("Por que o gato tem bigodes? Desenho animado infantil\n\n"
                 "🐱 O Ron pergunta ao Barsik para que servem os bigodes. Pra ficar bonito? O Barsik promete três pistas: um ventinho e uma caixa no escuro, um vão atrás de uma caixa e um jogo de humor, com um \"Buu!\" e uma bola.\n\n"
                 "Os bigodes são mais grossos e fortes que o pelo e têm muitos nervos na raiz: o gato sente o ventinho ou o toque mais leve. No escuro, ajudam a não bater no que está perto. Eles têm mais ou menos a largura da cabeça e dos ombros, então servem para medir um vão. E mostram o humor: grudados é medo ou raiva, para a frente é curiosidade ou caça, para os lados é que está tudo bem. Há bigodes também em cima dos olhos e no queixo.\n"
                 "Com segurança: bigode de gato não se corta nem se puxa, e não se mexe no gato pelos bigodes. No próximo: por que o coelho tem orelhas compridas?\n\n"
                 "Um desenho educativo para crianças sobre os gatos e seus bigodes.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #gatos")},
 'hi': {'title': "🐱 जादुई मूँछें?! | बिल्ली बार्सिक | एपिसोड 90",
        'desc': ("बिल्ली की मूँछें क्यों होती हैं? बच्चों का कार्टून\n\n"
                 "🐱 रॉन पूछता है कि बार्सिक की मूँछें किसलिए हैं। क्या सुंदर दिखने को? बार्सिक तीन सुराग़ों का वादा करता है: अँधेरे में हवा का झोंका और डिब्बा, डिब्बे के पीछे तंग रास्ते की नाप, और मूड वाला खेल, जिसमें \"भौ!\" और एक गेंद है।\n\n"
                 "मूँछें रोएँ से मोटी और मज़बूत होती हैं और उनकी जड़ में बहुत नसें होती हैं, इसलिए बिल्ली हल्की से हल्की हवा और छूना महसूस करती है। अँधेरे में वो पास की चीज़ों से टकराने से बचाती हैं। उनकी चौड़ाई लगभग सिर और कंधों जितनी होती है, इसलिए बिल्ली उनसे दरार नापती है। वो मूड भी बताती हैं: गालों से चिपकी मतलब डर या गुस्सा, आगे मतलब दिलचस्पी या शिकार, बगल में मतलब सब ठीक। आँखों के ऊपर और ठोड़ी पर भी मूँछें होती हैं।\n"
                 "ध्यान रखना: बिल्ली की मूँछें कभी नहीं काटते, नहीं खींचते, और बिल्ली को मूँछों से नहीं छूते। अगली बार: ख़रगोश के कान लंबे क्यों होते हैं?\n\n"
                 "बिल्लियों और उनकी मूँछों के बारे में बच्चों का प्यारा सीखने वाला कार्टून।\n\n"
                 "🐱 बिल्ली बार्सिक — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #बिल्ली")},
 'de': {'title': "🐱 ZAUBER-SCHNURRHAARE?! | Barsik der Kater | Folge 90",
        'desc': ("Wozu haben Katzen Schnurrhaare? Zeichentrick für Kinder\n\n"
                 "🐱 Ron fragt, wozu Barsik seine Schnurrhaare hat. Damit er hübsch ist? Barsik verspricht drei Hinweise: ein Lüftchen und eine Kiste im Dunkeln, ein enger Spalt hinter einer Kiste und ein Launen-Spiel mit \"Buh!\" und einem Ball.\n\n"
                 "Schnurrhaare sind dicker und fester als Fell und haben viele Nerven an der Wurzel. So spürt die Katze das leiseste Lüftchen und jede Berührung. Im Dunkeln helfen sie, nicht gegen Sachen in der Nähe zu stoßen. Sie sind etwa so breit wie Kopf und Schultern, damit misst die Katze einen Spalt. Und sie zeigen die Laune: angelegt heißt Angst oder Ärger, nach vorn heißt Neugier oder Jagd, zur Seite heißt alles gut. Auch über den Augen und am Kinn sitzen welche.\n"
                 "Sicher unterwegs: Schnurrhaare niemals abschneiden oder ziehen und eine Katze nicht daran anfassen. Nächstes Mal: Wozu haben Hasen lange Ohren?\n\n"
                 "Ein lieber, lehrreicher Zeichentrick für Kinder über Katzen und ihre Schnurrhaare.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #katzen")},
 'fr': {'title': "🐱 MOUSTACHES MAGIQUES ?! | Barsik le Chat | Épisode 90",
        'desc': ("Pourquoi les chats ont des moustaches ? Dessin animé pour enfants\n\n"
                 "🐱 Ron demande à quoi servent les moustaches de Barsik. À faire joli ? Barsik promet trois indices : un petit vent et une boîte dans le noir, un passage derrière une boîte et un jeu des humeurs, avec un « Bouh ! » et une balle.\n\n"
                 "Les moustaches sont plus épaisses et solides que les poils, avec plein de nerfs à la racine : le chat sent le moindre souffle et le moindre contact. Dans le noir, elles l'aident à ne pas se cogner à ce qui est tout près. Elles sont à peu près aussi larges que sa tête et ses épaules, alors il mesure un passage avec. Elles montrent aussi son humeur : collées, il a peur ou se fâche ; en avant, il est curieux ou chasse ; sur les côtés, tout va bien. Il en a aussi au-dessus des yeux et au menton.\n"
                 "En sécurité : on ne coupe et on ne tire jamais les moustaches d'un chat, et on ne le touche pas par là. La prochaine fois : pourquoi les lapins ont de longues oreilles ?\n\n"
                 "Un dessin animé éducatif tout doux pour enfants sur les chats et leurs moustaches.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #chat")},
 'ar': {'title': "🐱 شوارب سحرية؟! | القط بارسيك | الحلقة 90",
        'desc': ("لماذا للقط شوارب؟ كرتون للأطفال\n\n"
                 "يسأل رون: لماذا الشوارب يا بارسيك؟ للزينة؟ يعد بارسيك بثلاثة أدلة: نسمة وصندوق في الظلام، وممر ضيق خلف صندوق، ولعبة المزاج مع صيحة \"بو!\" وكرة.\n\n"
                 "الشوارب أغلظ من الفرو وأقوى، وعند جذرها أعصاب كثيرة، فيحس القط بأخف نسمة ولمسة. وفي الظلام تساعده ألا يصطدم بما هو قريب. عرضها تقريبا كعرض رأسه وكتفيه، فيقيس بها الفتحة. وهي تظهر المزاج: ملتصقة بالخدين يعني أنه خائف أو غاضب، وإلى الأمام يعني أنه مهتم أو يصطاد، وعلى الجانبين يعني أنه بخير. وله شعرات فوق عينيه وعلى ذقنه أيضا.\n"
                 "للسلامة: لا نقص شوارب القط ولا نشدها، ولا نمسكه منها. في المرة القادمة: لماذا للأرنب أذنان طويلتان؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن القطط وشواربها، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #قطط")},
 'ja': {'title': "🐱 まほうの ひげ？！ | ねこのバルシク | 第90話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "ねこには、どうして、ひげが、あるの？\n\n"
                 "🐱 ロンが、ききます。なんで、ひげが、あるの？おしゃれ？バルシクが、ヒントは、みっつ！と、いいます。くらい、へやの、そよかぜと、はこ。はこの、うしろの、せまい、すきま。そして、「わあっ！」と、ボールが、でてくる、きもちあてゲームです。\n\n"
                 "ひげは、ふつうの、けより、ふとくて、じょうぶ。ねもとに、しんけいが、たくさん、あるので、ちいさな、かぜや、さわったのが、わかります。くらいときは、ちかくの、ものに、ぶつからないように、してくれます。ひげの、はばは、あたまと、かたくらい。だから、すきまを、はかれます。きもちも、わかります。ほっぺに、ぺたんこなら、こわいか、おこっている。まえなら、きょうみしんしんか、かり。よこなら、ごきげん。めの、うえと、あごにも、ひげが、あります。\n"
                 "おやくそく：ねこの、ひげは、ぜったいに、きらない、ひっぱらない。ひげを、さわらない。つぎは、うさぎの、みみは、どうして、ながいの？\n\n"
                 "ねこと、ひげのことが、学べる、知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #ひげ")},
 'tr': {'title': "🐱 SİHİRLİ BIYIKLAR?! | Kedi Barsik | Bölüm 90",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Kedilerin bıyığı ne işe yarar? Çocuklar için çizgi film\n\n"
                 "🐱 Ron, Barsik'e bıyığın neye yaradığını soruyor. Güzel görünmek için mi? Barsik üç ipucu vadediyor: karanlıkta bir esinti ve bir kutu, kutunun arkasında dar bir aralık, bir de \"Bö!\" ve top ile ruh hali oyunu.\n\n"
                 "Bıyıklar normal tüylerden daha kalın ve sağlamdır, köklerinde çok sinir vardır. Bu yüzden kedi en hafif esintiyi ve dokunuşu hisseder. Karanlıkta yakındaki şeylere çarpmamasına yardım eder. Genişliği aşağı yukarı başı ve omuzları kadardır, kedi onunla aralığı ölçer. Ruh halini de gösterir: yanaklara yapışıksa korkmuş ya da kızgındır, öndeyse meraklıdır ya da avlanıyordur, yanlardaysa keyfi yerindedir. Gözlerinin üstünde ve çenesinde de bıyık vardır.\n"
                 "Güvenlik: kedi bıyığı asla kesilmez, çekilmez; kediye bıyığından dokunulmaz. Sırada: Tavşanların kulakları neden uzun?\n\n"
                 "Kediler ve bıyıkları hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kedi")},
 'id': {'title': "🐱 KUMIS AJAIB?! | Kucing Barsik | Episode 90",
        'desc': ("Kenapa kucing punya kumis? Kartun untuk anak\n\n"
                 "🐱 Ron bertanya untuk apa kumis Barsik. Biar ganteng? Barsik menjanjikan tiga petunjuk: angin dan kotak di dalam gelap, celah sempit di belakang kotak, dan permainan tebak perasaan dengan \"Baaa!\" dan bola.\n\n"
                 "Kumis lebih tebal dan kuat dari bulu biasa, dan di akarnya ada banyak saraf, jadi kucing merasakan angin dan sentuhan yang paling lembut. Dalam gelap, kumis membantunya agar tidak menabrak benda di dekatnya. Lebarnya kira-kira selebar kepala dan bahu, jadi kucing bisa mengukur celah. Kumis juga menunjukkan perasaan: menempel di pipi berarti takut atau marah, maju berarti penasaran atau berburu, ke samping berarti baik-baik saja. Kucing juga punya kumis di atas mata dan di dagu.\n"
                 "Aman ya: kumis kucing tidak boleh dipotong atau ditarik, dan kucing jangan disentuh di kumisnya. Berikutnya: kenapa kelinci bertelinga panjang?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang kucing dan kumisnya.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0].split(' ', 1)[1]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
