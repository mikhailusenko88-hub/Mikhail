# Названия и описания серии 89 «Снег белый?!» на 10 языках для YouTube (29.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «❄️ СНЕГ БЕЛЫЙ?! А сосулька прозрачная | Кот Барсик | Новая серия 89».
# Вид названия (как yt87.py): «❄️ <ЗАГАДКА?!> | <бренд> | <эпизод 89>»; бренд и «эпизод» — как в yt88.py. Загадка до « | » — на обложку одной строкой (≤ 31 знака).
# Первая строка описания — запрос «почему снег белый, мультик для детей»; tr и ja — сначала строка TR_CFG. id: без строки о голосе, без хэштегов и без «é». ar — без строки 🐱.
# Последний вопрос — следующая серия («Зачем коту усы?»), как в конце tr89.py.
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt89.py печатает обе длины и длину загадки).
YT = {
 'en': {'title': "❄️ SNOW IS WHITE?! | Barsik the Cat | Episode 89",
        'desc': ("Why is snow white? A cartoon for kids\n\n"
                 "❄️ An icicle is ice, and it's clear, so why is snow white? Barsik promises three clues, and the friends test them with a bowl, a snowball and a flashlight.\n\n"
                 "Snow is lots of tiny bits of ice with air between them. A snowball melts in a warm bowl and turns into clear water, so there's no paint inside. Light passes through a smooth, solid icicle, so we can see through it. In snow, light bounces off the tiny bits every way, all the colors come back to us together, and together they look white.\n"
                 "Stay safe: don't put snow or icicles in your mouth, never stand under roofs with icicles, and play outside with grown-ups. Next time: why do cats have whiskers?\n\n"
                 "A kind educational cartoon for kids about snow, ice and light.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #snow #learningforkids")},
 'es': {'title': "❄️ ¿LA NIEVE ES BLANCA?! | Barsik el Gato | Episodio 89",
        'desc': ("¿Por qué la nieve es blanca? Dibujos animados para niños\n\n"
                 "❄️ El carámbano es de hielo y es transparente. ¿Por qué entonces la nieve es blanca? Barsik promete tres pistas y los amigos las prueban con un tazón, una bola de nieve y una linterna.\n\n"
                 "La nieve son muchísimos trocitos de hielo con aire entre ellos. En un tazón, con calor, la bola de nieve se derrite y queda agua transparente: no tiene pintura. La luz atraviesa un carámbano liso y entero, por eso se ve a través de él. En la nieve la luz rebota en los trocitos hacia todos lados, todos los colores vuelven juntos y juntos se ven blancos.\n"
                 "Con cuidado: ni nieve ni carámbanos a la boca, nada de pararse bajo techos con carámbanos, y afuera siempre con adultos. La próxima: ¿para qué tienen bigotes los gatos?\n\n"
                 "Dibujos animados educativos para niños sobre la nieve, el hielo y la luz.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #nieve #niños")},
 'pt': {'title': "❄️ A NEVE É BRANCA?! | Barsik o Gato | Episódio 89",
        'desc': ("Por que a neve é branca? Desenho animado infantil\n\n"
                 "❄️ O pingente é de gelo e é transparente. Então por que a neve é branca? O Barsik promete três pistas, e os amigos testam com uma tigela, uma bola de neve e uma lanterna.\n\n"
                 "A neve são muitos pedacinhos de gelo com ar entre eles. Na tigela, no calor, a bola de neve derrete e vira água transparente: não tem tinta. A luz atravessa o pingente liso e inteiro, por isso dá para ver através dele. Na neve, a luz quica nos pedacinhos para todo lado, todas as cores voltam juntas e juntas parecem brancas.\n"
                 "Com segurança: nada de neve ou pingente na boca, nunca ficar sob telhados com pingentes e brincar lá fora só com adultos. No próximo: por que o gato tem bigodes?\n\n"
                 "Um desenho educativo para crianças sobre a neve, o gelo e a luz.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça para a mamãe ou o papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #neve")},
 'hi': {'title': "❄️ बर्फ़ सफ़ेद?! | बिल्ली बार्सिक | एपिसोड 89",
        'desc': ("बर्फ़ सफ़ेद क्यों होती है? बच्चों का कार्टून\n\n"
                 "❄️ बर्फ़ की डंडी काँच जैसी साफ़ है, तो बर्फ़ सफ़ेद क्यों? बार्सिक तीन सुराग़ों का वादा करता है। दोस्त कटोरे, बर्फ़ के गोले और टॉर्च से जाँच करते हैं।\n\n"
                 "बर्फ़ ढेर सारे नन्हे बर्फ़ के कण हैं, जिनके बीच हवा होती है। गरम कमरे में कटोरे का गोला पिघलकर साफ़ पानी बन जाता है, उसमें कोई रंग नहीं। चिकनी और साबुत डंडी से रोशनी आर-पार निकल जाती है, इसलिए वो साफ़ दिखती है। बर्फ़ में रोशनी कणों से हर ओर उछलती है, सारे रंग साथ लौटते हैं और मिलकर सफ़ेद दिखते हैं।\n"
                 "ध्यान रखना: बर्फ़ और बर्फ़ की डंडियाँ मुँह में नहीं डालते, डंडियों वाली छत के नीचे खड़े नहीं होते, और बाहर बड़ों के साथ खेलते हैं। अगली बार: बिल्ली की मूँछें क्यों होती हैं?\n\n"
                 "बर्फ़ और रोशनी के बारे में बच्चों का प्यारा सीखने वाला कार्टून।\n\n"
                 "🐱 बिल्ली बार्सिक — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #बर्फ़")},
 'de': {'title': "❄️ SCHNEE IST WEISS?! | Barsik der Kater | Folge 89",
        'desc': ("Warum ist Schnee weiß? Zeichentrick für Kinder\n\n"
                 "❄️ Ein Eiszapfen ist aus Eis und durchsichtig. Warum ist dann der Schnee weiß? Barsik verspricht drei Hinweise, und die Freunde prüfen sie mit Schüssel, Schneeball und Taschenlampe.\n\n"
                 "Schnee besteht aus vielen winzigen Eisstückchen mit Luft dazwischen. In der warmen Schüssel schmilzt der Schneeball zu klarem Wasser: Farbe ist keine drin. Durch einen glatten, festen Eiszapfen geht das Licht hindurch, darum kann man durchsehen. Im Schnee prallt das Licht von den Stückchen in alle Richtungen ab, alle Farben kommen zusammen zurück und sehen gemeinsam weiß aus.\n"
                 "Sicher unterwegs: Schnee und Eiszapfen nicht in den Mund, nie unter Dächern mit Eiszapfen stehen, und draußen mit Erwachsenen spielen. Nächstes Mal: Wozu haben Katzen Schnurrhaare?\n\n"
                 "Ein lieber, lehrreicher Zeichentrick für Kinder über Schnee, Eis und Licht.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #schnee")},
 'fr': {'title': "❄️ LA NEIGE EST BLANCHE ?! | Barsik le Chat | Épisode 89",
        'desc': ("Pourquoi la neige est blanche ? Dessin animé pour enfants\n\n"
                 "❄️ Un glaçon, c'est de la glace transparente. Alors pourquoi la neige est blanche ? Barsik promet trois indices, et les amis les vérifient avec un bol, une boule de neige et une lampe.\n\n"
                 "La neige, ce sont plein de petits morceaux de glace avec de l'air entre eux. Dans un bol, au chaud, la boule de neige fond et devient de l'eau transparente : pas de peinture dedans. La lumière traverse un glaçon lisse et entier, alors on voit à travers. Dans la neige, la lumière rebondit partout sur les petits morceaux, toutes les couleurs reviennent ensemble, et ensemble elles paraissent blanches.\n"
                 "En sécurité : ni neige ni glaçon dans la bouche, on ne reste jamais sous un toit à glaçons, et on joue dehors avec des adultes. La prochaine fois : pourquoi les chats ont des moustaches ?\n\n"
                 "Un dessin animé éducatif tout doux pour enfants sur la neige, la glace et la lumière.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #neige")},
 'ar': {'title': "❄️ الثلج أبيض؟! | القط بارسيك | الحلقة 89",
        'desc': ("لماذا الثلج أبيض؟ كرتون للأطفال\n\n"
                 "❄️ دلاية الجليد شفافة، فلماذا الثلج أبيض؟ يعد بارسيك بثلاثة أدلة، ويختبرها الأصدقاء بوعاء وكرة ثلج ومصباح.\n\n"
                 "الثلج فتات جليد صغير كثير وبينه هواء. في وعاء دافئ تذوب كرة الثلج وتصير ماء شفافا، فليس فيها طلاء. يمر الضوء عبر الدلاية الملساء الكاملة فنرى ما خلفها. أما في الثلج فيرتد الضوء عن الفتات في كل اتجاه، وتعود إلينا كل الألوان معا فتبدو بيضاء.\n"
                 "للسلامة: لا نضع الثلج ولا الدلايات في الفم، ولا نقف تحت سقف فيه دلايات، ونلعب في الخارج مع الكبار. في المرة القادمة: لماذا للقط شوارب؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الثلج والجليد والضوء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الثلج")},
 'ja': {'title': "❄️ ゆきは しろい？！ | ねこのバルシク | 第89話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "ゆきは、どうして、しろいの？\n\n"
                 "❄️ つららは、こおりで、とうめい。なのに、ゆきは、どうして、しろいの？バルシクが、ヒントは、みっつ！と、いいます。みんなで、おわんと、ゆきだまと、ライトを、つかって、たしかめます。\n\n"
                 "ゆきは、ちいさな、こおりの、つぶが、いっぱい。あいだには、くうきが、あります。あったかい、おへやの、おわんで、ゆきだまは、とけて、とうめいな、みずに。ペンキは、はいっていません。つるつるの、つららは、ひかりが、とおりぬけるから、むこうが、みえます。ゆきでは、ひかりが、つぶに、はねかえって、ぜんぶの、いろが、いっしょに、もどってきて、しろく、みえます。\n"
                 "おやくそく：ゆきや、つららは、くちに、いれない。つららの、ある、やねの、したに、たたない。おそとは、おとなと、いっしょ。つぎは、ねこには、どうして、ひげが、あるの？\n\n"
                 "ゆきや、こおり、ひかりが、学べる、知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #ゆき")},
 'tr': {'title': "❄️ KAR BEYAZ MI?! | Kedi Barsik | Bölüm 89",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "Kar neden beyaz? Çocuklar için çizgi film\n\n"
                 "❄️ Buz sarkıtı buzdan ve şeffaf. Peki kar neden beyaz? Barsik üç ipucu vadediyor, arkadaşlar da bir kase, bir kar topu ve bir fenerle deniyor.\n\n"
                 "Kar, aralarında hava olan bir sürü minik buz parçasıdır. Sıcak odada kasedeki kar topu eriyip şeffaf su olur: içinde boya yoktur. Işık düz ve tek parça bir sarkıtın içinden geçer, bu yüzden arkasını görürüz. Karda ise ışık minik parçalardan her yana seker, bütün renkler birlikte geri döner ve hepsi birlikte beyaz görünür.\n"
                 "Güvenlik: kar ve sarkıt ağza alınmaz, sarkıtlı çatıların altında durulmaz, dışarıda büyüklerle oynanır. Sırada: Kedilerin bıyığı ne işe yarar?\n\n"
                 "Kar, buz ve ışık hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kar")},
 'id': {'title': "❄️ SALJU ITU PUTIH?! | Kucing Barsik | Episode 89",
        'desc': ("Kenapa salju putih? Kartun untuk anak\n\n"
                 "❄️ Es gantung terbuat dari es dan bening. Lalu kenapa salju putih? Barsik menjanjikan tiga petunjuk, dan teman-teman mengujinya dengan mangkuk, bola salju, dan senter.\n\n"
                 "Salju adalah banyak sekali butiran es kecil dengan udara di antaranya. Di mangkuk, di ruangan hangat, bola salju mencair jadi air bening: tidak ada cat di dalamnya. Cahaya menembus es gantung yang licin dan utuh, jadi kita bisa melihat ke baliknya. Di salju, cahaya memantul dari butiran ke segala arah, semua warna kembali bersama dan tampak putih.\n"
                 "Aman ya: salju dan es gantung tidak dimasukkan ke mulut, jangan berdiri di bawah atap dengan es gantung, dan bermain di luar bersama orang dewasa. Berikutnya: kenapa kucing punya kumis?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang salju, es, dan cahaya.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']; h = t.split(' | ')[0].split(' ', 1)[1]
        print(l, len(t), len(t.encode('utf-16-le')) // 2, '| загадка', len(h), h, '| описание', len(v['desc']))
