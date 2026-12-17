# Названия и описания серии 77 «Кто прогрыз сыр?!» на 10 языках для YouTube (выход 26.12, 03:00). В perevod/<сборка>.json → ключ "yt".
# Русское: «🧀 КТО ПРОГРЫЗ СЫР?! Барсик ищет три улики | Кот Барсик | Новая серия 77». Первая часть названия (до « | ») — она же на обложке, поэтому коротко:
#   WHO NIBBLED THE CHEESE?! / ¿QUIÉN ROYÓ EL QUESO?! / QUEM ROEU O QUEIJO?! / चीज़ किसने कुतरा?! / WER NAGT AM KÄSE?! / QUI RONGE LE FROMAGE ?! / من قضم الجبن؟! / チーズを、かじったのは、だれ？！ / PEYNİRİ KİM KEMİRDİ?! / SIAPA GIGIT KEJU?!
# СЮРПРИЗ НЕ РАСКРЫВАЕМ: ни в названии, ни в описании не сказано, что дырки — пузырьки газа от малюток-сыроделов (добрых бактерий) и что в пироге дырочки от дрожжей. Есть только завязка (дырка внутри сыра, куда никто не мог залезть), «мышки сыр не так уж любят» и последний вопрос.
#   Отгадки загадок (сыр, мыльный пузырь, луна) тоже не называем: сказано «загадки» и «луна „в дырках“».
# Вид — как yt75.py: {язык: {'title', 'desc'}}, дальше в названии — бренд | главный запрос | «серия» N (trTitle в lang_lib.js). Слова — как в tr77.py; последний вопрос — вопрос серии 78 «Почему мы икаем?» (конец tr77.py), он же заканчивает основной текст описания.
# Первая строка описания — фраза поиска: вопрос серии + «мультик для детей»; tr и ja — сначала строка lang_lib.js, чтобы trDesc её не задвоил. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Правила — как в репликах: нож берут только взрослые; перед едой моем лапки с мылом; чужое без спроса не берём; сначала проверь, потом говори.
# Названия ≤ 100 знаков по len() и в UTF-16, первая часть ≤ 24 знаков (python3 yt77.py печатает длины).
YT = {
 'en': {'title': "🧀 WHO NIBBLED THE CHEESE?! | Barsik the Cat | Cartoon for Kids | Episode 77",
        'desc': ("Who nibbled the cheese? Cartoon for kids\n\n"
                 "🧀 Vacation! Ron is about to eat all the cheese! “Stop, Ron! It's a clue!” There are huge holes in the cheese. Who nibbled it? Everyone looks at Pik…\n\n"
                 "The detectives look for three clues! Ron bites a cookie: the edge comes out zigzag, like a little fence, but the hole in the cheese has a smooth, round edge. "
                 "Out in the yard the friends make snow cheese and tap it with a stick like a sparrow's beak: crumbs everywhere, and in the kitchen there were none! "
                 "The third clue is the strangest: a hole inside the cheese that nobody could have climbed into! "
                 "Everyone says sorry to Pik: check first, then speak! And did you know mice don't really love cheese that much? "
                 "Riddles, a moon “full of holes”, and the game “Where does the hole come from?” (Ron gets one wrong and has to jump!). "
                 "Important: only grown-ups use knives, we wash our paws with soap before eating, and we never take other people's things without asking. "
                 "Why do we hiccup?\n\n"
                 "A kind educational cartoon for kids about little detectives: how to look for clues, why we check before we blame a friend, and why only grown-ups use knives.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #cheese #learningforkids")},
 'es': {'title': "🧀 ¿QUIÉN ROYÓ EL QUESO?! | Barsik el Gato | Dibujos animados para niños | Episodio 77",
        'desc': ("¿Quién royó el queso? Dibujos animados para niños\n\n"
                 "🧀 ¡Vacaciones! ¡Ron se va a comer todo el queso! «¡Alto, Ron! ¡Es una pista!» El queso tiene unos agujeros enormes. ¿Quién lo royó? Todos miran a Pik…\n\n"
                 "¡Los detectives buscan tres pistas! Ron muerde una galleta: el borde le queda con piquitos, como una cerquita, pero el agujero del queso tiene el borde liso y redondo. "
                 "En el patio los amigos hacen queso de nieve y lo golpean con un palo, como el pico de un gorrión: ¡hay migas por todos lados, y en la cocina no había ni una! "
                 "La tercera pista es la más rara: ¡un agujero dentro del queso al que nadie pudo meterse! "
                 "Todos le piden perdón a Pik: ¡primero comprueba y después habla! ¿Y sabían que a los ratones no les gusta tanto el queso? "
                 "Adivinanzas, una luna «llena de agujeros» y el juego «¿De dónde sale el agujero?» (¡Ron se equivoca y tiene que saltar!). "
                 "Importante: ¡el cuchillo es solo para adultos, antes de comer nos lavamos las patitas con jabón y no tomamos lo ajeno sin permiso! "
                 "¿Por qué nos da hipo?\n\n"
                 "Dibujos animados educativos para niños sobre pequeños detectives: cómo buscar pistas, por qué se comprueba antes de culpar a un amigo y por qué el cuchillo es solo para adultos.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #queso #niños")},
 'pt': {'title': "🧀 QUEM ROEU O QUEIJO?! | Barsik o Gato | Desenho animado infantil | Episódio 77",
        'desc': ("Quem roeu o queijo? Desenho animado para crianças\n\n"
                 "🧀 Férias! O Ron vai comer o queijo todo! “Para, Ron! É uma pista!” O queijo está cheio de buracos enormes. Quem roeu? Todo mundo olha para a Pik…\n\n"
                 "Os detetives procuram três pistas! O Ron morde um biscoito: a beirada fica cheia de dentinhos, igual a uma cerquinha, mas o buraco do queijo tem a beirada lisa e redonda. "
                 "No quintal os amigos fazem queijo de neve e batem nele com um pau, como o bico de um pardal: tem farelo por toda parte, e na cozinha não tinha nenhum! "
                 "A terceira pista é a mais estranha: um buraco dentro do queijo onde ninguém conseguiria entrar! "
                 "Todo mundo pede desculpa para a Pik: primeiro confira, depois fale! E você sabia que rato nem gosta tanto de queijo? "
                 "Adivinhas, uma lua “cheia de buracos” e o jogo “De onde vem o buraco?” (o Ron erra e tem que pular!). "
                 "Importante: faca é só para adultos, antes de comer a gente lava as patinhas com sabão e não pega o que é dos outros sem pedir! "
                 "Por que a gente tem soluço?\n\n"
                 "Desenho educativo para crianças sobre pequenos detetives: como procurar pistas, por que a gente confere antes de culpar um amigo e por que faca é só para adultos.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #queijo")},
 'hi': {'title': "🧀 चीज़ किसने कुतरा?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 77",
        'desc': ("चीज़ किसने कुतरा? बच्चों का कार्टून\n\n"
                 "🧀 छुट्टियाँ! रॉन सारा चीज़ खाने ही वाला है! “रुको, रॉन! ये सुराग है!” चीज़ में बहुत बड़े छेद हैं। इसे किसने कुतरा? सब पिक की तरफ़ देखते हैं…\n\n"
                 "जासूस तीन सुराग ढूँढते हैं! रॉन बिस्कुट काटता है: उसका किनारा बाड़ की तरह दाँतेदार बनता है, पर चीज़ के छेद का किनारा चिकना और गोल है। "
                 "आँगन में दोस्त बर्फ़ का चीज़ बनाते हैं और गौरैया की चोंच की तरह डंडे से ठक-ठक करते हैं: हर तरफ़ चूरा, जबकि रसोई में चूरा था ही नहीं! "
                 "तीसरा सुराग सबसे अजीब है: चीज़ के अंदर ऐसा छेद, जिसमें कोई घुस ही नहीं सकता था! "
                 "सब पिक से माफ़ी माँगते हैं: पहले जाँचो, फिर बोलो! और क्या तुम जानते हो कि चूहों को चीज़ इतना पसंद नहीं? "
                 "पहेलियाँ, “छेदों वाला” चाँद और खेल “छेद कहाँ से आया?” (रॉन ग़लती करता है और उछलता है!)। "
                 "ज़रूरी बात: चाकू सिर्फ़ बड़े उठाते हैं, खाने से पहले पंजे साबुन से धोते हैं, और किसी की चीज़ बिना पूछे नहीं लेते! "
                 "हमें हिचकी क्यों आती है?\n\n"
                 "छोटे जासूसों के बारे में बच्चों का प्यारा शैक्षिक कार्टून: सुराग कैसे ढूँढते हैं, दोस्त पर इल्ज़ाम लगाने से पहले जाँच क्यों करते हैं, और चाकू सिर्फ़ बड़ों के लिए क्यों है।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #चीज़")},
 'de': {'title': "🧀 WER NAGT AM KÄSE?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 77",
        'desc': ("Wer hat am Käse genagt? Zeichentrick für Kinder\n\n"
                 "🧀 Ferien! Ron will gleich den ganzen Käse futtern! „Halt, Ron! Das ist ein Hinweis!“ Der Käse hat riesige Löcher. Wer hat daran genagt? Alle schauen zu Pik …\n\n"
                 "Die Detektive suchen drei Hinweise! Ron beißt in einen Keks: Der Rand wird zackig wie ein Zäunchen, aber das Loch im Käse hat einen glatten, runden Rand. "
                 "Im Hof bauen die Freunde Schneekäse und klopfen mit einem Stock darauf wie ein Spatz mit dem Schnabel: Überall Krümel – und in der Küche lag keiner! "
                 "Der dritte Hinweis ist der seltsamste: ein Loch mitten im Käse, in das keiner hineinklettern konnte! "
                 "Alle entschuldigen sich bei Pik: Erst prüfen, dann reden! Und wusstet ihr, dass Mäuse Käse gar nicht so sehr mögen? "
                 "Rätsel, ein Mond „voller Löcher“ und das Spiel „Woher kommt das Loch?“ (Ron irrt sich und muss hüpfen!). "
                 "Wichtig: Messer nehmen nur Erwachsene, vor dem Essen waschen wir die Pfoten mit Seife, und Fremdes nehmen wir nicht ohne zu fragen! "
                 "Warum haben wir Schluckauf?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über kleine Detektive: wie man Hinweise sucht, warum man prüft, bevor man einen Freund beschuldigt, und warum nur Erwachsene Messer nehmen.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #käse")},
 'fr': {'title': "🧀 QUI RONGE LE FROMAGE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 77",
        'desc': ("Qui a rongé le fromage ? Dessin animé pour enfants\n\n"
                 "🧀 Les vacances ! Ron va manger tout le fromage ! « Arrête, Ron ! C'est un indice ! » Le fromage a d'énormes trous. Qui l'a rongé ? Tout le monde regarde Pik…\n\n"
                 "Les détectives cherchent trois indices ! Ron croque un biscuit : le bord est tout en dents, comme une barrière, mais le trou du fromage a un bord lisse et rond. "
                 "Dans la cour, les amis fabriquent du fromage de neige et tapent dessus avec un bâton, comme un moineau avec son bec : des miettes partout, alors que dans la cuisine, il n'y en avait pas ! "
                 "Le troisième indice est le plus étrange : un trou à l'intérieur du fromage, où personne n'a pu entrer ! "
                 "Tous demandent pardon à Pik : d'abord vérifier, ensuite parler ! Et savez-vous que les souris n'aiment pas tant le fromage ? "
                 "Des devinettes, une lune « pleine de trous » et le jeu « D'où vient le trou ? » (Ron se trompe et doit sauter !). "
                 "Important : seuls les adultes prennent le couteau, on se lave les pattes au savon avant de manger, et on ne prend pas ce qui est aux autres sans demander ! "
                 "Pourquoi a-t-on le hoquet ?\n\n"
                 "Un dessin animé éducatif pour enfants sur les petits détectives : comment chercher des indices, pourquoi on vérifie avant d'accuser un ami, et pourquoi seuls les adultes prennent le couteau.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #fromage")},
 'ar': {'title': "🧀 من قضم الجبن؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 77",
        'desc': ("من قضم الجبن؟ كرتون للأطفال\n\n"
                 "🧀 إجازة! رون يريد أن يأكل كل الجبن! «قف يا رون! هذا دليل!» في الجبن ثقوب كبيرة. فمن قضمه؟ الجميع ينظرون إلى بيك…\n\n"
                 "المحققون يبحثون عن ثلاثة أدلة! رون يقضم بسكويتة: حافتها مسننة كالسياج، أما ثقب الجبن فحافته ملساء ومستديرة. "
                 "وفي الساحة يصنع الأصدقاء جبن ثلج وينقرون عليه بعصا كمنقار العصفور: الفتات في كل مكان، وفي المطبخ لم يكن هناك فتات! "
                 "والدليل الثالث أغربها: ثقب داخل الجبن لا يستطيع أحد دخوله! "
                 "الجميع يعتذرون لبيك: تحقق أولا ثم تكلم! وهل تعلمون أن الفئران لا تحب الجبن كثيرا؟ "
                 "ألغاز، وقمر «مليء بالثقوب»، ولعبة «من أين جاء الثقب؟» (رون يخطئ فيقفز!). "
                 "مهم: السكين للكبار فقط، ونغسل أيدينا بالصابون قبل الأكل، ولا نأخذ ما لغيرنا دون إذن! "
                 "ولماذا نصاب بالفواق؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن المحققين الصغار: كيف نبحث عن الأدلة، ولماذا نتحقق قبل أن نتهم صديقا، ولماذا السكين للكبار فقط.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الجبن")},
 'ja': {'title': "🧀 チーズを、かじったのは、だれ？！ | ねこのバルシク | 子供向けアニメ | 第77話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "チーズを、かじったのは、だれ？子供向けアニメ\n\n"
                 "🧀 おやすみだ！ロンは、チーズを、ぜんぶ、たべようと、します。「まって、ロン！それは、ヒントだよ！」チーズには、おおきな、あなが、いっぱい。かじったのは、だれ？みんなが、ピクを、みています…"
                 "たんていたちが、ヒントを、みっつ、さがします！ロンが、クッキーを、かじると、ふちは、さくみたいに、ギザギザ。でも、チーズの、あなの、ふちは、つるつるで、まんまる。"
                 "にわでは、ゆきの、チーズを、つくって、すずめの、くちばしみたいに、ぼうで、とんとん。かけらが、いっぱい。でも、だいどころには、ひとつも、ありませんでした！"
                 "みっつめの、ヒントは、いちばん、ふしぎ：チーズの、なかの、あな。だれも、はいれません！"
                 "みんなは、ピクに、ごめんね。しらべてから、はなそうね！それに、ねずみは、チーズが、そんなに、すきじゃ、ないんだって。"
                 "なぞなぞと、「あなだらけ」の、おつきさま、「あなは、どこから？」ゲーム（ロンは、まちがえて、ジャンプ！）。"
                 "たいせつな、こと：ほうちょうは、おとなだけ。たべるまえに、てを、せっけんで、あらおう。ひとの、ものは、きかずに、とらないよ！"
                 "では、どうして、しゃっくりが、でるのでしょうか？\n\n"
                 "ヒントの、さがしかた、ともだちを、うたがう、まえに、しらべる、わけ、ほうちょうを、おとなだけが、つかう、わけを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #チーズ")},
 'tr': {'title': "🧀 PEYNİRİ KİM KEMİRDİ?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 77",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Peyniri kim kemirdi? Çocuklar için çizgi film\n\n"
                 "🧀 Tatil! Ron bütün peyniri yemek üzere! “Dur Ron, bu bir ipucu!” Peynirde kocaman delikler var. Peyniri kim kemirdi? Herkes Pik'e bakıyor…\n\n"
                 "Dedektifler üç ipucu arıyor! Ron bir kurabiye ısırıyor: kenarı çit gibi diş diş oluyor, ama peynirdeki deliğin kenarı pürüzsüz ve yuvarlak. "
                 "Bahçede arkadaşlar kar peyniri yapıp serçenin gagası gibi sopayla vuruyor: her yerde kırıntı, oysa mutfakta hiç yoktu! "
                 "Üçüncü ipucu en tuhafı: peynirin içinde kimsenin giremeyeceği bir delik! "
                 "Herkes Pik'ten özür diliyor: önce kontrol et, sonra konuş! Üstelik fareler peyniri o kadar da sevmiyor! "
                 "Bilmeceler, “delik deşik” bir ay ve “Delik nereden geldi?” oyunu (Ron yanılıyor ve zıplıyor!). "
                 "Önemli: bıçağı sadece büyükler alır, yemekten önce patilerimizi sabunla yıkarız, başkasının şeyini sormadan almayız! "
                 "Peki neden hıçkırık tutar?\n\n"
                 "Küçük dedektifler hakkında sevimli, eğitici bir çizgi film: ipuçları nasıl aranır, arkadaşı suçlamadan önce neden kontrol ederiz, bıçağı neden sadece büyükler alır.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #peynir")},
 'id': {'title': "🧀 SIAPA GIGIT KEJU?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 77",
        'desc': ("Siapa gigit keju? Kartun untuk anak\n\n"
                 "🧀 Libur! Ron mau menghabiskan semua keju! “Stop, Ron! Itu petunjuk!” Kejunya penuh lubang besar. Siapa yang gigit keju? Semua menoleh ke Pik…\n\n"
                 "Para detektif mencari tiga petunjuk! Ron menggigit kue kering: pinggirnya bergerigi seperti pagar, tapi lubang di keju pinggirnya halus dan bulat. "
                 "Di halaman, teman-teman membuat keju salju dan mengetuknya dengan tongkat seperti paruh burung gereja: remah di mana-mana, padahal di dapur tidak ada sama sekali! "
                 "Petunjuk ketiga paling aneh: lubang di dalam keju yang tidak mungkin dimasuki siapa pun! "
                 "Semua minta maaf pada Pik: periksa dulu, baru bicara! Dan tahukah kalian, tikus tidak terlalu suka keju? "
                 "Teka-teki, bulan yang “penuh lubang”, dan permainan “Lubang ini dari mana?” (Ron salah dan harus melompat!). "
                 "Penting: pisau hanya untuk orang dewasa, sebelum makan cuci tangan pakai sabun, dan barang orang lain tidak diambil tanpa izin! "
                 "Kenapa kita cegukan?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang detektif cilik: cara mencari petunjuk, kenapa kita memeriksa dulu sebelum menuduh teman, dan kenapa pisau hanya untuk orang dewasa.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| первая часть', len(h), h, '| описание', len(v['desc']))
