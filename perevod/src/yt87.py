# Названия и описания серии 87 «Первая звезда?!» на 10 языках для YouTube (26.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «⭐ ПЕРВАЯ ЗВЕЗДА?! Куда звёзды прячутся днём | Кот Барсик | Новая серия 87».
# Вид названия (решение 22.12): «⭐ <ЗАГАДКА?!> | <бренд> | <эпизод 87>» без цепочки запросов; бренд и «эпизод» — как в yt86.py.
# Словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Загадка до « | » — на обложку одной строкой (≤ 31 знака).
# Первая строка описания — запрос про звёзды; tr и ja — сначала строка TR_CFG. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Последний вопрос — следующая серия («С Рождеством!»), как в конце tr87.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt87.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "⭐ THE FIRST STAR?! | Barsik the Cat | Episode 87",
        'desc': ("Where do stars go in the daytime? A cartoon for kids\n\n"
                 "⭐ Which star shines first, and where do stars hide by day? Barsik promises three clues, and the friends test every guess with a flashlight and a ball.\n\n"
                 "The stars don't go anywhere: the Sun is simply so bright that we can't see them. The Sun is a star too, the closest one, and the other stars are faraway suns. In the evening the brightest lights show first, and sometimes the first one is a planet shining with the Sun's light. Never look at the Sun!\n"
                 "On Christmas Eve many families wait for the first star, which reminds them of the Christmas Star. Then Grandma says tomorrow is Christmas and carolers will come. How do people celebrate Christmas?\n\n"
                 "A kind educational cartoon for kids about stars, the Sun and Christmas Eve.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #stars #learningforkids")},
 'es': {'title': "⭐ ¿LA PRIMERA ESTRELLA?! | Barsik el Gato | Episodio 87",
        'desc': ("¿Dónde están las estrellas de día? Dibujos animados para niños\n\n"
                 "⭐ ¿Qué estrella sale primero y dónde se esconden de día? Barsik promete tres pistas y los amigos prueban cada idea con una linterna y una pelota.\n\n"
                 "Las estrellas no se van: el Sol brilla tanto que no las vemos. El Sol también es una estrella, la más cercana, y las otras son soles lejanos. Al anochecer primero salen las luces más brillantes, y a veces la primera es un planeta que brilla con la luz del Sol. ¡No hay que mirar al Sol!\n"
                 "En Nochebuena muchas familias esperan la primera estrella, que recuerda a la Estrella de Navidad. Luego la abuela dice que mañana es Navidad y vendrán a cantar villancicos. ¿Cómo se celebra la Navidad?\n\n"
                 "Dibujos animados educativos para niños sobre las estrellas, el Sol y la Nochebuena.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #estrellas #niños")},
 'pt': {'title': "⭐ A PRIMEIRA ESTRELA?! | Barsik o Gato | Episódio 87",
        'desc': ("Onde ficam as estrelas de dia? Desenho animado infantil\n\n"
                 "⭐ Qual estrela surge primeiro, e onde as estrelas se escondem de dia? O Barsik promete três pistas, e os amigos testam cada palpite com uma lanterna e uma bola.\n\n"
                 "As estrelas não vão embora: o Sol brilha tanto que não dá pra ver. O Sol também é uma estrela, a mais perto, e as outras são sóis distantes. À noite primeiro aparecem as luzes mais brilhantes, e às vezes a primeira é um planeta que brilha com a luz do Sol. Nunca olhe para o Sol!\n"
                 "Na véspera de Natal muitas famílias esperam a primeira estrela, que lembra a Estrela de Natal. Depois a vovó diz que amanhã é Natal e vêm os cantores. Como se comemora o Natal?\n\n"
                 "Um desenho educativo para crianças sobre as estrelas, o Sol e a véspera de Natal.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #estrelas")},
 'hi': {'title': "⭐ पहला तारा?! | बिल्ली बार्सिक | एपिसोड 87",
        'desc': ("दिन में तारे कहाँ छिपते हैं? बच्चों का कार्टून\n\n"
                 "⭐ पहले कौन सा तारा चमकता है, और दिन में तारे कहाँ जाते हैं? बार्सिक तीन सुराग़ों का वादा करता है, और दोस्त टॉर्च और गेंद से हर अंदाज़ा जाँचते हैं।\n\n"
                 "तारे कहीं नहीं जाते: सूरज इतना तेज़ है कि वे दिखते नहीं। सूरज भी एक तारा है, सबसे पास वाला, और बाक़ी तारे दूर के सूरज हैं। शाम को सबसे तेज़ रोशनियाँ पहले दिखती हैं, और कभी पहली वाली कोई ग्रह होता है, जो सूरज की रोशनी से चमकता है। सूरज को कभी सीधे मत देखना!\n"
                 "क्रिसमस की पूर्व संध्या पर कई परिवार पहले तारे का इंतज़ार करते हैं, जो क्रिसमस के तारे की याद दिलाता है। फिर दादी बताती हैं कि कल क्रिसमस है और गाने वाले आएँगे। क्रिसमस कैसे मनाते हैं?\n\n"
                 "तारों, सूरज और क्रिसमस के बारे में बच्चों का प्यारा सीखने वाला कार्टून।\n\n"
                 "🐱 बिल्ली बार्सिक — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #तारे")},
 'de': {'title': "⭐ DER ERSTE STERN?! | Barsik der Kater | Folge 87",
        'desc': ("Wo sind die Sterne am Tag? Zeichentrick für Kinder\n\n"
                 "⭐ Welcher Stern leuchtet zuerst, und wo verstecken sich die Sterne am Tag? Barsik verspricht drei Hinweise, und die Freunde prüfen jede Idee mit Taschenlampe und Ball.\n\n"
                 "Die Sterne gehen nicht weg: Die Sonne ist so hell, dass man sie nicht sieht. Die Sonne ist auch ein Stern, der nächste, und die anderen Sterne sind ferne Sonnen. Abends sieht man zuerst die hellsten Lichter, und manchmal ist das erste ein Planet, der mit dem Licht der Sonne leuchtet. Nie in die Sonne schauen!\n"
                 "An Heiligabend warten viele Familien auf den ersten Stern, der an den Weihnachtsstern erinnert. Dann sagt die Oma, dass morgen Weihnachten ist und Sänger kommen. Wie feiert man Weihnachten?\n\n"
                 "Ein lieber, lehrreicher Zeichentrick für Kinder über Sterne, die Sonne und Heiligabend.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #sterne")},
 'fr': {'title': "⭐ LA PREMIÈRE ÉTOILE ?! | Barsik le Chat | Épisode 87",
        'desc': ("Où sont les étoiles le jour ? Dessin animé pour enfants\n\n"
                 "⭐ Quelle étoile brille en premier, et où se cachent les étoiles le jour ? Barsik promet trois indices, et les amis testent chaque idée avec une lampe et un ballon.\n\n"
                 "Les étoiles ne partent pas : le Soleil brille tellement qu'on ne les voit pas. Le Soleil aussi est une étoile, la plus proche, et les autres sont des soleils lointains. Le soir, les lumières les plus vives apparaissent d'abord, et parfois la première est une planète éclairée par le Soleil. Il ne faut jamais regarder le Soleil !\n"
                 "Au réveillon, beaucoup de familles attendent la première étoile, qui rappelle l'étoile de Noël. Puis mamie annonce que demain c'est Noël et que des chanteurs viendront. Comment fête-t-on Noël ?\n\n"
                 "Un dessin animé éducatif tout doux pour enfants sur les étoiles, le Soleil et le réveillon.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #étoiles")},
 'ar': {'title': "⭐ أول نجمة؟! | القط بارسيك | الحلقة 87",
        'desc': ("أين تختبئ النجوم في النهار؟ كرتون للأطفال\n\n"
                 "⭐ أي نجمة تظهر أولا، وأين تختبئ النجوم نهارا؟ يعد بارسيك بثلاثة أدلة، ويختبر الأصدقاء كل فكرة بمصباح وكرة.\n\n"
                 "النجوم لا تذهب إلى أي مكان: الشمس ساطعة جدا فلا نراها. الشمس نجمة أيضا، وهي الأقرب، وبقية النجوم شموس بعيدة. في المساء تظهر الأضواء الأسطع أولا، وأحيانا يكون أولها كوكبا يضيء بنور الشمس. ولا ننظر إلى الشمس أبدا!\n"
                 "في ليلة العيد تنتظر أسر كثيرة أول نجمة، فهي تذكرها بنجمة الميلاد. ثم تقول الجدة إن غدا عيد الميلاد وسيأتي المنشدون. فكيف يحتفل الناس بعيد الميلاد؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن النجوم والشمس وليلة العيد، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #النجوم")},
 'ja': {'title': "⭐ いちばんぼし？！ | ねこのバルシク | 第87話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "ひるまの、ほしは、どこに、いるのかな？\n\n"
                 "⭐ いちばんに、ひかる、ほしは、どれ？ひるまは、どこに、かくれるの？バルシクが、ヒントは、みっつ！と、いって、みんなで、ライトと、ボールを、つかって、ためします。\n\n"
                 "ほしは、どこにも、いきません。おひさまが、まぶしくて、みえないだけ。おひさまも、ほしで、いちばん、ちかい、ほしです。ほかの、ほしは、とおくの、おひさま。ゆうがたは、あかるい、ひかりから、みえて、さいしょの、ひとつが、わくせいの、ことも。おひさまは、ぜったいに、みないでね！\n"
                 "クリスマスイブには、いちばんぼしを、まつ、かぞくが、たくさん。クリスマスの、ほしを、おもいだします。おばあちゃんは、あしたは、クリスマス、うたの、ひとたちも、くるよ、と、いいます。クリスマスは、どうやって、おいわいするのかな？\n\n"
                 "ほしや、おひさま、クリスマスイブが、学べる、やさしい、知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #ほし")},
 'tr': {'title': "⭐ İLK YILDIZ?! | Kedi Barsik | Bölüm 87",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Yıldızlar gündüz nereye gider?\n\n"
                 "⭐ İlk hangi yıldız parlar, yıldızlar gündüz nereye saklanır? Barsik üç ipucu vadediyor ve arkadaşlar her tahmini fener ve topla deniyor.\n\n"
                 "Yıldızlar bir yere gitmez: Güneş o kadar parlak ki onları göremeyiz. Güneş de bir yıldız, bize en yakını; diğer yıldızlar ise uzak güneşler. Akşam önce en parlak ışıklar görünür, bazen de ilki güneşin ışığıyla parlayan bir gezegendir. Güneşe asla bakmayın!\n"
                 "Noel gecesi birçok aile ilk yıldızı bekler, çünkü o Noel Yıldızını hatırlatır. Sonra nine yarının Noel olduğunu ve şarkıcıların geleceğini söylüyor. Noel nasıl kutlanır?\n\n"
                 "Yıldızlar, güneş ve Noel gecesi hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #yıldızlar")},
 'id': {'title': "⭐ BINTANG PERTAMA?! | Kucing Barsik | Episode 87",
        'desc': ("Ke mana bintang di siang hari? Kartun untuk anak\n\n"
                 "⭐ Bintang mana yang muncul pertama, dan di mana bintang sembunyi saat siang? Barsik menjanjikan tiga petunjuk, dan teman-teman menguji tiap tebakan dengan senter dan bola.\n\n"
                 "Bintang tidak pergi ke mana-mana: matahari begitu terang sehingga bintang tak kelihatan. Matahari juga bintang, yang paling dekat, sedangkan bintang lain adalah matahari yang jauh. Di malam hari cahaya paling terang muncul dulu, dan kadang yang pertama adalah planet yang bersinar karena cahaya matahari. Jangan pernah menatap matahari!\n"
                 "Di malam Natal banyak keluarga menunggu bintang pertama yang mengingatkan pada Bintang Natal. Lalu Nenek bilang besok Natal dan penyanyi Natal akan datang. Bagaimana Natal dirayakan?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang bintang, matahari, dan malam Natal.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
