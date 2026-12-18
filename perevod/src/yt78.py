# Названия и описания серии 78 «Икота напала?!» на 10 языках для YouTube (выход 27.12). В perevod/<сборка>.json → ключ "yt".
# Русское: «🍪 ИКОТА НАПАЛА?! Кто прячется в животе у Рона | Кот Барсик | Новая серия 78». Первая часть названия (до « | ») — она же на обложке, поэтому коротко:
#   HICCUP ATTACK?! / ¿ATAQUE DE HIPO?! / ATAQUE DE SOLUÇO?! / हिचकी का हमला?! / SCHLUCKAUF-ALARM?! / ATTAQUE DE HOQUET ?! / هجوم الفواق؟! / しゃっくりが、とまらない？！ / HIÇKIRIK SALDIRISI?! / SERANGAN CEGUKAN?!
# СЮРПРИЗ НЕ РАСКРЫВАЕМ: ни в названии, ни в описании не сказано, что «батут» — мышца под лёгкими, а «дверца» — голосовые связки, и как именно они дают «ик». Есть только завязка (Рон ест печенье и скачет, «запью залпом»), «три подсказки», игра и последний вопрос.
#   Что помогает (вода маленькими глотками, дыхание, подождать) тоже не перечисляем: сказано «как по-доброму помочь».
# Вид — как yt77.py: {язык: {'title', 'desc'}}, дальше в названии — бренд | главный запрос | «серия» N (trTitle в lang_lib.js). Слова — как в tr78.py; последний вопрос — вопрос серии 79 «Почему ёлка зимой зелёная?» (конец tr78.py), он же заканчивает основной текст описания.
# Первая строка описания — фраза поиска: вопрос серии + «мультик для детей»; tr и ja — сначала строка lang_lib.js, чтобы trDesc её не задвоил. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Правила — как в репликах: пугать друга не надо; если икота долго не проходит — сказать маме или папе.
# Названия ≤ 100 знаков по len() и в UTF-16, первая часть ≤ 24 знаков (python3 yt78.py печатает длины).
YT = {
 'en': {'title': "🍪 HICCUP ATTACK?! | Barsik the Cat | Cartoon for Kids | Episode 78",
        'desc': ("Why do we hiccup? Cartoon for kids\n\n"
                 "🍪 Vacation! Ron eats a cookie — hic! — and starts bouncing like a ball. “I'll wash it down with a whole bottle in one gulp!” “Wait, Ron!” Why do we hiccup? Three hints, and the friends find out who is hiding in Ron's tummy…\n\n"
                 "Ron is sure somebody must be thinking of him and calls grandma. Topa and Filya race to see who eats faster, and Ron runs out into the snow to escape the hiccups, but they catch up even there! "
                 "Then comes a riddle, the game “Will they hiccup or not?” (Ron gets one wrong and has to jump!) and a snowy slide. "
                 "Important: we help a friend kindly and never scare them, and if the hiccups don't go away for a very long time, we tell mom or dad. "
                 "Why is the fir tree green in winter?\n\n"
                 "A kind educational cartoon for kids about hiccups: why they happen, how to help a friend kindly, and why it's good to eat slowly.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #hiccups #learningforkids")},
 'es': {'title': "🍪 ¿ATAQUE DE HIPO?! | Barsik el Gato | Dibujos animados para niños | Episodio 78",
        'desc': ("¿Por qué nos da hipo? Dibujos animados para niños\n\n"
                 "🍪 ¡Vacaciones! Ron se come una galleta — ¡hip! — y empieza a saltar como una pelota. «¡Me tomo una botella entera de un trago!» «¡Espera, Ron!» ¿Por qué nos da hipo? Con tres ayuditas, los amigos descubren quién se esconde en la panza de Ron…\n\n"
                 "Ron está seguro de que alguien lo recuerda y llama a su abuela. Topa y Filya compiten a ver quién come más rápido, y Ron sale corriendo a la nieve para escapar del hipo, ¡pero lo alcanza hasta allá! "
                 "Después hay una adivinanza, el juego «¿Tendrá hipo o no?» (¡Ron se equivoca y tiene que saltar!) y un paseo en trineo. "
                 "Importante: ayudamos a un amigo con cariño y nunca lo asustamos, y si el hipo no se pasa en mucho tiempo, se lo decimos a mamá o a papá. "
                 "¿Por qué el abeto es verde en invierno?\n\n"
                 "Dibujos animados educativos para niños sobre el hipo: por qué nos da, cómo ayudar a un amigo con cariño y por qué conviene comer despacio.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #hipo #niños")},
 'pt': {'title': "🍪 ATAQUE DE SOLUÇO?! | Barsik o Gato | Desenho animado infantil | Episódio 78",
        'desc': ("Por que a gente tem soluço? Desenho animado para crianças\n\n"
                 "🍪 Férias! O Ron come um biscoito — hic! — e começa a pular que nem uma bola. “Vou beber a garrafa inteira de uma vez!” “Espera, Ron!” Por que a gente tem soluço? Com três dicas, os amigos descobrem quem se esconde na barriga do Ron…\n\n"
                 "O Ron tem certeza de que alguém está lembrando dele e liga para a vovó. O Topa e o Filya apostam quem come mais rápido, e o Ron sai correndo para a neve para fugir do soluço, mas ele pega o Ron até lá! "
                 "Depois tem uma adivinha, o jogo “Vai ter soluço ou não?” (o Ron erra e tem que pular!) e uma descida de trenó. "
                 "Importante: a gente ajuda o amigo com carinho e nunca assusta, e se o soluço demora muito para passar, conta pra mamãe ou pro papai. "
                 "Por que o pinheirinho é verde no inverno?\n\n"
                 "Desenho educativo para crianças sobre o soluço: por que ele aparece, como ajudar um amigo com carinho e por que é bom comer devagar.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #soluço")},
 'hi': {'title': "🍪 हिचकी का हमला?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 78",
        'desc': ("हमें हिचकी क्यों आती है? बच्चों का कार्टून\n\n"
                 "🍪 छुट्टियाँ! रॉन बिस्कुट खाता है — हिक! — और गेंद की तरह उछलने लगता है। “मैं पूरी बोतल एक साँस में पी लूँगा!” “रुको, रॉन!” हमें हिचकी क्यों आती है? तीन इशारों से दोस्त पता लगाते हैं कि रॉन के पेट में कौन छिपा है…\n\n"
                 "रॉन को पक्का लगता है कि कोई उसे याद कर रहा है, और वो दादी को फ़ोन करता है। टोपा और फ़िल्या में होड़ लगती है कि कौन तेज़ खाता है, और रॉन हिचकी से बचने बर्फ़ में भाग जाता है, पर वहाँ भी वो उसे पकड़ लेती है! "
                 "फिर एक पहेली, खेल “हिचकी आएगी या नहीं?” (रॉन ग़लती करता है और उछलता है!) और बर्फ़ पर फिसलना। "
                 "ज़रूरी बात: दोस्त की मदद प्यार से करते हैं, उसे डराते नहीं, और अगर हिचकी बहुत देर तक न रुके, तो मम्मी या पापा को बताते हैं। "
                 "देवदार सर्दियों में हरा क्यों रहता है?\n\n"
                 "हिचकी के बारे में बच्चों का प्यारा शैक्षिक कार्टून: वो क्यों आती है, दोस्त की मदद प्यार से कैसे करें, और धीरे-धीरे खाना अच्छा क्यों है।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #हिचकी")},
 'de': {'title': "🍪 SCHLUCKAUF-ALARM?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 78",
        'desc': ("Warum haben wir Schluckauf? Zeichentrick für Kinder\n\n"
                 "🍪 Ferien! Ron isst einen Keks — hick! — und hüpft wie ein Ball. „Ich trinke die ganze Flasche in einem Zug!“ „Halt, Ron!“ Warum haben wir Schluckauf? Mit drei Tipps finden die Freunde heraus, wer in Rons Bauch steckt …\n\n"
                 "Ron ist sicher, dass jemand an ihn denkt, und ruft die Oma an. Topa und Filya wetteifern, wer schneller isst, und Ron rennt in den Schnee, um dem Schluckauf zu entkommen – doch er holt ihn sogar dort ein! "
                 "Danach gibt es ein Rätsel, das Spiel „Schluckauf oder nicht?“ (Ron irrt sich und muss hüpfen!) und eine Schlittenfahrt. "
                 "Wichtig: Wir helfen einem Freund freundlich und erschrecken ihn nicht, und wenn der Schluckauf sehr lange bleibt, sagen wir es Mama oder Papa. "
                 "Warum ist der Tannenbaum im Winter grün?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über den Schluckauf: warum er kommt, wie man einem Freund freundlich hilft und warum langsames Essen gut ist.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #schluckauf")},
 'fr': {'title': "🍪 ATTAQUE DE HOQUET ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 78",
        'desc': ("Pourquoi a-t-on le hoquet ? Dessin animé pour enfants\n\n"
                 "🍪 Les vacances ! Ron mange un biscuit — hic ! — et se met à rebondir comme une balle. « Je bois toute la bouteille d'un trait ! » « Arrête, Ron ! » Pourquoi a-t-on le hoquet ? Avec trois pistes, les amis trouvent qui se cache dans le ventre de Ron…\n\n"
                 "Ron est sûr que quelqu'un pense à lui et appelle mamie. Topa et Filya font la course à qui mange le plus vite, et Ron file dans la neige pour fuir le hoquet, mais il le rattrape même là-bas ! "
                 "Ensuite, il y a une devinette, le jeu « Hoquet ou pas ? » (Ron se trompe et doit sauter !) et une descente en luge. "
                 "Important : on aide un ami gentiment sans lui faire peur, et si le hoquet dure très longtemps, on le dit à maman ou à papa. "
                 "Pourquoi le sapin est-il vert en hiver ?\n\n"
                 "Un dessin animé éducatif pour enfants sur le hoquet : pourquoi il vient, comment aider un ami gentiment et pourquoi il est bon de manger lentement.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hoquet")},
 'ar': {'title': "🍪 هجوم الفواق؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 78",
        'desc': ("لماذا نصاب بالفواق؟ كرتون للأطفال\n\n"
                 "🍪 إجازة! رون يأكل بسكويتة — هِك! — ويقفز كالكرة. «سأشرب الزجاجة كلها دفعة واحدة!» «انتظر يا رون!» لماذا نصاب بالفواق؟ بثلاثة تلميحات يعرف الأصدقاء من يختبئ في بطن رون…\n\n"
                 "رون واثق أن أحدا يتذكره فيتصل بجدته. وتوبا وفيليا يتسابقان في الأكل، ويركض رون إلى الثلج ليهرب من الفواق، لكنه يلحق به حتى هناك! "
                 "ثم لغز ولعبة «يصاب بالفواق أم لا؟» (رون يخطئ فيقفز!) وانزلاق على الثلج. "
                 "مهم: نساعد الصديق بلطف ولا نخيفه، وإذا طال الفواق كثيرا نخبر أمنا أو أبانا. "
                 "ولماذا شجرة التنوب خضراء في الشتاء؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الفواق: لماذا يأتي، وكيف نساعد صديقا بلطف، ولماذا من الجيد أن نأكل ببطء.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الفواق")},
 'ja': {'title': "🍪 しゃっくりが、とまらない？！ | ねこのバルシク | 子供向けアニメ | 第78話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "どうして、しゃっくりが、でるの？子供向けアニメ\n\n"
                 "🍪 おやすみだ！ロンは、クッキーを、たべて…ひっく！ボールみたいに、はねはじめます。「ボトルを、まるごと、いっきに、のむぞ！」「まって、ロン！」どうして、しゃっくりが、でるの？ヒントを、みっつ、あつめて、ロンの、おなかに、だれが、かくれているか、さがします…"
                 "ロンは、だれかが、じぶんを、おもいだしていると、おもって、おばあちゃんに、でんわ。トパと、フィリャは、どっちが、はやく、たべるか、きょうそう。ロンは、ゆきの、なかへ、にげますが、しゃっくりは、そこでも、おいかけてきます！"
                 "なぞなぞと、「しゃっくり、でる？でない？」ゲーム（ロンは、まちがえて、ジャンプ！）、それから、そりすべりも。"
                 "たいせつな、こと：ともだちは、やさしく、たすけて、おどかさないよ。しゃっくりが、とても、ながく、とまらなければ、ママか、パパに、いおうね。"
                 "では、どうして、もみの、きは、ふゆも、みどりなのでしょうか？\n\n"
                 "しゃっくりが、でるわけ、ともだちを、やさしく、たすける、ほうほう、ゆっくり、たべると、いいわけを、学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #しゃっくり")},
 'tr': {'title': "🍪 HIÇKIRIK SALDIRISI?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 78",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Neden hıçkırık tutar? Çocuklar için çizgi film\n\n"
                 "🍪 Tatil! Ron bir kurabiye yiyor — hık! — ve top gibi zıplamaya başlıyor. “Koca şişeyi bir dikişte içeceğim!” “Dur Ron!” Neden hıçkırık tutar? Üç ipucuyla arkadaşlar Ron'un karnında kimin saklandığını buluyor…\n\n"
                 "Ron birinin onu andığından emin ve babaanneyi arıyor. Topa ile Filya kim daha hızlı yiyecek diye yarışıyor, Ron da hıçkırıktan kaçmak için karda koşuyor, ama hıçkırık onu orada bile yakalıyor! "
                 "Sonra bir bilmece, “Hıçkırır mı, hıçkırmaz mı?” oyunu (Ron yanılıyor ve zıplıyor!) ve karda kızak keyfi var. "
                 "Önemli: arkadaşımıza nazikçe yardım ederiz, onu korkutmayız, hıçkırık çok uzun geçmezse anneye ya da babaya söyleriz. "
                 "Ladin kışın neden yeşil?\n\n"
                 "Hıçkırık hakkında sevimli, eğitici bir çizgi film: neden tutar, arkadaşa nazikçe nasıl yardım edilir, yavaş yemek neden iyidir.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #hıçkırık")},
 'id': {'title': "🍪 SERANGAN CEGUKAN?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 78",
        'desc': ("Kenapa kita cegukan? Kartun untuk anak\n\n"
                 "🍪 Libur! Ron makan kue kering — hik! — lalu mulai melompat seperti bola. “Aku minum sebotol sekaligus!” “Tunggu, Ron!” Kenapa kita cegukan? Dengan tiga petunjuk, teman-teman mencari tahu siapa yang sembunyi di perut Ron…\n\n"
                 "Ron yakin ada yang sedang mengingatnya, lalu menelepon nenek. Topa dan Filya adu cepat makan, dan Ron berlari ke salju untuk kabur dari cegukan, tapi cegukannya menyusul sampai ke sana! "
                 "Lalu ada teka-teki, permainan “Cegukan atau tidak?” (Ron salah dan harus melompat!), dan main seluncur di salju. "
                 "Penting: kita menolong teman dengan baik dan tidak mengagetkannya, dan kalau cegukan lama sekali tidak hilang, kita bilang ke ibu atau ayah. "
                 "Kenapa cemara hijau di musim dingin?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang cegukan: kenapa bisa terjadi, cara menolong teman dengan baik, dan kenapa makan pelan-pelan itu bagus.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| первая часть', len(h), h, '| описание', len(v['desc']))
