# Названия и описания серии 83 «Рождество два раза?!» на 10 языках для YouTube (22.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🎄 РОЖДЕСТВО ДВА РАЗА?! Секрет двух календарей | Кот Барсик | Новая серия 83».
# Вид — как yt82.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Первая часть названия до « | » — на свиток обложки одной строкой (≤ 31 знака):
#   CHRISTMAS TWICE?! / ¿DOS NAVIDADES?! / NATAL DUAS VEZES?! / क्रिसमस दो बार?! / ZWEIMAL WEIHNACHTEN?! / NOËL DEUX FOIS ?! / عيد الميلاد مرتان؟! / クリスマスが 2かい？！ / İKİ KEZ NOEL Mİ?! / NATAL DUA KALI?!
# Дальше — бренд, запрос и номер (TR_CFG в lang_lib.js). Первая строка описания — рождественский запрос; tr и ja — сначала строка TR_CFG. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Последний вопрос — следующая серия («Почему коты любят коробки?»), как в конце tr83.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt83.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "🎄 CHRISTMAS TWICE?! | Barsik the Cat | Christmas Cartoon for Kids | Episode 83",
        'desc': ("Christmas cartoon for kids\n\n"
                 "🎄 Ron wants to open a present once more: it's Christmas again! Barsik wonders: why is there Christmas twice? Pik promises three clues, and the friends test every guess: maybe these are two different holidays, maybe Grandma mixed up the day, or maybe it's all about the sun?\n\n"
                 "The friends call Grandma and friends abroad, turn a flashlight and a ball into the sun and the Earth, walk through the days in the snow and count jump by jump. "
                 "Then comes a cozy evening: kutya, a sweet porridge with honey and nuts, carols, a quiz game and one more secret, the Old New Year. "
                 "And at the end Barsik climbs into an empty gift box: why do cats love boxes?\n\n"
                 "A kind educational Christmas cartoon for kids about calendars, holidays and family traditions.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #christmas #learningforkids")},
 'es': {'title': "🎄 ¿DOS NAVIDADES?! | Barsik el Gato | Dibujos animados para niños | Episodio 83",
        'desc': ("Dibujos animados de Navidad para niños\n\n"
                 "🎄 Ron quiere abrir otro regalo: ¡otra vez es Navidad! Barsik se pregunta: ¿por qué hay dos Navidades? Pik promete tres pistas y los amigos prueban cada idea: ¿serán dos fiestas distintas, se habrá confundido la abuelita o será cosa del sol?\n\n"
                 "Los amigos llaman a la abuelita y a amigos de otros países, convierten una linterna y una pelota en el sol y la Tierra, caminan por los días en la nieve y cuentan salto a salto. "
                 "Después llega una noche acogedora: la kutia, un postre de granos con miel y nueces, villancicos, un juego de preguntas y un secreto más, el Año Nuevo Viejo. "
                 "Y al final Barsik se mete en la caja vacía de un regalo: ¿por qué a los gatos les encantan las cajas?\n\n"
                 "Dibujos animados educativos de Navidad para niños sobre calendarios, fiestas y tradiciones de familia.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #navidad #niños")},
 'pt': {'title': "🎄 NATAL DUAS VEZES?! | Barsik o Gato | Desenho animado infantil | Episódio 83",
        'desc': ("Desenho animado de Natal infantil\n\n"
                 "🎄 O Ron quer abrir mais um presente: é Natal de novo! O Barsik quer saber: por que o Natal é duas vezes? A Pik promete três pistas, e os amigos testam cada palpite: serão duas festas diferentes, a vovó trocou o dia ou é coisa do sol?\n\n"
                 "Os amigos ligam para a vovó e para amigos de outros países, fazem de uma lanterna e uma bola o sol e a Terra, andam pelos dias na neve e contam pulo por pulo. "
                 "Depois vem uma noite aconchegante: a kutia, um mingau doce com mel e nozes, cantigas de Natal, um jogo de perguntas e mais um segredo, o Ano Novo Velho. "
                 "E no fim o Barsik entra numa caixa de presente vazia: por que os gatos amam caixas?\n\n"
                 "Um desenho educativo de Natal para crianças sobre calendários, festas e tradições de família.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #natal")},
 'hi': {'title': "🎄 क्रिसमस दो बार?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 83",
        'desc': ("क्रिसमस कार्टून बच्चों के लिए\n\n"
                 "🎄 रॉन एक और तोहफ़ा खोलना चाहता है: फिर से क्रिसमस! बार्सिक सोचता है: क्रिसमस दो बार क्यों? पिक तीन सुराग़ों का वादा करती है, और दोस्त हर अंदाज़ा जाँचते हैं: क्या ये दो अलग त्योहार हैं, क्या दादी दिन भूल गईं, या ये सूरज की बात है?\n\n"
                 "दोस्त दादी और दूसरे देशों के दोस्तों को फ़ोन करते हैं, टॉर्च और गेंद को सूरज और धरती बनाते हैं, बर्फ़ पर दिन-दिन चलते हैं और कूद-कूदकर गिनते हैं। "
                 "फिर आती है एक प्यारी शाम: कुत्या यानी शहद और मेवे वाली मीठी खीर, कैरल, सवालों का खेल और एक और राज़, पुराना नया साल। "
                 "और आख़िर में बार्सिक तोहफ़े के ख़ाली डिब्बे में बैठ जाता है: बिल्लियों को डिब्बे क्यों पसंद हैं?\n\n"
                 "कैलेंडर, त्योहारों और परिवार की परंपराओं के बारे में बच्चों का प्यारा सीखने वाला कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #क्रिसमस")},
 'de': {'title': "🎄 ZWEIMAL WEIHNACHTEN?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 83",
        'desc': ("Weihnachts-Zeichentrick für Kinder\n\n"
                 "🎄 Ron will noch ein Geschenk öffnen: Schon wieder Weihnachten! Barsik fragt sich: Warum gibt es Weihnachten zweimal? Pik verspricht drei Hinweise, und die Freunde prüfen jede Idee: Sind es zwei verschiedene Feste, hat Oma den Tag verwechselt, oder liegt es an der Sonne?\n\n"
                 "Die Freunde rufen Oma und Freunde in anderen Ländern an, machen aus Lampe und Ball die Sonne und die Erde, laufen im Schnee durch die Tage und zählen Sprung für Sprung. "
                 "Dann kommt ein gemütlicher Abend: Kutja, ein süßer Brei mit Honig und Nüssen, Weihnachtslieder, ein Quizspiel und noch ein Geheimnis, das Alte Neujahr. "
                 "Und am Ende klettert Barsik in eine leere Geschenkschachtel: Warum lieben Katzen Kartons?\n\n"
                 "Ein lieber, lehrreicher Weihnachts-Zeichentrick für Kinder über Kalender, Feste und Familienbräuche.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #weihnachten")},
 'fr': {'title': "🎄 NOËL DEUX FOIS ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 83",
        'desc': ("Dessin animé de Noël pour enfants\n\n"
                 "🎄 Ron veut ouvrir encore un cadeau : c'est de nouveau Noël ! Barsik se demande : pourquoi Noël deux fois ? Pik promet trois indices, et les amis testent chaque idée : est-ce deux fêtes différentes, mamie s'est-elle trompée de jour, ou est-ce à cause du soleil ?\n\n"
                 "Les amis appellent mamie et des amis d'autres pays, font d'une lampe et d'une balle le soleil et la Terre, avancent jour après jour dans la neige et comptent saut après saut. "
                 "Puis vient une soirée douillette : la koutia, une bouillie sucrée au miel et aux noix, des cantiques, un jeu de questions et encore un secret, le Vieux Nouvel An. "
                 "Et à la fin, Barsik grimpe dans un carton de cadeau vide : pourquoi les chats adorent les cartons ?\n\n"
                 "Un dessin animé éducatif de Noël tout doux pour enfants sur les calendriers, les fêtes et les traditions de famille.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #noël")},
 'ar': {'title': "🎄 عيد الميلاد مرتان؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 83",
        'desc': ("كرتون عيد الميلاد للأطفال\n\n"
                 "🎄 يريد رون أن يفتح هدية أخرى: إنه عيد الميلاد من جديد! ويتساءل بارسيك: لماذا عيد الميلاد مرتان؟ تعد بيك بثلاثة أدلة، ويختبر الأصدقاء كل فكرة: هل هما عيدان مختلفان، أم أخطأت الجدة في اليوم، أم أن السبب هو الشمس؟\n\n"
                 "يتصل الأصدقاء بالجدة وبأصدقاء في بلدان أخرى، ويجعلون المصباح شمسا والكرة أرضا، ويمشون مع الأيام في الثلج ويعدون قفزة قفزة. "
                 "ثم تأتي أمسية دافئة: الكوتيا، وهي عصيدة حلوة بالعسل والجوز، وأناشيد، ولعبة أسئلة، وسر جديد هو رأس السنة القديم. "
                 "وفي النهاية يدخل بارسيك صندوق هدية فارغا: لماذا تحب القطط الصناديق؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن التقويم والأعياد وعادات العائلة، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #عيد_الميلاد")},
 'ja': {'title': "🎄 クリスマスが 2かい？！ | ねこのバルシク | 子供向けアニメ | 第83話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "クリスマスの子供向けアニメ\n\n"
                 "🎄 ロンが、もう、いっかい、プレゼントを、あけようと、します。また、クリスマス！バルシクは、ふしぎに、おもいます。どうして、クリスマスは、にかい？ピクが、ヒントは、みっつ！と、いって、みんなで、かんがえを、ためします。ちがう、おまつりなのかな？おばあちゃんが、ひにちを、まちがえたのかな？それとも、おひさまの、せい？"
                 "おばあちゃんや、とおくの、ともだちに、でんわして、ライトと、ボールを、おひさまと、ちきゅうに、して、ゆきの、うえで、いちにちずつ、あるいて、ジャンプで、かぞえます。"
                 "よるは、はちみつと、ナッツの、あまい、おかゆ「クチャ」、キャロル、クイズゲーム、それから、もうひとつの、ひみつ「ふるい、お正月」。"
                 "さいごに、バルシクは、からの、プレゼントの、はこに、はいります。ねこは、どうして、はこが、すきなの？\n\n"
                 "カレンダーや、おまつり、かぞくの、ならわしが、学べる、やさしい、知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #クリスマス")},
 'tr': {'title': "🎄 İKİ KEZ NOEL Mİ?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 83",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Çocuklar için Noel çizgi filmi\n\n"
                 "🎄 Ron bir hediye daha açmak istiyor: yine Noel! Barsik merak ediyor: Noel neden iki kez? Pik üç ipucu vadediyor ve arkadaşlar her tahmini deniyor: bunlar iki ayrı bayram mı, nine günü mü karıştırdı, yoksa iş güneşte mi?\n\n"
                 "Arkadaşlar nineyi ve başka ülkelerdeki dostlarını arıyor, fenerle topu Güneş ve Dünya yapıyor, karda günlerin arasında yürüyor ve zıplaya zıplaya sayıyor. "
                 "Sonra sıcacık bir akşam geliyor: ballı, cevizli tatlı lapa kutya, koleda şarkıları, bir soru oyunu ve bir sır daha, Eski Yeni Yıl. "
                 "Sonunda Barsik boş bir hediye kutusuna giriyor: kediler kutuları neden sever?\n\n"
                 "Takvimler, bayramlar ve aile gelenekleri hakkında sevimli, eğitici bir Noel çizgi filmi.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #noel")},
 'id': {'title': "🎄 NATAL DUA KALI?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 83",
        'desc': ("Kartun Natal untuk anak\n\n"
                 "🎄 Ron ingin membuka satu kado lagi: Natal lagi! Barsik penasaran: kenapa Natal dua kali? Pik menjanjikan tiga petunjuk, dan teman-teman menguji tiap tebakan: apakah ini dua perayaan berbeda, apakah nenek salah hari, atau ini gara-gara matahari?\n\n"
                 "Mereka menelepon nenek dan teman di negara lain, menjadikan senter dan bola sebagai matahari dan Bumi, berjalan di salju hari demi hari, dan menghitung sambil melompat. "
                 "Lalu tibalah malam yang hangat: kutia, bubur manis dengan madu dan kacang, lagu koleda, permainan tebak-tebakan, dan satu rahasia lagi, Tahun Baru Lama. "
                 "Di akhir cerita Barsik masuk ke kardus kado yang kosong: kenapa kucing suka kardus?\n\n"
                 "Kartun edukasi Natal yang ramah untuk anak-anak tentang kalender, hari raya, dan tradisi keluarga.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
