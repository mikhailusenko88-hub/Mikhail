# Названия и описания серии 86 «Чьи следы на снегу?!» на 10 языках для YouTube (25.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «👣 ЧЬИ СЛЕДЫ НА СНЕГУ?! Кто скачет крестиками | Кот Барсик | Новая серия 86».
# Вид названия новый (решение 22.12): «👣 <ЗАГАДКА?!> | <бренд> | <эпизод 86>» без цепочки запросов; бренд и «эпизод» — как в yt85.py.
# Словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Загадка до « | » — на обложку одной строкой (≤ 31 знака).
# Первая строка описания — запрос про следы; tr и ja — сначала строка TR_CFG. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Последний вопрос — следующая серия (сочельник и первая звезда), как в конце tr86.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt86.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "👣 WHOSE TRACKS ARE IN THE SNOW?! | Barsik the Cat | Episode 86",
        'desc': ("Whose tracks are in the snow? A cartoon for kids\n\n"
                 "👣 Ron finds little crosses in the snow. Whose are they? Barsik promises three clues, and the friends test every guess: is it the cat, a puppy, a bunny or a little mouse?\n\n"
                 "Three toes point forward and one back, the tracks come in pairs, and by the last one there are marks of wings. It's Chirik the sparrow! Birds go hungry in winter, so the friends decide to make a bird feeder together with a grown-up. Grains and seeds without salt are good for birds, but salty bread and sweet cookies are not.\nThen Grandma calls: on Christmas Eve, supper starts with the first star. Which star shines first?\n\n"
                 "A kind educational cartoon for kids about animal tracks, birds and winter.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #birds #learningforkids")},
 'es': {'title': "👣 ¿DE QUIÉN SON ESAS HUELLAS?! | Barsik el Gato | Episodio 86",
        'desc': ("¿De quién son las huellas en la nieve? Dibujos animados para niños\n\n"
                 "👣 Ron encuentra crucecitas en la nieve. ¿De quién son? Barsik promete tres pistas y los amigos prueban cada idea: ¿es el gato, un perrito, un conejito o un ratoncito?\n\n"
                 "Tres deditos adelante y uno atrás, las huellas van en pares y junto a la última hay marcas de alas. ¡Es el gorrión Chirik! En invierno los pájaros pasan hambre, así que los amigos deciden poner un comedero con un adulto. Los cereales y semillas sin sal les hacen bien; el pan salado y las galletas dulces, no.\nLuego llama la abuela: en Nochebuena se cena con la primera estrella. ¿Qué estrella brilla primero?\n\n"
                 "Dibujos animados educativos para niños sobre las huellas de animales, los pájaros y el invierno.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #huellas #niños")},
 'pt': {'title': "👣 DE QUEM SÃO ESSAS PEGADAS?! | Barsik o Gato | Episódio 86",
        'desc': ("De quem são as pegadas na neve? Desenho animado infantil\n\n"
                 "👣 O Ron acha cruzinhas na neve. De quem são? O Barsik promete três pistas, e os amigos testam cada palpite: será o gato, um cachorrinho, um coelhinho ou um ratinho?\n\n"
                 "Três dedinhos pra frente e um pra trás, as pegadas vêm em pares e ao lado da última há marcas de asas. É o pardal Chirik! No inverno os passarinhos passam fome, então os amigos decidem fazer um comedouro junto com um adulto. Grãos e sementes sem sal fazem bem; pão salgado e biscoito doce, não.\nDepois a vovó liga: na véspera de Natal se janta quando surge a primeira estrela. Qual estrela surge primeiro?\n\n"
                 "Um desenho educativo para crianças sobre pegadas de animais, passarinhos e o inverno.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #pegadas")},
 'hi': {'title': "👣 बर्फ़ पर किसके निशान?! | बिल्ली बार्सिक | एपिसोड 86",
        'desc': ("बर्फ़ पर किसके निशान हैं? बच्चों का कार्टून\n\n"
                 "👣 रॉन को बर्फ़ पर छोटे क्रॉस दिखते हैं। ये किसके हैं? बार्सिक तीन सुराग़ों का वादा करता है, और दोस्त हर अंदाज़ा जाँचते हैं: बिल्ली, पिल्ला, ख़रगोश या नन्हा चूहा?\n\n"
                 "तीन उँगलियाँ आगे और एक पीछे, निशान जोड़ी में हैं, और आख़िरी निशान के पास पंखों की लकीरें। ये गौरैया चिरिक है! सर्दी में चिड़ियाँ भूखी रहती हैं, इसलिए दोस्त बड़ों के साथ दाना-घर बनाने की सोचते हैं। बिना नमक के दाने और बीज अच्छे हैं, पर नमकीन रोटी और मीठे बिस्कुट नहीं।\nफिर दादी का फ़ोन आता है: क्रिसमस की पूर्व संध्या पर पहला तारा दिखने पर खाना खाते हैं। पहले कौन सा तारा चमकता है?\n\n"
                 "जानवरों के निशान, चिड़ियों और सर्दी के बारे में बच्चों का प्यारा सीखने वाला कार्टून।\n\n"
                 "🐱 बिल्ली बार्सिक — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #चिड़िया")},
 'de': {'title': "👣 WESSEN SPUREN IM SCHNEE?! | Barsik der Kater | Folge 86",
        'desc': ("Wessen Spuren sind das im Schnee? Zeichentrick für Kinder\n\n"
                 "👣 Ron findet kleine Kreuzchen im Schnee. Von wem sind sie? Barsik verspricht drei Hinweise, und die Freunde prüfen jede Idee: War es der Kater, ein Welpe, ein Häschen oder eine kleine Maus?\n\n"
                 "Drei Zehen nach vorn und eine nach hinten, die Spuren kommen paarweise, und neben der letzten sind Flügelabdrücke. Es ist Chirik, der Spatz! Im Winter haben Vögel Hunger, darum wollen die Freunde zusammen mit Erwachsenen ein Futterhaus bauen. Körner und Samen ohne Salz sind gut, salziges Brot und süße Kekse nicht.\nDann ruft die Oma an: An Heiligabend isst man beim ersten Stern. Welcher Stern leuchtet zuerst?\n\n"
                 "Ein lieber, lehrreicher Zeichentrick für Kinder über Tierspuren, Vögel und den Winter.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #vögel")},
 'fr': {'title': "👣 À QUI SONT CES TRACES ?! | Barsik le Chat | Épisode 86",
        'desc': ("À qui sont les traces dans la neige ? Dessin animé pour enfants\n\n"
                 "👣 Ron trouve des petites croix dans la neige. À qui sont-elles ? Barsik promet trois indices, et les amis testent chaque idée : le chat, un chiot, un lapereau ou une petite souris ?\n\n"
                 "Trois doigts devant et un derrière, les traces vont par deux, et près de la dernière il y a des marques d'ailes. C'est Chirik, le moineau ! L'hiver, les oiseaux ont faim : les amis décident de fabriquer une mangeoire avec un adulte. Les graines et céréales sans sel leur conviennent, mais pas le pain salé ni les biscuits sucrés.\nPuis mamie appelle : au réveillon, on dîne à la première étoile. Quelle étoile brille en premier ?\n\n"
                 "Un dessin animé éducatif tout doux pour enfants sur les traces d'animaux, les oiseaux et l'hiver.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #oiseaux")},
 'ar': {'title': "👣 آثار من على الثلج؟! | القط بارسيك | الحلقة 86",
        'desc': ("آثار من على الثلج؟ كرتون للأطفال\n\n"
                 "👣 يجد رون خطوطا متقاطعة صغيرة على الثلج. لمن هي؟ يعد بارسيك بثلاثة أدلة، ويختبر الأصدقاء كل فكرة: هل هو القط، أم جرو، أم أرنب، أم فأر صغير؟\n\n"
                 "ثلاث أصابع إلى الأمام وواحدة إلى الخلف، والآثار أزواج، وبجانب آخر أثر علامات أجنحة. إنه العصفور تشيريك! تجوع الطيور في الشتاء، فيقرر الأصدقاء صنع معلف مع الكبار. الحبوب والبذور بلا ملح تناسبها، أما الخبز المالح والبسكويت الحلو فلا.\nثم تتصل الجدة: في ليلة العيد يبدأ العشاء مع أول نجمة. فأي نجمة تظهر أولا؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن آثار الحيوانات والطيور والشتاء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #العصافير")},
 'ja': {'title': "👣 だれの あしあと？！ | ねこのバルシク | 第86話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "ゆきの、うえの、あしあとは、だれのかな？\n\n"
                 "👣 ロンが、ゆきの、うえに、ちいさな、ばってんを、みつけます。バルシクが、ヒントは、みっつ！と、いって、みんなで、かんがえを、ためします。ねこかな？こいぬかな？こうさぎかな？それとも、ねずみかな？\n\n"
                 "ゆびは、まえに、さんぼん、うしろに、いっぽん。あしあとは、ふたつずつ。さいごの、よこには、はねの、あと。スズメの、チリクです！ふゆは、とりさんが、おなかを、すかせるので、みんなは、おとなと、いっしょに、えさ台を、つくることにします。おしおのない、こくもつや、たねは、だいじょうぶ。でも、しょっぱいパンや、あまいクッキーは、だめです。\nそれから、おばあちゃんから、でんわ。クリスマスイブは、いちばんぼしが、でたら、ごはん。いちばんに、ひかる、ほしは、どれかな？\n\n"
                 "どうぶつの、あしあとや、とり、ふゆが、学べる、やさしい、知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #あしあと")},
 'tr': {'title': "👣 KARDAKİ İZLER KİMİN?! | Kedi Barsik | Bölüm 86",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Kardaki izler kimin?\n\n"
                 "👣 Ron karda minik çarpılar buluyor. Kimin bunlar? Barsik üç ipucu vadediyor ve arkadaşlar her tahmini deniyor: kedi mi, yavru köpek mi, tavşancık mı, yoksa minik fare mi?\n\n"
                 "Üç parmak öne, biri arkaya, izler çift çift ve sonuncunun yanında kanat izleri var. Bu serçe Chirik! Kışın kuşlar aç kalır, bu yüzden arkadaşlar büyüklerle birlikte bir yemlik yapmaya karar veriyor. Tuzsuz tahıl ve çekirdek kuşlara iyi gelir, tuzlu ekmek ve tatlı kurabiye ise gelmez.\nSonra ninesi arıyor: Noel gecesi yemek ilk yıldızla başlarmış. İlk hangi yıldız parlar?\n\n"
                 "Hayvan izleri, kuşlar ve kış hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kuşlar")},
 'id': {'title': "👣 JEJAK SIAPA DI SALJU?! | Kucing Barsik | Episode 86",
        'desc': ("Jejak siapa di salju? Kartun untuk anak\n\n"
                 "👣 Ron menemukan silang-silang kecil di salju. Jejak siapa itu? Barsik menjanjikan tiga petunjuk, dan teman-teman menguji tiap tebakan: apakah kucing, anak anjing, anak kelinci, atau tikus kecil?\n\n"
                 "Tiga jari ke depan dan satu ke belakang, jejaknya berpasangan, dan di samping yang terakhir ada bekas sayap. Itu Chirik si burung gereja! Di musim dingin burung kelaparan, jadi teman-teman memutuskan membuat tempat makan burung bersama orang dewasa. Butiran dan biji tanpa garam baik untuk burung, sedangkan roti asin dan biskuit manis tidak.\nLalu Nenek menelepon: di malam Natal makan dimulai saat bintang pertama muncul. Bintang mana yang muncul pertama?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang jejak hewan, burung, dan musim dingin.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
