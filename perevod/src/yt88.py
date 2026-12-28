# Названия и описания серии 88 «С Рождеством!» (7 января) на 10 языках для YouTube (28.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🎄 С РОЖДЕСТВОМ! Идём колядовать со звездой | Кот Барсик | Новая серия 88».
# Вид названия (как yt87.py): «🎄 <ПОЗДРАВЛЕНИЕ> | <бренд> | <эпизод 88>». Поздравление до « | » — на обложку одной строкой (≤ 31 знака).
# en, es, pt, de, fr, hi, ja — «С Рождеством!»; ar, tr, id — нейтральное праздничное (как решено для 73): Рождество только в описании.
# Первая строка описания — запрос про колядки (у ar, tr, id — про зимний праздник); tr и ja — сначала строка TR_CFG. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Последний вопрос — следующая серия («Почему снег скрипит?»), как в конце tr88.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt88.py печатает обе длины и длину поздравления).
YT = {
 'en': {'title': "🎄 MERRY CHRISTMAS! | Barsik the Cat | Episode 88",
        'desc': ("Christmas carols and a star: a cartoon for kids\n\n"
                 "🎄 Who are carolers, and how is Christmas celebrated? Barsik promises three clues. The friends make a star, write their own little song and go caroling to Topa's grandma.\n\n"
                 "Carolers visit neighbors with a star and songs and wish them well, and the hosts say thank you with treats. On Christmas Eve many families taste kutia, a sweet porridge of wheat or rice with honey, raisins and poppy seeds. On January 7 Christmas is celebrated in Georgia, Serbia, Belarus, Ethiopia and other countries.\n"
                 "Stay safe: go caroling only with grown-ups, never visit strangers alone, and let grown-ups serve hot food. Next time: why does snow crunch?\n\n"
                 "A kind educational cartoon for kids about Christmas, friendship and good wishes.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #christmas #learningforkids")},
 'es': {'title': "🎄 ¡FELIZ NAVIDAD! | Barsik el Gato | Episodio 88",
        'desc': ("Villancicos y una estrella: dibujos animados para niños\n\n"
                 "🎄 ¿Quién canta villancicos y cómo se celebra la Navidad? Barsik promete tres pistas. Los amigos hacen una estrella, inventan su canción y van a cantarle a la abuela de Topa.\n\n"
                 "Se va a casa de los vecinos con una estrella y canciones para desearles el bien, y ellos dan las gracias con dulces. En Nochebuena muchas familias prueban la kutia: un dulce de granos de trigo o arroz con miel, pasas y semillas de amapola. El 7 de enero celebran la Navidad en Georgia, Serbia, Bielorrusia, Etiopía y otros países.\n"
                 "Con cuidado: a cantar villancicos solo con adultos, nunca solos con desconocidos, y lo caliente lo sirven los adultos. La próxima: ¿por qué cruje la nieve?\n\n"
                 "Dibujos animados educativos para niños sobre la Navidad, la amistad y los buenos deseos.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #navidad #niños")},
 'pt': {'title': "🎄 FELIZ NATAL! | Barsik o Gato | Episódio 88",
        'desc': ("Cânticos de Natal e uma estrela: desenho animado infantil\n\n"
                 "🎄 Quem são os cantores de Natal, e como se comemora o Natal? O Barsik promete três pistas. Os amigos fazem uma estrela, inventam a própria música e vão cantar para a vovó do Topa.\n\n"
                 "Os cantores visitam os vizinhos com uma estrela e músicas para desejar o bem, e a família agradece com doces. Na véspera de Natal muitas famílias provam a kutia: um mingau doce de trigo ou arroz com mel, passas e papoula. Em 7 de janeiro o Natal é comemorado na Geórgia, na Sérvia, em Belarus, na Etiópia e em outros países.\n"
                 "Com segurança: cantar de porta em porta só com adultos, nunca ir sozinho a desconhecidos, e comida quente quem serve é adulto. No próximo: por que a neve range?\n\n"
                 "Um desenho educativo para crianças sobre o Natal, a amizade e os bons desejos.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #natal")},
 'hi': {'title': "🎄 मेरी क्रिसमस! | बिल्ली बार्सिक | एपिसोड 88",
        'desc': ("क्रिसमस के गीत और तारा: बच्चों का कार्टून\n\n"
                 "🎄 कैरल गाने वाले कौन होते हैं, और क्रिसमस कैसे मनाते हैं? बार्सिक तीन सुराग़ों का वादा करता है। दोस्त तारा बनाते हैं, अपना गाना रचते हैं और टोपा की दादी को सुनाने जाते हैं।\n\n"
                 "गाने वाले तारा और गीत लेकर पड़ोसियों के घर जाते हैं और शुभकामना देते हैं, और घरवाले मिठाई देकर शुक्रिया कहते हैं। क्रिसमस से पहले की शाम कई परिवार कुट्या चखते हैं: गेहूँ या चावल की मीठी खीर, जिसमें शहद, किशमिश और खसखस होते हैं। 7 जनवरी को जॉर्जिया, सर्बिया, बेलारूस, इथियोपिया और कुछ और देशों में क्रिसमस मनाया जाता है।\n"
                 "ध्यान रखना: गीत सुनाने सिर्फ़ बड़ों के साथ जाओ, अनजान घरों में अकेले नहीं, और गरम खाना बड़े ही परोसें। अगली बार: बर्फ़ चरचराती क्यों है?\n\n"
                 "क्रिसमस, दोस्ती और शुभकामनाओं के बारे में बच्चों का प्यारा सीखने वाला कार्टून।\n\n"
                 "🐱 बिल्ली बार्सिक — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #क्रिसमस")},
 'de': {'title': "🎄 FROHE WEIHNACHTEN! | Barsik der Kater | Folge 88",
        'desc': ("Sternsinger und Weihnachtslieder: Zeichentrick für Kinder\n\n"
                 "🎄 Wer sind die Sternsinger, und wie feiert man Weihnachten? Barsik verspricht drei Hinweise. Die Freunde basteln einen Stern, dichten ihr eigenes Lied und singen bei Topas Oma.\n\n"
                 "Die Sänger ziehen mit Stern und Liedern zu den Nachbarn und wünschen Gutes, und die Gastgeber danken mit Leckereien. An Heiligabend kosten viele Familien Kutja: einen süßen Brei aus Weizen oder Reis mit Honig, Rosinen und Mohn. Am 7. Januar feiert man Weihnachten in Georgien, Serbien, Belarus, Äthiopien und weiteren Ländern.\n"
                 "Sicher unterwegs: nur mit Erwachsenen singen gehen, nie allein zu Fremden, und Heißes servieren die Großen. Nächstes Mal: Warum knirscht Schnee?\n\n"
                 "Ein lieber, lehrreicher Zeichentrick für Kinder über Weihnachten, Freundschaft und gute Wünsche.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #weihnachten")},
 'fr': {'title': "🎄 JOYEUX NOËL ! | Barsik le Chat | Épisode 88",
        'desc': ("Chants de Noël et étoile : dessin animé pour enfants\n\n"
                 "🎄 Qui sont les chanteurs de Noël, et comment fête-t-on Noël ? Barsik promet trois indices. Les amis fabriquent une étoile, inventent leur chanson et vont chanter chez la mamie de Topa.\n\n"
                 "Les chanteurs vont chez les voisins avec une étoile et des chansons pour leur souhaiter du bonheur, et les hôtes remercient avec des friandises. Au réveillon, beaucoup de familles goûtent la koutia : une bouillie sucrée de blé ou de riz avec du miel, des raisins secs et du pavot. Le 7 janvier, on fête Noël en Géorgie, en Serbie, en Biélorussie, en Éthiopie et ailleurs.\n"
                 "En sécurité : on va chanter seulement avec des adultes, jamais seul chez des inconnus, et ce sont les grands qui servent le chaud. La prochaine fois : pourquoi la neige crisse ?\n\n"
                 "Un dessin animé éducatif tout doux pour enfants sur Noël, l'amitié et les bons vœux.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #noël")},
 'ar': {'title': "🎄 عيد سعيد! | القط بارسيك | الحلقة 88",
        'desc': ("أغاني العيد ونجمة: كرتون للأطفال\n\n"
                 "🎄 من هم المنشدون، وكيف يحتفل الناس بالعيد في الشتاء؟ يعد بارسيك بثلاثة أدلة. يصنع الأصدقاء نجمة، ويؤلفون أغنيتهم، ثم يغنون لجدة توبا.\n\n"
                 "يزور المنشدون الجيران بنجمة وأغان ويتمنون لهم الخير، فيشكرهم أهل البيت بالحلوى. وفي ليلة عيد الميلاد تذوق أسر كثيرة الكوتيا: حبوب قمح أو أرز حلوة بالعسل والزبيب وبذور الخشخاش. وفي 7 يناير يحتفل بعيد الميلاد في جورجيا وصربيا وبيلاروسيا وإثيوبيا وبلدان أخرى.\n"
                 "للسلامة: نذهب للغناء مع الكبار فقط، ولا نزور الغرباء وحدنا، والكبار هم من يقدمون الطعام الساخن. في المرة القادمة: لماذا يصر الثلج؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن أعياد الشتاء والصداقة والأمنيات الطيبة، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "🎄 メリークリスマス！ | ねこのバルシク | 第88話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "ほしを、もって、クリスマスのうた\n\n"
                 "🎄 うたを、とどける、ひとって、だれ？クリスマスは、どうやって、おいわいするの？バルシクが、ヒントは、みっつ！と、いいます。みんなで、ほしを、つくって、じぶんたちの、うたを、かんがえて、トパの、おばあちゃんに、とどけます。\n\n"
                 "ほしと、うたを、もって、おとなりさんを、たずね、しあわせを、ねがいます。おうちの、ひとは、おかしで、ありがとう。クリスマスイブには、クチャを、たべる、かぞくも。こむぎや、おこめの、あまい、おかゆで、はちみつ、ほしぶどう、けしのみが、はいっています。1月7日は、ジョージア、セルビア、ベラルーシ、エチオピアなどで、クリスマスです。\n"
                 "おやくそく：うたいに、いくのは、おとなと、いっしょに。しらない、おうちに、ひとりで、いかない。あついものは、おとなに、よそってもらおう。つぎは、どうして、ゆきは、なるの？\n\n"
                 "クリスマスや、ともだち、やさしい、ねがいが、学べる、知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #クリスマス")},
 'tr': {'title': "🎄 MUTLU BAYRAMLAR! | Kedi Barsik | Bölüm 88",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Yıldız ve şarkılarla kış bayramı\n\n"
                 "🎄 Kapı kapı şarkı söyleyenler kim, bu bayram nasıl kutlanır? Barsik üç ipucu vadediyor. Arkadaşlar bir yıldız yapıyor, kendi şarkılarını uyduruyor ve Topanın ninesine söylemeye gidiyor.\n\n"
                 "Şarkıcılar yıldız ve şarkılarla komşulara gider, iyilik diler; ev sahipleri de ikramla teşekkür eder. Noel gecesi birçok aile kutya tadar: buğday ya da pirinçten, ballı, üzümlü, haşhaşlı tatlı bir lapa. 7 Ocakta Gürcistan, Sırbistan, Belarus, Etiyopya ve başka ülkelerde Noel kutlanır.\n"
                 "Güvenlik: şarkıya sadece büyüklerle gidilir, tanımadıklara yalnız gidilmez, sıcak yemeği büyükler verir. Sırada: Kar neden gıcırdar?\n\n"
                 "Kış bayramı, arkadaşlık ve güzel dilekler hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kışbayramı")},
 'id': {'title': "🎄 SELAMAT BERLIBUR! | Kucing Barsik | Episode 88",
        'desc': ("Lagu dan bintang di hari raya musim dingin: kartun untuk anak\n\n"
                 "🎄 Siapa yang berkeliling sambil bernyanyi, dan bagaimana hari raya ini dirayakan? Barsik menjanjikan tiga petunjuk. Teman-teman membuat bintang, mengarang lagu sendiri, lalu bernyanyi untuk Nenek Topa.\n\n"
                 "Para penyanyi mendatangi tetangga dengan bintang dan lagu untuk mendoakan yang baik, dan tuan rumah berterima kasih dengan jajanan. Di malam Natal banyak keluarga mencicipi kutia: bubur manis dari gandum atau beras dengan madu, kismis, dan biji poppy. Pada 7 Januari, Natal dirayakan di Georgia, Serbia, Belarus, Etiopia, dan negara lain.\n"
                 "Aman ya: pergi bernyanyi hanya bersama orang dewasa, jangan ke rumah orang asing sendirian, dan makanan panas disajikan orang dewasa. Berikutnya: kenapa salju berderit?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang hari raya, persahabatan, dan doa yang baik.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| поздравление', len(h), h, '| описание', len(v['desc']))
