# Названия и описания серии 84 «Почему коты любят коробки?!» на 10 языках для YouTube (23.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «📦 КОТ ЛЮБИТ КОРОБКИ?! Тепло, тихо и засада | Кот Барсик | Новая серия 84».
# Вид названия новый (решение 22.12): «📦 <ЗАГАДКА?!> | <бренд> | <эпизод 84>» без цепочки запросов; бренд и «эпизод» — из TR_CFG в lang_lib.js (hi — «बिल्ली बार्सिक»).
# Словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Загадка до « | » — на обложку одной строкой (≤ 31 знака).
# Первая строка описания — запрос про кота и коробку; tr и ja — сначала строка TR_CFG. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Последний вопрос — следующая серия («Кто тикает в часах?»), как в конце tr84.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt84.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "📦 CATS LOVE BOXES?! | Barsik the Cat | Episode 84",
        'desc': ("Why do cats love boxes? A cartoon for kids\n\n"
                 "📦 Barsik has a big box, and Ron comes looking for him right beside it. Why do cats love boxes? Pik promises three clues, and the friends test every guess: maybe Barsik hides sausages there, maybe it's a magic box that makes a cat invisible, or maybe cats only sleep in boxes?\n\n"
                 "It turns out a box is warm, because cardboard keeps the warmth. It's calm and safe, with walls close by. And it's a great ambush for playing: you sit quietly and then pounce! "
                 "And if a friend is sitting in a box, we don't close the lid. "
                 "In the evening someone goes tick-tock: who's ticking in the clock?\n\n"
                 "A kind educational cartoon for kids about cats, warmth and a quiet place of your own.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #cats #learningforkids")},
 'es': {'title': "📦 ¿LOS GATOS AMAN LAS CAJAS?! | Barsik el Gato | Episodio 84",
        'desc': ("¿Por qué los gatos aman las cajas? Dibujos animados para niños\n\n"
                 "📦 Barsik tiene una caja grande, y Ron lo busca justo al lado. ¿Por qué a los gatos les encantan las cajas? Pik promete tres pistas y los amigos prueban cada idea: ¿Barsik esconde salchichas ahí, es una caja mágica que vuelve invisible al gato o los gatos en la caja solo duermen?\n\n"
                 "Resulta que en la caja hay calorcito, porque el cartón guarda el calor. Hay calma y seguridad, con las paredes cerca. Y es un gran escondite para jugar: ¡esperas calladito y luego saltas! "
                 "Y si un amigo está en la caja, no cerramos la tapa. "
                 "Por la noche algo hace tictac: ¿quién hace tictac en el reloj?\n\n"
                 "Dibujos animados educativos para niños sobre gatos, el calor y un rincón tranquilo propio.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #gatos #niños")},
 'pt': {'title': "📦 GATOS AMAM CAIXAS?! | Barsik o Gato | Episódio 84",
        'desc': ("Por que os gatos amam caixas? Desenho animado infantil\n\n"
                 "📦 O Barsik tem uma caixa grande, e o Ron procura por ele bem ao lado dela. Por que os gatos amam caixas? A Pik promete três pistas, e os amigos testam cada palpite: o Barsik esconde salsichas ali, é uma caixa mágica que deixa o gato invisível ou os gatos só dormem na caixa?\n\n"
                 "Acontece que a caixa é quentinha, porque o papelão guarda o calor. É calma e segura, com as paredes por perto. E é uma ótima tocaia para brincar: espera quietinho e depois pula! "
                 "E se um amigo está na caixa, a gente não fecha a tampa. "
                 "À noite alguma coisa faz tique-taque: quem faz tique-taque no relógio?\n\n"
                 "Um desenho educativo para crianças sobre gatos, calor e um cantinho calmo só seu.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #gatos")},
 'hi': {'title': "📦 बिल्ली को डिब्बा पसंद?! | बिल्ली बार्सिक | एपिसोड 84",
        'desc': ("बिल्लियों को डिब्बे क्यों पसंद हैं? बच्चों का कार्टून\n\n"
                 "📦 बार्सिक के पास एक बड़ा डिब्बा है, और रॉन उसे उसी के पास ढूँढता है। बिल्लियों को डिब्बे क्यों पसंद हैं? पिक तीन सुराग़ों का वादा करती है, और दोस्त हर अंदाज़ा जाँचते हैं: क्या बार्सिक वहाँ सॉसेज छुपाता है, क्या ये जादुई डिब्बा है जिसमें बिल्ली ग़ायब हो जाती है, या बिल्लियाँ डिब्बे में बस सोती हैं?\n\n"
                 "पता चलता है कि डिब्बे में गर्मी रहती है, क्योंकि गत्ता गर्मी सँभालता है। वहाँ शांति और सुरक्षा है, दीवारें पास जो हैं। और खेल के लिए बढ़िया घात भी: चुपचाप इंतज़ार करो, फिर कूदो! "
                 "और अगर दोस्त डिब्बे में बैठा हो, तो ढक्कन बंद नहीं करते। "
                 "शाम को कुछ टिक-टिक करता है: घड़ी में टिक-टिक कौन करता है?\n\n"
                 "बिल्लियों, गर्मी और अपनी शांत जगह के बारे में बच्चों का प्यारा सीखने वाला कार्टून।\n\n"
                 "🐱 बिल्ली बार्सिक — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #बिल्ली")},
 'de': {'title': "📦 KATZEN LIEBEN KARTONS?! | Barsik der Kater | Folge 84",
        'desc': ("Warum lieben Katzen Kartons? Zeichentrick für Kinder\n\n"
                 "📦 Barsik hat einen großen Karton, und genau daneben sucht Ron nach ihm. Warum lieben Katzen Kartons? Pik verspricht drei Hinweise, und die Freunde prüfen jede Idee: Versteckt Barsik dort Würstchen, ist es ein Zauberkarton, der den Kater unsichtbar macht, oder schlafen Katzen im Karton nur?\n\n"
                 "Es zeigt sich: Im Karton ist es warm, denn Pappe hält die Wärme. Es ist ruhig und sicher, mit Wänden ganz nah. Und man kann darin prima lauern: still warten und dann springen! "
                 "Und wenn ein Freund im Karton sitzt, bleibt der Deckel offen. "
                 "Am Abend macht etwas tick-tack: Wer tickt in der Uhr?\n\n"
                 "Ein lieber, lehrreicher Zeichentrick für Kinder über Katzen, Wärme und ein eigenes stilles Plätzchen.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #katzen")},
 'fr': {'title': "📦 LES CHATS AIMENT LES CARTONS ?! | Barsik le Chat | Épisode 84",
        'desc': ("Pourquoi les chats adorent les cartons ? Dessin animé pour enfants\n\n"
                 "📦 Barsik a un grand carton, et Ron le cherche juste à côté. Pourquoi les chats adorent les cartons ? Pik promet trois indices, et les amis testent chaque idée : Barsik y cache-t-il des saucisses, est-ce un carton magique qui rend le chat invisible, ou les chats ne font-ils qu'y dormir ?\n\n"
                 "On découvre qu'il y fait chaud, car le carton garde la chaleur. C'est calme et sûr, avec des parois tout près. Et c'est une super cachette pour jouer : on attend sans bruit, puis on bondit ! "
                 "Et si un ami est dans le carton, on ne ferme pas le couvercle. "
                 "Le soir, quelque chose fait tic-tac : qui fait tic-tac dans l'horloge ?\n\n"
                 "Un dessin animé éducatif tout doux pour enfants sur les chats, la chaleur et un coin calme à soi.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #chats")},
 'ar': {'title': "📦 القطط تحب الصناديق؟! | القط بارسيك | الحلقة 84",
        'desc': ("لماذا تحب القطط الصناديق؟ كرتون للأطفال\n\n"
                 "📦 عند بارسيك صندوق كبير، ويبحث رون عنه بجانبه. لماذا تحب القطط الصناديق؟ تعد بيك بثلاثة أدلة، ويختبر الأصدقاء كل فكرة: هل يخبئ بارسيك النقانق هناك، أم هو صندوق سحري يختفي فيه القط، أم أن القطط تنام فيه فقط؟\n\n"
                 "يتبين أن الصندوق دافئ، لأن الكرتون يحفظ الدفء. وهو هادئ وآمن، فالجدران قريبة. وهو كمين رائع للعب: تنتظر بهدوء ثم تقفز! "
                 "وإن كان صديق في الصندوق، فلا نغلق الغطاء. "
                 "وفي المساء يدق شيء ما: من يدق في الساعة؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن القطط والدفء والركن الهادئ، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #قطط")},
 'ja': {'title': "📦 ねこは はこが すき？！ | ねこのバルシク | 第84話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "ねこは、どうして、はこが、すきなの？\n\n"
                 "📦 バルシクの、おおきな、はこ。その、そばで、ロンが、バルシクを、さがします。ねこは、どうして、はこが、すきなの？ピクが、ヒントは、みっつ！と、いって、みんなで、かんがえを、ためします。バルシクは、ソーセージを、かくしているのかな？ねこが、みえなくなる、まほうの、はこかな？それとも、ねこは、はこで、ねるだけ？\n\n"
                 "はこの、なかは、あったかい。ダンボールが、あたたかさを、まもるからです。かべが、そばに、あって、しずかで、あんぜん。それに、あそびの、まちぶせに、ぴったり！じっと、まって、ぴょん！"
                 "ともだちが、はこに、いるときは、ふたを、しめません。"
                 "よるに、なると、チクタク。とけいの、なかで、だれが、チクタク？\n\n"
                 "ねこや、あたたかさ、しずかな、じぶんの、ばしょが、学べる、やさしい、知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #はこ")},
 'tr': {'title': "📦 KEDİLER KUTU SEVER Mİ?! | Kedi Barsik | Bölüm 84",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Kediler kutuları neden sever?\n\n"
                 "📦 Barsik'in koca bir kutusu var ve Ron onu kutunun yanında arıyor. Kediler kutuları neden sever? Pik üç ipucu vadediyor ve arkadaşlar her tahmini deniyor: Barsik orada sosis mi saklıyor, bu kediyi görünmez yapan sihirli bir kutu mu, yoksa kediler kutuda sadece uyur mu?\n\n"
                 "Meğer kutu sıcacıkmış, çünkü karton sıcağı koruyor. Duvarlar yakın olunca sakin ve güvenli. Üstelik oyun için harika bir pusu: sessizce bekle, sonra zıpla! "
                 "Kutuda bir arkadaş varsa kapağı kapatmayız. "
                 "Akşam bir tik tak sesi geliyor: saatte kim tik tak ediyor?\n\n"
                 "Kediler, sıcaklık ve kendine ait sessiz bir köşe hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kedi")},
 'id': {'title': "📦 KUCING SUKA KARDUS?! | Kucing Barsik | Episode 84",
        'desc': ("Kenapa kucing suka kardus? Kartun untuk anak\n\n"
                 "📦 Barsik punya kardus besar, dan Ron mencarinya tepat di dekat kardus itu. Kenapa kucing suka kardus? Pik menjanjikan tiga petunjuk, dan teman-teman menguji tiap tebakan: apakah Barsik menyimpan sosis di situ, apakah ini kardus ajaib yang membuat kucing tak terlihat, atau kucing di kardus cuma tidur?\n\n"
                 "Ternyata di kardus hangat, karena kardus menjaga panas. Di sana tenang dan aman, dindingnya dekat. Dan kardus tempat mengintai yang seru: tunggu diam-diam, lalu melompat! "
                 "Kalau teman ada di kardus, tutupnya jangan ditutup. "
                 "Malam harinya terdengar tik-tok: siapa yang berdetak di dalam jam?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang kucing, kehangatan, dan tempat tenang milik sendiri.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0][2:]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
