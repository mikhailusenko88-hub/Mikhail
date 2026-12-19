# Названия и описания серии 80 «Шёрстка дыбом?!» на 10 языках для YouTube (выход 29.12). В perevod/<сборка>.json → ключ "yt".
# Русское: «⚡ ШЁРСТКА ДЫБОМ?! Секрет искорки и шарика | Кот Барсик | Новая серия 80». Первая часть названия (до « | ») — она же на обложке, поэтому коротко:
#   FUR STANDS UP?! / ¿EL PELO DE PUNTA?! / PELO ARREPIADO?! / रोएँ क्यों खड़े?! / FELL STEHT HOCH?! / LE POIL SE HÉRISSE ?! / الفرو منتصب؟! / けが、さかだつ？！ / TÜYLER DİKEN DİKEN?! / BULU BERDIRI?!
# СЮРПРИЗ НЕ РАСКРЫВАЕМ: ни в названии, ни в описании не сказано, что при трении появляются невидимые заряды, что одинаковые отталкиваются, а разные притягиваются, и почему зимой сухой воздух; слова «заряд», «статическое электричество» не названы. Подсказки названы без отгадок: шарик, расчёска с бумажками, влажная лапка. Отгадки загадок (искорка, шарик) не называем: сказано «загадки».
# Вид — как yt79.py: {язык: {'title', 'desc'}}, дальше в названии — бренд | главный запрос | «серия» N (trTitle в lang_lib.js). Слова — как в tr80.py; последний вопрос — вопрос серии 81 «Почему мандарин в кожуре плавает, а без кожуры тонет?» (конец tr80.py), он же заканчивает основной текст описания.
# Первая строка описания — фраза поиска: вопрос серии + «мультик для детей»; tr и ja — сначала строка lang_lib.js, чтобы trDesc её не задвоил. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Правила — как в репликах: розетку не трогаем, искорка маленькая, пугаться не надо, друзей не «щёлкаем» нарочно.
# Названия ≤ 100 знаков по len() и в UTF-16, первая часть ≤ 24 знаков (python3 yt80.py печатает длины).
YT = {
 'en': {'title': "⚡ FUR STANDS UP?! | Barsik the Cat | Cartoon for Kids | Episode 80",
        'desc': ("Why does fur stand on end? Cartoon for kids\n\n"
                 "⚡ Ron opens the door and, “Ouch! Click! It bites!” Then Filya sees that Ron's fur is standing up like a broom, and soon Topa's fur is up too. Why does fur stand on end in winter?\n\n"
                 "Three hints: a blue balloon, a comb with tiny bits of paper, and a damp paw. "
                 "Along the way: Ron guards a stubborn balloon, Pik plays a game with everyone, the gang goes sledding, there are two riddles, and the game “Will it stand up or not?” (whoever gets it wrong has to spin like Ron!). "
                 "Important: we never touch the socket, and the little click is nothing to be afraid of. We also never shuffle our paws on the rug just to click a friend. "
                 "Why does a mandarin float in its peel but sink without it?\n\n"
                 "A kind educational cartoon for kids about winter: why fur stands up, why a little spark is not scary, and how to do a safe experiment at home with mom.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #learningforkids")},
 'es': {'title': "⚡ ¿EL PELO DE PUNTA?! | Barsik el Gato | Dibujos animados para niños | Episodio 80",
        'desc': ("¿Por qué se eriza el pelo? Dibujos animados para niños\n\n"
                 "⚡ Ron abre la puerta y: «¡Ay! ¡Clic! ¡Muerde!» Luego Filya ve que el pelo de Ron está de punta como un plumero, y enseguida el de Topa también. ¿Por qué se eriza el pelo en invierno?\n\n"
                 "Tres ayuditas: un globo azul, un peine con trocitos de papel y una patita húmeda. "
                 "Por el camino: Ron cuida un globo muy pegajoso, Pik juega con todos, los amigos se deslizan por la loma, hay dos adivinanzas y el juego «¿Se eriza o no?» (¡quien se equivoque da vueltas como Ron!). "
                 "Importante: el enchufe no se toca, y el clic chiquito no da miedo. Tampoco arrastramos las patitas por la alfombra solo para darle un clic a un amigo. "
                 "¿Por qué la mandarina flota con cáscara y se hunde sin ella?\n\n"
                 "Dibujos animados educativos para niños sobre el invierno: por qué se eriza el pelo, por qué una chispita no da miedo y cómo hacer en casa un experimento seguro con mamá.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "⚡ PELO ARREPIADO?! | Barsik o Gato | Desenho animado infantil | Episódio 80",
        'desc': ("Por que o pelo fica arrepiado? Desenho animado para crianças\n\n"
                 "⚡ O Ron abre a porta e: “Ai! Clique! Ela morde!” Aí o Filya vê que o pelo do Ron está em pé que nem um espanador, e logo o do Topa também. Por que o pelo fica arrepiado no inverno?\n\n"
                 "Três dicas: um balão azul, um pente com pedacinhos de papel e uma patinha úmida. "
                 "No caminho: o Ron cuida de um balão grudento, a Pik brinca com todo mundo, a turma vai escorregar no morrinho, tem duas adivinhas e o jogo “Fica arrepiado ou não?” (quem errar gira que nem o Ron!). "
                 "Importante: a gente nunca mexe na tomada, e o cliquezinho não é nada pra se assustar. Também não arrastamos as patinhas no tapete só pra dar um clique num amigo. "
                 "Por que a tangerina boia com casca e afunda sem casca?\n\n"
                 "Desenho educativo para crianças sobre o inverno: por que o pelo fica arrepiado, por que uma faiscazinha não é assustadora e como fazer em casa um experimento seguro com a mamãe.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "⚡ रोएँ क्यों खड़े?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 80",
        'desc': ("रोएँ क्यों खड़े हो जाते हैं? बच्चों का कार्टून\n\n"
                 "⚡ रॉन दरवाज़ा खोलता है और: “आउच! चट! ये तो काटता है!” फिर फ़िल्या देखता है कि रॉन के रोएँ झाड़ू की तरह खड़े हैं, और जल्द ही टोपा के भी। सर्दियों में रोएँ क्यों खड़े हो जाते हैं?\n\n"
                 "तीन इशारे: नीला गुब्बारा, काग़ज़ के छोटे टुकड़ों वाली कंघी और गीला पंजा। "
                 "रास्ते में: रॉन एक चिपकू गुब्बारा सँभालता है, पिक सबके साथ खेल खेलती है, दोस्त पहाड़ी पर फिसलते हैं, दो पहेलियाँ हैं और खेल “खड़े होंगे या नहीं?” (जो ग़लती करे, वो रॉन की तरह घूमेगा!)। "
                 "ज़रूरी बात: सॉकेट को हम कभी नहीं छूते, और छोटी-सी चट से डरना नहीं चाहिए। और दोस्त को चट करने के लिए जानबूझकर कालीन पर पंजे भी नहीं घसीटते। "
                 "संतरा छिलके में क्यों तैरता है और बिना छिलके डूबता है?\n\n"
                 "सर्दियों के बारे में बच्चों का प्यारा शैक्षिक कार्टून: रोएँ क्यों खड़े होते हैं, छोटी चिंगारी से क्यों नहीं डरते, और मम्मी के साथ घर पर सुरक्षित प्रयोग कैसे करें।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "⚡ FELL STEHT HOCH?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 80",
        'desc': ("Warum stellt sich das Fell auf? Zeichentrick für Kinder\n\n"
                 "⚡ Ron öffnet die Tür und: „Aua! Klick! Sie beißt!“ Dann sieht Filya, dass Rons Fell wie ein Besen absteht, und bald steht auch Topas Fell hoch. Warum stellt sich das Fell im Winter auf?\n\n"
                 "Drei Tipps: ein blauer Ballon, ein Kamm mit winzigen Papierschnipseln und eine feuchte Pfote. "
                 "Unterwegs: Ron hält einen klebrigen Ballon, Pik spielt ein Spiel mit allen, die Freunde rodeln den Hügel hinunter, es gibt zwei Rätsel und das Spiel „Steht es auf oder nicht?“ (wer sich irrt, dreht sich wie Ron!). "
                 "Wichtig: Die Steckdose fassen wir nie an, und das kleine Klick ist nichts zum Fürchten. Wir schlurfen auch nicht absichtlich mit den Pfoten über den Teppich, um einen Freund zu klicken. "
                 "Warum schwimmt eine Mandarine mit Schale und geht ohne Schale unter?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Winter: warum sich das Fell aufstellt, warum ein kleiner Funke nicht schlimm ist und wie man mit Mama zu Hause einen sicheren Versuch macht.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "⚡ LE POIL SE HÉRISSE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 80",
        'desc': ("Pourquoi le poil se hérisse-t-il ? Dessin animé pour enfants\n\n"
                 "⚡ Ron ouvre la porte et : « Aïe ! Clic ! Elle mord ! » Puis Filya voit que le poil de Ron se dresse comme un balai, et bientôt celui de Topa aussi. Pourquoi le poil se hérisse-t-il en hiver ?\n\n"
                 "Trois pistes : un ballon bleu, un peigne avec de petits bouts de papier et une patte humide. "
                 "En chemin : Ron s'occupe d'un ballon collant, Pik joue avec tout le monde, les amis font de la luge sur la butte, il y a deux devinettes et le jeu « Ça se hérisse, ou pas ? » (celui qui se trompe tourne comme Ron !). "
                 "Important : on ne touche jamais à la prise, et le petit clic n'a rien d'effrayant. On ne traîne pas non plus les pattes sur le tapis exprès pour faire clic à un ami. "
                 "Pourquoi la mandarine flotte-t-elle avec sa peau et coule-t-elle sans ?\n\n"
                 "Un dessin animé éducatif pour enfants sur l'hiver : pourquoi le poil se hérisse, pourquoi une petite étincelle n'est pas effrayante et comment faire une expérience sans danger à la maison avec maman.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "⚡ الفرو منتصب؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 80",
        'desc': ("لماذا ينتصب الفرو؟ كرتون للأطفال\n\n"
                 "⚡ رون يفتح الباب ويقول: «آي! طق! إنه يعض!» ثم يرى فيليا أن فرو رون منتصب مثل المكنسة، وبعد قليل فرو توبا أيضا. لماذا ينتصب الفرو في الشتاء؟\n\n"
                 "ثلاثة تلميحات: بالون أزرق، ومشط مع قصاصات ورق صغيرة، وكف مبللة. "
                 "وفي الطريق: رون يمسك بالونا لزجا، وبيك تلعب مع الجميع، والأصدقاء يتزلجون على التلة، ولغزان، ولعبة «هل ينتصب أم لا؟» (من يخطئ يدور مثل رون!). "
                 "مهم: لا نلمس المقبس أبدا، والطقة الصغيرة لا تخيف. ولا نجر كفوفنا على السجادة عمدا لنطق صديقا. "
                 "ولماذا يطفو اليوسفي بقشره ويغرق بدونه؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الشتاء: لماذا ينتصب الفرو، ولماذا لا نخاف من شرارة صغيرة، وكيف نجري تجربة آمنة في البيت مع أمنا.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "⚡ けが、さかだつ？！ | ねこのバルシク | 子供向けアニメ | 第80話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "どうして、けが、さかだつの？子供向けアニメ\n\n"
                 "⚡ ロンが、ドアを、あけると、「いたっ！ぱちっ！かみついた！」そのあと、フィリャは、ロンの、けが、ほうきみたいに、さかだっているのを、みつけ、すぐに、トパの、けも、さかだちます。ふゆは、どうして、けが、さかだつの？"
                 "ヒントは、みっつ：あおい、ふうせん、ちいさな、かみきれと、くし、ぬれた、て。"
                 "とちゅうで、ロンは、くっつく、ふうせんを、もち、ピクは、みんなと、あそび、なかまたちは、おかを、すべり、なぞなぞが、ふたつ、それから、「けが、たつ？たたない？」ゲーム（ロンみたいに、くるくる！）。"
                 "たいせつな、こと：コンセントは、ぜったいに、さわらない、ちいさな、ぱちっは、こわく、ありません。ともだちを、ぱちっと、させる、ために、わざと、じゅうたんを、こすらないでね。"
                 "では、どうして、みかんは、かわつきだと、うくのに、むくと、しずむのでしょうか？\n\n"
                 "ふゆの、ふしぎ、けが、さかだつ、わけ、ちいさな、ひばなは、こわく、ない、こと、おうちで、ママと、あんぜんな、じっけんを、する、ほうほうを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #ふゆ")},
 'tr': {'title': "⚡ TÜYLER DİKEN DİKEN?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 80",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Tüyler neden diken diken olur? Çocuklar için çizgi film\n\n"
                 "⚡ Ron kapıyı açıyor ve: “Ay! Çıt! Isırıyor!” Sonra Filya, Ronun tüylerinin süpürge gibi diken diken olduğunu görüyor, az sonra Topanın tüyleri de. Tüyler kışın neden diken diken olur?\n\n"
                 "Üç ipucu: mavi bir balon, minik kağıt parçalı bir tarak ve ıslak bir pati. "
                 "Yolda: Ron yapışkan bir balonu tutuyor, Pik herkesle oyun oynuyor, arkadaşlar tepeden kayıyor, iki bilmece var, bir de “Diken diken olur mu, olmaz mı?” oyunu (kim yanılırsa Ron gibi dönüyor!). "
                 "Önemli: Prize asla dokunmayız, küçük çıttan da korkmayız. Bir arkadaşa çıt yapmak için halıda patileri kasten sürtmeyiz de. "
                 "Mandalina neden kabuklu yüzüyor da kabuksuz batıyor?\n\n"
                 "Kış hakkında sevimli, eğitici bir çizgi film: tüyler neden diken diken olur, küçük kıvılcımdan neden korkmayız, evde anneyle güvenli bir deney nasıl yapılır.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış")},
 'id': {'title': "⚡ BULU BERDIRI?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 80",
        'desc': ("Kenapa bulu berdiri? Kartun untuk anak\n\n"
                 "⚡ Ron membuka pintu dan: “Aduh! Klik! Dia menggigit!” Lalu Filya melihat bulu Ron berdiri seperti sapu, dan tak lama bulu Topa juga. Kenapa bulu berdiri di musim dingin?\n\n"
                 "Tiga petunjuk: balon biru, sisir dengan potongan kertas kecil, dan kaki yang basah. "
                 "Di tengah cerita: Ron memegang balon yang menempel, Pik main bersama semua, teman-teman meluncur di bukit, ada dua teka-teki, dan permainan “Berdiri atau tidak?” (yang salah berputar seperti Ron!). "
                 "Penting: stopkontak tidak pernah disentuh, dan klik kecil tidak perlu ditakuti. Kita juga tidak sengaja menggesek kaki di karpet untuk mengklik teman. "
                 "Kenapa jeruk mandarin berkulit mengapung, tapi tanpa kulit tenggelam?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang musim dingin: kenapa bulu berdiri, kenapa percikan kecil tidak menakutkan, dan cara membuat percobaan yang aman di rumah bersama ibu.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| первая часть', len(h), h, '| описание', len(v['desc']))
