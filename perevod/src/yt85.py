# Названия и описания серии 85 «Почему часы тикают?!» на 10 языках для YouTube (24.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «⏰ ЧАСЫ ТИКАЮТ?! Кто живёт внутри часов | Кот Барсик | Новая серия 85».
# Вид названия новый (решение 22.12): «⏰ <ЗАГАДКА?!> | <бренд> | <эпизод 85>» без цепочки запросов; бренд и «эпизод» — как в yt84.py.
# Словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Загадка до « | » — на обложку одной строкой (≤ 31 знака).
# Первая строка описания — запрос про часы; tr и ja — сначала строка TR_CFG. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Последний вопрос — следующая серия («Чьи это следы на снегу?»), как в конце tr85.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt85.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "⏰ CLOCKS TICK?! | Barsik the Cat | Episode 85",
        'desc': ("Why do clocks tick? A cartoon for kids\n\n"
                 "⏰ Ron finds a clock that goes tick-tock. Who is ticking inside? Barsik promises three clues, and the friends test every guess: maybe a tiny ticker lives there, or maybe it's a little woodpecker?\n\n"
                 "It turns out nobody lives inside. There are little wheels with teeth. A pendulum or a spring swings back and forth and lets the wheel move one tooth at a time: tick! "
                 "That is how clocks count the seconds, and sixty seconds make a minute. "
                 "And we only open a clock together with a grown-up.\n"
                 "Then little tracks appear in the snow: whose are they?\n\n"
                 "A kind educational cartoon for kids about clocks, time and counting to ten.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #clocks #learningforkids")},
 'es': {'title': "⏰ ¿LOS RELOJES HACEN TICTAC?! | Barsik el Gato | Episodio 85",
        'desc': ("¿Por qué los relojes hacen tictac? Dibujos animados para niños\n\n"
                 "⏰ Ron encuentra un reloj que hace tictac. ¿Quién suena ahí adentro? Barsik promete tres pistas y los amigos prueban cada idea: ¿vive ahí un mini tictaquero o un pajarito carpintero?\n\n"
                 "Resulta que adentro no vive nadie. Hay rueditas con dientes. Un péndulo o un resorte va y viene y deja que la rueda avance un diente cada vez: ¡tic! "
                 "Así los relojes cuentan los segundos, y sesenta segundos son un minuto. "
                 "Y el reloj solo se abre con un adulto.\n"
                 "Luego aparecen huellitas en la nieve: ¿de quién son?\n\n"
                 "Dibujos animados educativos para niños sobre los relojes, el tiempo y contar hasta diez.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #reloj #niños")},
 'pt': {'title': "⏰ O RELÓGIO FAZ TIQUE-TAQUE?! | Barsik o Gato | Episódio 85",
        'desc': ("Por que o relógio faz tique-taque? Desenho animado infantil\n\n"
                 "⏰ O Ron acha um relógio que faz tique-taque. Quem faz esse som lá dentro? O Barsik promete três pistas, e os amigos testam cada palpite: será que mora ali um tiquezinho ou um pica-pauzinho?\n\n"
                 "Acontece que ninguém mora lá dentro. São rodinhas com dentes. Um pêndulo ou uma mola vai e vem e deixa a rodinha andar um dente de cada vez: tique! "
                 "É assim que o relógio conta os segundos, e sessenta segundos são um minuto. "
                 "E relógio a gente só abre junto com um adulto.\n"
                 "Depois aparecem pegadinhas na neve: de quem são?\n\n"
                 "Um desenho educativo para crianças sobre o relógio, o tempo e contar até dez.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #relogio")},
 'hi': {'title': "⏰ घड़ी टिक-टिक करती है?! | बिल्ली बार्सिक | एपिसोड 85",
        'desc': ("घड़ी टिक-टिक क्यों करती है? बच्चों का कार्टून\n\n"
                 "⏰ रॉन को टिक-टिक करती घड़ी मिलती है। अंदर कौन है? बार्सिक तीन सुराग़ों का वादा करता है, और दोस्त हर अंदाज़ा जाँचते हैं: क्या वहाँ नन्हा टिकटिकिया रहता है, या छोटा कठफोड़वा?\n\n"
                 "पता चलता है कि अंदर कोई नहीं रहता। वहाँ दाँतों वाले छोटे पहिए हैं। पेंडुलम या स्प्रिंग आगे-पीछे झूलती है और पहिए को एक-एक दाँत चलने देती है: टिक! "
                 "ऐसे घड़ी सेकंड गिनती है, और साठ सेकंड का एक मिनट होता है। "
                 "और घड़ी सिर्फ़ बड़ों के साथ खोलते हैं।\n"
                 "फिर बर्फ़ पर छोटे निशान दिखते हैं: ये किसके हैं?\n\n"
                 "घड़ी, समय और दस तक गिनती के बारे में बच्चों का प्यारा सीखने वाला कार्टून।\n\n"
                 "🐱 बिल्ली बार्सिक — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #घड़ी")},
 'de': {'title': "⏰ UHREN TICKEN?! | Barsik der Kater | Folge 85",
        'desc': ("Warum ticken Uhren? Zeichentrick für Kinder\n\n"
                 "⏰ Ron findet eine Uhr, die tick-tack macht. Wer tickt da drin? Barsik verspricht drei Hinweise, und die Freunde prüfen jede Idee: Wohnt dort ein kleiner Ticker oder vielleicht ein kleiner Specht?\n\n"
                 "Es zeigt sich: Niemand wohnt in der Uhr. Da sind Rädchen mit Zähnchen. Ein Pendel oder eine Feder schwingt hin und her und lässt das Rad Zahn für Zahn weiter: tick! "
                 "So zählt die Uhr die Sekunden, und sechzig Sekunden sind eine Minute. "
                 "Und eine Uhr öffnet man nur zusammen mit Erwachsenen.\n"
                 "Dann tauchen kleine Spuren im Schnee auf: Von wem sind sie?\n\n"
                 "Ein lieber, lehrreicher Zeichentrick für Kinder über Uhren, Zeit und das Zählen bis zehn.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #uhr")},
 'fr': {'title': "⏰ L'HORLOGE FAIT TIC-TAC ?! | Barsik le Chat | Épisode 85",
        'desc': ("Pourquoi les horloges font tic-tac ? Dessin animé pour enfants\n\n"
                 "⏰ Ron trouve une horloge qui fait tic-tac. Qui fait ce bruit dedans ? Barsik promet trois indices, et les amis testent chaque idée : un petit tictaqueur vit-il là, ou bien un petit pivert ?\n\n"
                 "On découvre que personne n'habite dedans. Il y a des petites roues dentées. Un balancier ou un ressort va et vient, et laisse la roue avancer d'une dent à la fois : tic ! "
                 "C'est ainsi que l'horloge compte les secondes, et soixante secondes font une minute. "
                 "Et on n'ouvre une horloge qu'avec un adulte.\n"
                 "Puis de petites traces apparaissent dans la neige : à qui sont-elles ?\n\n"
                 "Un dessin animé éducatif tout doux pour enfants sur l'horloge, le temps et compter jusqu'à dix.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #horloge")},
 'ar': {'title': "⏰ الساعة تدق؟! | القط بارسيك | الحلقة 85",
        'desc': ("لماذا تدق الساعة؟ كرتون للأطفال\n\n"
                 "⏰ يجد رون ساعة تدق: تك تك. من يدق بداخلها؟ يعد بارسيك بثلاثة أدلة، ويختبر الأصدقاء كل فكرة: هل يعيش هناك دقاق صغير، أم نقار خشب صغير؟\n\n"
                 "يتبين أن لا أحد يعيش بداخلها. فيها تروس صغيرة بأسنان. والبندول أو الزنبرك يتأرجح ويترك الترس يتقدم سنا واحدة كل مرة: تك! "
                 "هكذا تعد الساعة الثواني، وستون ثانية تساوي دقيقة. "
                 "ولا نفتح الساعة إلا مع الكبار.\n"
                 "ثم تظهر آثار صغيرة على الثلج: لمن هي؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الساعة والوقت والعد حتى عشرة، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الساعة")},
 'ja': {'title': "⏰ とけいは チクタク？！ | ねこのバルシク | 第85話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "とけいは、どうして、チクタクいうの？\n\n"
                 "⏰ ロンが、チクタクなる、とけいを、みつけます。なかで、だれが、チクタク？バルシクが、ヒントは、みっつ！と、いって、みんなで、かんがえを、ためします。ちいさな、チクタクやさんが、いるのかな？それとも、キツツキかな？\n\n"
                 "とけいの、なかには、だれも、いません。ギザギザの、はぐるまが、あります。ふりこや、ぜんまいが、いったり、きたりして、はぐるまを、ひとつずつ、すすめます。チク！"
                 "こうして、とけいは、びょうを、かぞえます。ろくじゅうびょうで、いっぷんです。"
                 "とけいを、あけるのは、おとなと、いっしょにね。\n"
                 "それから、ゆきの、うえに、ちいさな、あしあと。だれの、あしあとかな？\n\n"
                 "とけいや、じかん、じゅうまでの、かずが、学べる、やさしい、知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #とけい")},
 'tr': {'title': "⏰ SAATLER TİK TAK EDER Mİ?! | Kedi Barsik | Bölüm 85",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Saatler neden tik tak eder?\n\n"
                 "⏰ Ron tik tak eden bir saat buluyor. İçinde kim tık tık yapıyor? Barsik üç ipucu vadediyor ve arkadaşlar her tahmini deniyor: orada minik bir tıkırdakçı mı yaşıyor, yoksa küçük bir ağaçkakan mı?\n\n"
                 "Meğer içinde kimse yaşamıyormuş. Küçük dişli çarklar var. Sarkaç ya da yay gidip gelir ve çarkın her seferinde bir diş ilerlemesine izin verir: tik! "
                 "Saat saniyeleri böyle sayar, altmış saniye de bir dakika eder. "
                 "Saati yalnız bir büyükle birlikte açarız.\n"
                 "Sonra karda minik izler beliriyor: kimin bu izler?\n\n"
                 "Saat, zaman ve ona kadar saymak hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #saat")},
 'id': {'title': "⏰ JAM BERDETAK TIK-TOK?! | Kucing Barsik | Episode 85",
        'desc': ("Kenapa jam berdetak? Kartun untuk anak\n\n"
                 "⏰ Ron menemukan jam yang berbunyi tik-tok. Siapa yang berdetak di dalamnya? Barsik menjanjikan tiga petunjuk, dan teman-teman menguji tiap tebakan: apakah ada si kecil tukang detak di situ, atau burung pelatuk kecil?\n\n"
                 "Ternyata tak ada yang tinggal di dalamnya. Isinya roda kecil bergigi. Bandul atau per bergerak bolak-balik dan membiarkan roda maju segigi demi segigi: tik! "
                 "Begitulah jam menghitung detik, dan enam puluh detik itu semenit. "
                 "Jam hanya boleh dibongkar bersama orang dewasa.\n"
                 "Lalu muncul jejak kecil di salju: jejak siapa itu?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang jam, waktu, dan berhitung sampai sepuluh.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
