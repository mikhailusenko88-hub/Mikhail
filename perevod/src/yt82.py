# Названия и описания серии 82 «С Новым годом! Как встречают Новый год в разных странах» на 10 языках для YouTube (21.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🎆 С НОВЫМ ГОДОМ! Как встречают Новый год в разных странах | Кот Барсик | Новая серия 82».
# Вид — как yt81.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Первая часть названия до « | » — на свиток обложки одной строкой (≤ 31 знака): HAPPY NEW YEAR! / ¡FELIZ AÑO NUEVO! / FELIZ ANO NOVO! / नया साल मुबारक! / FROHES NEUES JAHR! / BONNE ANNÉE ! / عام جديد سعيد! / あけまして おめでとう！ / MUTLU YILLAR! / SELAMAT TAHUN BARU!
# Дальше — бренд, запрос и номер, как в yt81.py. Первая строка описания — новогодний запрос; tr и ja — сначала строка lang_lib.js (TR_CFG). id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Последний вопрос — следующая серия («Почему Рождество два раза?»), как в конце tr82.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt82.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "🎆 HAPPY NEW YEAR! | Barsik the Cat | New Year Cartoon for Kids | Episode 82",
        'desc': ("New Year cartoon for kids\n\n"
                 "🎆 Ron runs in with grapes, trips and shouts: the grapes are okay! Barsik asks: how do people celebrate New Year in different countries? Ron is sure it's the same everywhere: a tree, tangerines and the clock chimes. Pik suggests checking!\n\n"
                 "Five stops, five New Year secrets. Spain: twelve grapes under the twelve strikes of the clock, one wish for each. Denmark: a jump into the New Year from a low step, with a friend nearby. Japan: a big bell rung a hundred and eight times and long soba noodles for a long, happy year. "
                 "Scotland: the first guest comes with a treat and kind words. Brazil: people wear white by the ocean, for peace and kindness. "
                 "Then the friends head home: a tree, Grandfather Frost, the Snow Maiden, the chimes, tangerines and fireworks from the window with Mom and Dad. The answer: New Year is different everywhere, but the kind wishes are the same! "
                 "Then a quiz game: who does what and where? "
                 "Good rules: party poppers and sparklers only with grown-ups, going out at night only with Mom or Dad, never going into the water at night, and chewing grapes slowly. "
                 "And one more riddle: why is there Christmas twice?\n\n"
                 "A kind New Year cartoon for kids about holidays and traditions around the world.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #newyear #learningforkids")},
 'es': {'title': "🎆 ¡FELIZ AÑO NUEVO! | Barsik el Gato | Dibujos animados para niños | Episodio 82",
        'desc': ("Dibujos animados de Año Nuevo para niños\n\n"
                 "🎆 Ron entra corriendo con uvas, se cae y grita: ¡las uvas están bien! Barsik pregunta: ¿cómo celebran el Año Nuevo en otros países? Ron cree que es igual en todos lados: arbolito, mandarinas y campanadas. ¡Pik propone comprobarlo!\n\n"
                 "Cinco paradas, cinco secretos de Año Nuevo. España: doce uvas con las doce campanadas del reloj, un deseo por cada una. Dinamarca: un salto al Año Nuevo desde un escalón bajito, con un amigo al lado. Japón: una campana grande que suena ciento ocho veces y fideos soba largos para un año largo y feliz. "
                 "Escocia: el primer invitado llega con algo rico y palabras cariñosas. Brasil: la gente se viste de blanco junto al océano, por la paz y la bondad. "
                 "Después, los amigos vuelven a casa: arbolito, Abuelo Frío, Niña de Nieve, campanadas, mandarinas y fuegos artificiales desde la ventana con mamá y papá. La respuesta: ¡el Año Nuevo es distinto en cada lugar, pero los buenos deseos son los mismos! "
                 "Luego, un juego de preguntas: ¿quién hace qué y dónde? "
                 "Buenas reglas: petardos y bengalas, solo con adultos; salir de noche, solo con mamá o papá; no entrar al agua de noche; y masticar bien las uvas. "
                 "Y otra adivinanza: ¿por qué hay dos Navidades?\n\n"
                 "Dibujos animados de Año Nuevo para niños sobre fiestas y costumbres del mundo.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #añonuevo #niños")},
 'pt': {'title': "🎆 FELIZ ANO NOVO! | Barsik o Gato | Desenho animado infantil | Episódio 82",
        'desc': ("Desenho animado de Ano Novo\n\n"
                 "🎆 O Ron entra correndo com uvas, cai e grita: as uvas estão inteiras! O Barsik pergunta: como comemoram o Ano Novo em outros países? O Ron acha que é igual em todo lugar: árvore, tangerinas e o relógio batendo. A Pik propõe conferir!\n\n"
                 "Cinco paradas, cinco segredos de Ano Novo. Espanha: doze uvas com as doze batidas do relógio, um pedido para cada uma. Dinamarca: um pulo para o Ano Novo de um degrauzinho baixo, com um amigo por perto. Japão: um sino grande tocado cento e oito vezes e macarrão soba comprido para um ano longo e feliz. "
                 "Escócia: o primeiro convidado chega com um agrado e palavras carinhosas. Brasil: as pessoas se vestem de branco à beira do oceano, pela paz e pela bondade. "
                 "Depois, os amigos voltam para casa: árvore, Vovô Gelo, Menina de Neve, badaladas, tangerinas e fogos pela janela com a mamãe e o papai. A resposta: o Ano Novo é diferente em cada lugar, mas os bons votos são os mesmos! "
                 "Em seguida, um jogo de perguntas: quem faz o quê e onde? "
                 "Boas regras: bombinhas e estrelinhas de fogo, só com adultos; sair à noite, só com a mamãe ou o papai; não entrar na água à noite; e mastigar bem as uvas. "
                 "E mais uma adivinha: por que o Natal é duas vezes?\n\n"
                 "Desenho de Ano Novo para crianças sobre festas e tradições pelo mundo.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #anonovo")},
 'hi': {'title': "🎆 नया साल मुबारक! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 82",
        'desc': ("नए साल का कार्टून बच्चों के लिए\n\n"
                 "🎆 रॉन अंगूर लेकर दौड़ता आता है, गिर पड़ता है और चिल्लाता है: अंगूर सही-सलामत हैं! बार्सिक पूछता है: अलग-अलग देशों में नया साल कैसे मनाते हैं? रॉन को लगता है हर जगह एक जैसा है: पेड़, संतरे और घड़ी की घंटियाँ। पिक कहती है, चलो जाँचें!\n\n"
                 "पाँच पड़ाव, नए साल के पाँच राज़। स्पेन: घड़ी की बारह घंटियों पर बारह अंगूर, हर अंगूर पर एक इच्छा। डेनमार्क: नीची सीढ़ी से नए साल में छलाँग, पास में दोस्त के साथ। जापान: बड़ा घंटा एक सौ आठ बार और लंबे सोबा नूडल्स, ताकि साल लंबा और ख़ुशहाल हो। "
                 "स्कॉटलैंड: पहला मेहमान मिठाई और प्यारे शब्द लेकर आता है। ब्राज़ील: लोग समुद्र किनारे सफ़ेद कपड़े पहनते हैं, शांति और भलाई के लिए। "
                 "फिर दोस्त घर लौटते हैं: पेड़, बर्फ़ दादा, बर्फ़ परी, घड़ी की घंटियाँ, संतरे और मम्मी-पापा के साथ खिड़की से आतिशबाज़ी। जवाब: नया साल हर जगह अलग है, पर शुभकामनाएँ एक जैसी हैं! "
                 "फिर सवालों का खेल: कौन क्या करता है और कहाँ? "
                 "अच्छी आदतें: पटाख़े और फुलझड़ियाँ सिर्फ़ बड़ों के साथ; रात को बाहर सिर्फ़ मम्मी या पापा के साथ; रात को पानी में नहीं जाते; और अंगूर अच्छी तरह चबाते हैं। "
                 "और एक पहेली: क्रिसमस दो बार क्यों?\n\n"
                 "दुनिया भर के त्योहारों और रीति-रिवाज़ों के बारे में बच्चों का प्यारा नए साल का कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #नयासाल")},
 'de': {'title': "🎆 FROHES NEUES JAHR! | Silvester mit Barsik | Zeichentrickfilme für Kinder | Folge 82",
        'desc': ("Silvester-Zeichentrick für Kinder\n\n"
                 "🎆 Ron rennt mit Trauben herein, fällt hin und ruft: Die Trauben sind heil! Barsik fragt: Wie feiert man Neujahr in anderen Ländern? Ron ist sicher, dass überall alles gleich ist: Baum, Mandarinen und Glockenschläge. Pik schlägt vor: Prüfen wir das!\n\n"
                 "Fünf Stationen, fünf Neujahrsgeheimnisse. Spanien: zwölf Trauben zu den zwölf Glockenschlägen, zu jedem ein Wunsch. Dänemark: ein Sprung ins neue Jahr von einer niedrigen Stufe, mit einem Freund daneben. Japan: eine große Glocke, die hundertachtmal läutet, und lange Soba-Nudeln für ein langes, glückliches Jahr. "
                 "Schottland: Der erste Gast kommt mit einer Leckerei und lieben Worten. Brasilien: Die Leute tragen Weiß am Ozean, für Frieden und Güte. "
                 "Dann geht es nach Hause: Baum, Väterchen Frost, Schneeflöckchen, Glockenschläge, Mandarinen und Feuerwerk vom Fenster aus mit Mama und Papa. Die Antwort: Neujahr ist überall anders, aber die guten Wünsche sind gleich! "
                 "Danach ein Quizspiel: Wer macht was und wo? "
                 "Gute Regeln: Knallbonbons und Wunderkerzen nur mit Erwachsenen; nachts rausgehen nur mit Mama oder Papa; nachts nicht ins Wasser; und Trauben gut kauen. "
                 "Und noch ein Rätsel: Warum gibt es Weihnachten zweimal?\n\n"
                 "Ein lieber Silvester-Zeichentrick für Kinder über Feste und Bräuche in aller Welt.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #silvester #neujahr")},
 'fr': {'title': "🎆 BONNE ANNÉE ! | Barsik le Chat | Dessin animé pour enfant | Épisode 82",
        'desc': ("Dessin animé du Nouvel An pour enfants\n\n"
                 "🎆 Ron arrive en courant avec des raisins, tombe et crie : les raisins n'ont rien ! Barsik demande : comment fête-t-on le Nouvel An dans d'autres pays ? Ron est sûr que c'est pareil partout : un sapin, des mandarines et l'horloge qui sonne. Pik propose de vérifier !\n\n"
                 "Cinq étapes, cinq secrets du Nouvel An. Espagne : douze raisins sur les douze coups de l'horloge, un vœu pour chacun. Danemark : un saut dans la nouvelle année depuis une petite marche, avec un ami à côté. Japon : une grande cloche qui sonne cent huit fois et de longues nouilles soba pour une année longue et heureuse. "
                 "Écosse : le premier invité arrive avec une gourmandise et de gentils mots. Brésil : on s'habille en blanc au bord de l'océan, pour la paix et la bonté. "
                 "Puis les amis rentrent : sapin, Grand-père Gel, Fille des neiges, coups de l'horloge, mandarines et feu d'artifice par la fenêtre avec maman et papa. La réponse : le Nouvel An est différent partout, mais les bons vœux sont les mêmes ! "
                 "Ensuite, un jeu de questions : qui fait quoi, et où ? "
                 "Les bonnes règles : pétards et cierges magiques, seulement avec les adultes ; la nuit, on sort seulement avec maman ou papa ; on n'entre pas dans l'eau la nuit ; et on mâche bien les raisins. "
                 "Et encore une devinette : pourquoi Noël deux fois ?\n\n"
                 "Un dessin animé du Nouvel An tout doux pour enfants sur les fêtes et les traditions du monde.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #nouvelan")},
 'ar': {'title': "🎆 عام جديد سعيد! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 82",
        'desc': ("كرتون رأس السنة للأطفال\n\n"
                 "🎆 يدخل رون راكضا ومعه العنب، فيقع ويصرخ: العنب سليم! ويسأل بارسيك: كيف يحتفلون برأس السنة في البلدان الأخرى؟ رون متأكد أنه نفس الشيء في كل مكان: شجرة ويوسفي ودقات الساعة. وتقترح بيك أن يتأكدوا!\n\n"
                 "خمس محطات وخمسة أسرار. إسبانيا: اثنتا عشرة حبة عنب مع دقات الساعة، وأمنية مع كل حبة. الدنمارك: قفزة إلى العام الجديد من درجة منخفضة وصديق بجانبك. اليابان: جرس كبير يدق مئة وثماني مرات ومعكرونة سوبا الطويلة لعام طويل وسعيد. "
                 "اسكتلندا: الضيف الأول يأتي ومعه حلوى وكلمات طيبة. البرازيل: يلبس الناس الأبيض عند المحيط للسلام والخير. "
                 "ثم يعود الأصدقاء إلى البيت: الشجرة والجد صقيع وفتاة الثلج ودقات الساعة واليوسفي والألعاب النارية من النافذة مع ماما وبابا. والجواب: رأس السنة مختلف في كل مكان، لكن تمنيات الخير واحدة! "
                 "ثم لعبة أسئلة: من يفعل ماذا وأين؟ "
                 "عادات جميلة: المفرقعات مع الكبار فقط، ولا نخرج ليلا إلا مع ماما أو بابا، ولا ندخل الماء ليلا، ونمضغ العنب جيدا. "
                 "ولغز جديد: لماذا عيد الميلاد مرتان؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الأعياد والعادات حول العالم، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #رأس_السنة")},
 'ja': {'title': "🎆 あけまして おめでとう！ | ねこのバルシク | 子供向けアニメ | 第82話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "お正月の子供向けアニメ\n\n"
                 "🎆 ロンが、ぶどうを、もって、はしってきて、ころんで、さけびます。ぶどうは、ぶじ！バルシクが、きいたよ。いろんな、くにでは、お正月を、どうやって、おいわいするの？ロンは、どこでも、おなじって、おもってる。もみの木と、みかんと、とけいの、かね。ピクが、たしかめようって！"
                 "いつつの、たびで、いつつの、ひみつ。スペインは、とけいの、かねに、あわせて、ぶどうを、じゅうにこ、ひとつぶごとに、ねがいごと。デンマークは、ひくい、だんから、あたらしい、としへ、ジャンプ、ともだちと、いっしょに。にほんは、おおきな、かねを、ひゃくはち、かい、それから、ながい、おそば、ながくて、しあわせな、としに、なるように。"
                 "スコットランドは、おかしを、もった、さいしょの、おきゃくさん。ブラジルは、しろい、ふくで、うみの、ほとりへ、へいわと、やさしさを、いのって。"
                 "おうちに、かえったら、もみの木、マロースじいさん、ゆきむすめ、とけいの、かね、みかん、まどから、はなび、ママと、パパと、いっしょに。こたえは、お正月は、ところに、よって、ちがうけど、やさしい、ねがいごとは、おなじ！"
                 "そのあとは、クイズゲーム。どこで、なにを、するかな？"
                 "やくそく：クラッカーと、はなびは、おとなと、いっしょに。よるの、おさんぽは、パパか、ママと。よるは、うみに、はいらない。ぶどうは、よく、かんで。"
                 "もうひとつ、なぞなぞ。どうして、クリスマスは、にかい？\n\n"
                 "せかいの、おまつりと、ならわしが、学べる、やさしい、知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #お正月")},
 'tr': {'title': "🎆 MUTLU YILLAR! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 82",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Çocuklar için yılbaşı çizgi filmi\n\n"
                 "🎆 Ron üzümle koşarak giriyor, düşüyor ve bağırıyor: üzümler sağlam! Barsik soruyor: başka ülkelerde yılbaşı nasıl kutlanır? Ron her yerde aynı olduğundan emin: ağaç, mandalina ve saat çanı. Pik kontrol etmeyi öneriyor!\n\n"
                 "Beş durak, beş yılbaşı sırrı. İspanya: saatin on iki vuruşunda on iki üzüm, her üzümde bir dilek. Danimarka: alçak basamaktan yeni yıla sıçrayış, yanında bir arkadaşla. Japonya: yüz sekiz kez çalan büyük bir çan ve uzun, mutlu bir yıl için upuzun soba eriştesi. "
                 "İskoçya: ilk misafir ikramla ve güzel sözlerle gelir. Brezilya: insanlar barış ve iyilik için okyanus kıyısında beyaz giyer. "
                 "Sonra arkadaşlar eve dönüyor: ağaç, Ayaz Ata, Kar Kızı, saat çanı, mandalina ve annesiyle babasıyla pencereden havai fişek. Cevap: yılbaşı her yerde farklı, ama iyi dilekler aynı! "
                 "Sonra bir soru oyunu: kim nerede ne yapar? "
                 "Güzel kurallar: konfeti ve maytap sadece büyüklerle; gece dışarı sadece anneyle ya da babayla; geceleri suya girilmez; üzümü iyi çiğneriz. "
                 "Bir bilmece daha: Noel neden iki kez?\n\n"
                 "Dünyadaki bayramlar ve gelenekler hakkında sevimli, eğitici bir yılbaşı çizgi filmi.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #yılbaşı")},
 'id': {'title': "🎆 SELAMAT TAHUN BARU! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 82",
        'desc': ("Kartun Tahun Baru untuk anak\n\n"
                 "🎆 Ron berlari masuk membawa anggur, jatuh, dan berteriak: anggurnya utuh! Barsik bertanya: bagaimana Tahun Baru dirayakan di negara lain? Ron yakin di mana-mana sama: pohon, jeruk mandarin, dan lonceng jam. Pik mengajak membuktikannya!\n\n"
                 "Lima pemberhentian, lima rahasia Tahun Baru. Spanyol: dua belas anggur saat jam berdentang dua belas kali, satu harapan untuk tiap anggur. Denmark: melompat ke Tahun Baru dari undakan rendah, ditemani teman. Jepang: lonceng besar dibunyikan seratus delapan kali dan mi soba panjang untuk tahun yang panjang dan bahagia. "
                 "Skotlandia: tamu pertama datang membawa suguhan dan kata-kata hangat. Brasil: orang berpakaian putih di tepi laut, untuk damai dan kebaikan. "
                 "Lalu teman-teman pulang: pohon, Kakek Salju, Gadis Salju, lonceng jam, jeruk mandarin, dan kembang api dari jendela bersama ayah dan ibu. Jawabannya: Tahun Baru berbeda di tiap tempat, tapi harapan baiknya sama! "
                 "Setelah itu ada permainan tebak-tebakan: siapa melakukan apa dan di mana? "
                 "Kebiasaan baik: petasan dan kembang api hanya bersama orang dewasa; keluar malam hanya bersama ayah atau ibu; malam hari tidak masuk air; anggur dikunyah baik-baik. "
                 "Dan satu teka-teki lagi: kenapa Natal dua kali?\n\n"
                 "Kartun edukasi Tahun Baru yang ramah untuk anak-anak tentang perayaan dan tradisi di seluruh dunia.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
