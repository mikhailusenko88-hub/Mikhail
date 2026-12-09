# Названия и описания серии 56 «Почему колокольчик звенит?!» на 10 языках для YouTube (09.12.2026). В perevod/<сборка>.json → ключ "yt".
# Русское: «🔔 ПОЧЕМУ КОЛОКОЛЬЧИК ЗВЕНИТ?! Секрет звука | Кот Барсик | Новая серия 56» (подзаголовок «Секрет звука» в названия других языков не входит — вид как в yt54).
# Вид — как yt54.py: словарь {язык: {'title', 'desc'}} (yt() отдаёт его же). Вопрос — как в конце 55 (tr55.py) и в начале 56 (tr56.py): Why does the little bell ring? /
#   ¿Por qué suena la campanita? / Por que o sininho toca? / घंटी क्यों बजती है? / Warum klingelt das Glöckchen? / Pourquoi la clochette sonne ? / لماذا يرن الجرس؟ /
#   ベルは、どうして、なるの？ / Zil neden çalar? / Kenapa lonceng berbunyi?
# tr: первая строка описания — нынешняя строка lang_lib.js (TR_CFG Turkish), чтобы trDesc её не задвоил; вопрос — отдельным абзацем после неё.
# ja: первая строка — 子供向けアニメ：…（日本語）。, вопрос и сюжет — одним абзацем. de: в названии уже «Zeichentrickfilme für Kinder».
# id: без первой строки поиска, без строки о голосе и без хэштегов (их добавит trDesc); в конце «Suka kartunnya? …». В описании — без «é» (sendok, teko: знак нужен только голосу).
# Слова — как в tr56.py: колокольчик = little bell / campanita / sininho / घंटी / Glöckchen / clochette / الجرس / ベル / zil / lonceng; язычок = tongue / lengüita / badalo / जीभ / Klöppel /
#   battant / لسان / ベロ / dil / lidah; дрожь = shaking / temblor / tremor / कंपन / Zittern / tremblement / اهتزاز / ふるえ / titreşim / getaran; Царь-колокол = the Tsar Bell /
#   la Campana del Zar / o Sino do Czar / ज़ार घंटा / Zarenglocke / la cloche du Tsar / جرس القيصر / 王さまのかね / Çar Çanı / Lonceng Tsar. Игра «Звенит или не звенит?» — как в tr56.py.
# Безопасность — как в репликах: не кричать друзьям в ухо.
# Последний вопрос — название 57-й: Why do we put lights on the Christmas tree? / ¿Por qué el árbol de Navidad tiene luces? / Por que a árvore de Natal tem luzinhas? /
#   नए साल के पेड़ पर बत्तियाँ क्यों लगाते हैं? / Warum hängen Lichter am Weihnachtsbaum? / Pourquoi on met des lumières sur le sapin de Noël ? / لماذا نزين الشجرة بالأضواء؟ /
#   どうして、もみの木を、あかりで、かざるの？ / Yılbaşı ağacına neden ışık takarız? / Kenapa pohon cemara dihias lampu?
# Названия ≤ 100 знаков по len() и в UTF-16 (python3 yt56.py печатает обе длины; 🔔 в UTF-16 — 2 знака). Полный вопрос влез во всех 10 языках.
YT = {
 'en': {'title': "🔔 WHY DOES THE LITTLE BELL RING?! | Barsik the Cat | Cartoon for Kids | Episode 56",
        'desc': ("🔔 Filya runs with a little bell — and falls into the snow, but the bell keeps ringing: ding-ding! Why does the little bell ring?\n\n"
                 "Three guesses: a little bird lives inside (Ron), the bell is magic (Topa), something is knocking inside (Filya). "
                 "Inside there's no bird, but a little tongue. An ordinary cup rings too if you tap it with a spoon, and with water in it, it rings lower. "
                 "Sound is shaking: the sides shake, the air shakes, and the shaking flies into our ears; hold the bell or a drum with your paw — and it's quiet. "
                 "Riddles about the little bell and the kettle. "
                 "Pik draws how sound flies in waves, like circles on water, and knocks on the thin skin inside the ear; a little bell rings high, a big bell hums low; "
                 "the Tsar Bell weighs as much as forty elephants and has never rung once; there's no air in space, so it's silent there. "
                 "Fluffy snow muffles sounds; long ago little bells were hung on horses that pulled sleighs. "
                 "Don't shout into your friends' ears; the game “Does it ring or not?”. "
                 "And why do we put lights on the Christmas tree?\n\n"
                 "A kind educational cartoon for kids about sound, bells and winter.\n\n"
                 "🐱 Barsik the Cat — new episodes every day!\n👍 Like the cartoon? Ask mom or dad to like it and subscribe to the channel.\n\n"
                 "#cartoon #kidscartoon #barsik #winter #learningforkids")},
 'es': {'title': "🔔 ¿POR QUÉ SUENA LA CAMPANITA?! | Barsik el Gato | Dibujos animados para niños | Episodio 56",
        'desc': ("🔔 Filya corre con una campanita… ¡y cae en la nieve, pero la campanita suena: tilín, tilín! ¿Por qué suena la campanita?\n\n"
                 "Tres ideas: adentro vive un pajarito (Ron), la campanita es mágica (Topa), algo golpea adentro (Filya). "
                 "Adentro no hay pájaro, sino una lengüita. Una taza normal también suena si la golpeas con una cuchara, y con agua suena más grave. "
                 "El sonido es temblor: tiemblan los lados, tiembla el aire, y el temblor llega a nuestros oídos; si agarras la campanita o un tambor con la pata, hay silencio. "
                 "Adivinanzas sobre la campanita y la tetera. "
                 "Pik dibuja cómo el sonido vuela en ondas, como círculos en el agua, y golpea el tímpano del oído; la campanita suena agudo, y la campana grande, grave; "
                 "la Campana del Zar pesa como cuarenta elefantes y nunca sonó; en el espacio no hay aire: allí hay silencio. "
                 "La nieve blandita apaga los sonidos; antes, a los caballos de los trineos les ponían campanitas. "
                 "No griten en el oído de sus amigos; el juego «¿Suena o no suena?». "
                 "¿Y por qué el árbol de Navidad tiene luces?\n\n"
                 "Dibujos animados educativos para niños sobre el sonido, las campanas y el invierno.\n\n"
                 "🐱 Barsik el Gato — ¡episodios nuevos cada día!\n👍 ¿Te gustó? Pídele a mamá o papá que den like y se suscriban al canal.\n\n"
                 "#dibujosanimados #barsik #invierno #niños")},
 'pt': {'title': "🔔 POR QUE O SININHO TOCA?! | Barsik o Gato | Desenho animado infantil | Episódio 56",
        'desc': ("🔔 O Filya corre com um sininho — e cai na neve, mas o sininho toca: blim-blim! Por que o sininho toca?\n\n"
                 "Três palpites: lá dentro mora um passarinho (Ron), o sininho é mágico (Topa), tem algo batendo lá dentro (Filya). "
                 "Lá dentro não tem pássaro, e sim um badalo. Uma xícara comum também toca se a gente bate com a colher, e com água toca mais grave. "
                 "Som é tremor: as paredes tremem, o ar treme, e o tremor chega nos nossos ouvidos; segurando o sininho ou um tambor com a pata, fica silêncio. "
                 "Adivinhas sobre o sininho e a chaleira. "
                 "O Pik desenha como o som voa em ondas, como círculos na água, e bate no tímpano do ouvido; o sininho toca fino, e o sino grande, grosso; "
                 "o Sino do Czar pesa que nem quarenta elefantes e nunca tocou; no espaço não tem ar: lá é silêncio. "
                 "A neve fofa abafa os sons; antigamente penduravam sininhos nos cavalos que puxavam o trenó. "
                 "Não gritem no ouvido dos amigos; brincadeira “Toca ou não toca?”. "
                 "E por que a árvore de Natal tem luzinhas?\n\n"
                 "Desenho educativo para crianças sobre o som, os sinos e o inverno.\n\n"
                 "🐱 Barsik o Gato — episódios novos todo dia!\n👍 Gostou? Peça pra mamãe ou papai curtir e se inscrever no canal.\n\n"
                 "#desenhoanimado #desenhoinfantil #barsik #inverno")},
 'hi': {'title': "🔔 घंटी क्यों बजती है?! | Billi wala cartoon | Hindi Cartoon | बच्चों का कार्टून | एपिसोड 56",
        'desc': ("🔔 फ़िल्या घंटी लेकर दौड़ता है — और बर्फ़ में गिर जाता है, पर घंटी बजती रहती है: टन-टन! घंटी क्यों बजती है?\n\n"
                 "तीन अंदाज़े: अंदर एक छोटी चिड़िया रहती है (रॉन), घंटी जादुई है (टोपा), अंदर कुछ खटखटाता है (फ़िल्या)। "
                 "अंदर चिड़िया नहीं, जीभ है। साधारण कप भी चम्मच से ठोकने पर बजता है, और पानी डालने पर उसकी आवाज़ भारी हो जाती है। "
                 "आवाज़ कंपन है: दीवारें काँपती हैं, हवा काँपती है, और कंपन हमारे कानों तक पहुँचता है; घंटी या ढोल को पंजे से पकड़ो — और चुप। "
                 "घंटी और केतली की पहेलियाँ। "
                 "पिक बनाता है कि आवाज़ लहरों में कैसे उड़ती है, पानी पर घेरों की तरह, और कान के पर्दे पर ठोकती है; छोटी घंटी पतली आवाज़ में बजती है, बड़ा घंटा भारी आवाज़ में गूँजता है; "
                 "ज़ार घंटा चालीस हाथियों जितना भारी है और कभी नहीं बजा; अंतरिक्ष में हवा नहीं है — वहाँ सन्नाटा है। "
                 "रुई जैसी बर्फ़ आवाज़ों को दबा देती है; पहले स्लेज खींचने वाले घोड़ों को घंटियाँ बाँधी जाती थीं। "
                 "दोस्तों के कान में मत चिल्लाओ; खेल “बजता है या नहीं बजता?”। "
                 "और नए साल के पेड़ पर बत्तियाँ क्यों लगाते हैं?\n\n"
                 "आवाज़, घंटियों और सर्दी के बारे में बच्चों का प्यारा शैक्षिक कार्टून।\n\n"
                 "🐱 बार्सिक बिल्ली — हर दिन नया एपिसोड!\n👍 कार्टून अच्छा लगा? मम्मी-पापा से लाइक और सब्सक्राइब करवाओ।\n\n"
                 "#hindicartoon #cartoonhindi #billiwalacartoon #barsik #सर्दी")},
 'de': {'title': "🔔 WARUM KLINGELT DAS GLÖCKCHEN?! | Barsik der Kater | Zeichentrickfilme für Kinder | Folge 56",
        'desc': ("🔔 Filya rennt mit einem Glöckchen – und fällt in den Schnee, aber das Glöckchen klingelt: kling-kling! Warum klingelt das Glöckchen?\n\n"
                 "Drei Ideen: Drinnen wohnt ein kleiner Vogel (Ron), das Glöckchen ist magisch (Topa), drinnen klopft etwas (Filya). "
                 "Drinnen ist kein Vogel, sondern ein Klöppel. Auch eine normale Tasse klingt, wenn man mit dem Löffel daran klopft, und mit Wasser klingt sie tiefer. "
                 "Ein Ton ist ein Zittern: Die Wände zittern, die Luft zittert, und das Zittern fliegt in unsere Ohren; hält man das Glöckchen oder eine Trommel mit der Pfote fest, ist es still. "
                 "Rätsel über das Glöckchen und den Teekessel. "
                 "Pik malt, wie der Ton in Wellen fliegt, wie Kreise im Wasser, und an ein dünnes Häutchen im Ohr klopft; ein kleines Glöckchen klingt hoch, eine große Glocke brummt tief; "
                 "die Zarenglocke ist so schwer wie vierzig Elefanten und hat noch nie geläutet; im Weltall gibt es keine Luft – dort ist es still. "
                 "Flauschiger Schnee schluckt die Töne; früher hängte man Glöckchen an die Pferde, die Schlitten zogen. "
                 "Schreit euren Freunden nicht ins Ohr; das Spiel „Klingt es oder klingt es nicht?“. "
                 "Und warum hängen Lichter am Weihnachtsbaum?\n\n"
                 "Ein lehrreicher Zeichentrick für Kinder über Töne, Glocken und den Winter.\n\n"
                 "🐱 Barsik der Kater — jeden Tag neue Folgen!\n👍 Gefällt dir der Film? Bitte Mama oder Papa um ein Like und ein Abo.\n\n"
                 "#zeichentrick #kinderfilme #barsik #winter")},
 'fr': {'title': "🔔 POURQUOI LA CLOCHETTE SONNE ?! | Barsik le Chat | Dessin animé pour enfant | Épisode 56",
        'desc': ("🔔 Filya court avec une clochette… et tombe dans la neige, mais la clochette sonne : ding, ding ! Pourquoi la clochette sonne ?\n\n"
                 "Trois idées : un petit oiseau vit dedans (Ron), la clochette est magique (Topa), quelque chose tape dedans (Filya). "
                 "Dedans, il n'y a pas d'oiseau, mais un battant. Une tasse normale sonne aussi quand on tape dessus avec une cuillère, et avec de l'eau, elle sonne plus grave. "
                 "Le son, c'est un tremblement : les bords tremblent, l'air tremble, et le tremblement arrive dans nos oreilles ; si on tient la clochette ou un tambour avec la patte, c'est le silence. "
                 "Des devinettes sur la clochette et la bouilloire. "
                 "Pik dessine comment le son voyage en ondes, comme des ronds dans l'eau, et tape sur une petite peau dans l'oreille ; une petite clochette sonne aigu, une grosse cloche sonne grave ; "
                 "la cloche du Tsar pèse autant que quarante éléphants et n'a jamais sonné ; dans l'espace, il n'y a pas d'air : c'est le silence. "
                 "La neige douce étouffe les sons ; autrefois, on mettait des clochettes aux chevaux qui tiraient les traîneaux. "
                 "On ne crie pas dans l'oreille de ses amis ; le jeu « Ça sonne, ou ça ne sonne pas ? ». "
                 "Et pourquoi on met des lumières sur le sapin de Noël ?\n\n"
                 "Un dessin animé éducatif pour enfants sur le son, les cloches et l'hiver.\n\n"
                 "🐱 Barsik le Chat — de nouveaux épisodes chaque jour !\n👍 Tu as aimé ? Demande à maman ou papa de liker et de s'abonner.\n\n"
                 "#dessinanimé #dessinanimépourenfant #barsik #hiver")},
 'ar': {'title': "🔔 لماذا يرن الجرس؟! | القط بارسيك | كرتون اطفال تعليمي | الحلقة 56",
        'desc': ("🔔 فيليا يركض بجرس صغير… ويقع في الثلج، لكن الجرس يرن: رن رن! لماذا يرن الجرس؟\n\n"
                 "ثلاث أفكار: في داخله عصفور صغير (رون)، الجرس سحري (توبا)، شيء يطرق في الداخل (فيليا). "
                 "في الداخل لا عصفور، بل لسان. الكوب العادي يرن أيضا إذا طرقناه بالملعقة، ومع الماء يصبح صوته أخفض. "
                 "الصوت اهتزاز: الجدران تهتز، والهواء يهتز، والاهتزاز يصل إلى آذاننا؛ وإذا أمسكنا الجرس أو الطبل باليد سكت. "
                 "ألغاز عن الجرس والإبريق. "
                 "بيك يرسم كيف يطير الصوت موجات، كدوائر الماء، ويطرق غشاء الأذن؛ الجرس الصغير صوته رفيع، والكبير غليظ؛ "
                 "جرس القيصر وزنه مثل أربعين فيلا ولم يرن ولا مرة؛ ولا هواء في الفضاء، فهناك صمت. "
                 "الثلج الناعم يكتم الأصوات؛ وقديما علقوا الأجراس على خيول الزلاجات. "
                 "لا تصرخوا في أذن أصدقائكم؛ ولعبة «يرن أم لا يرن؟». "
                 "ولماذا نزين الشجرة بالأضواء؟\n\n"
                 "كرتون تعليمي لطيف للأطفال عن الصوت والأجراس والشتاء، بالعربي.\n\n"
                 "👍 هل أعجبك الكرتون؟ اطلب من أمك أو أبيك الإعجاب والاشتراك في القناة.\n\n"
                 "#كرتون_اطفال #كرتون_تعليمي #barsik #الشتاء")},
 'ja': {'title': "🔔 ベルは、どうして、なるの？！ | ねこのバルシク | 子供向けアニメ | 第56話",
        'desc': ("子供向けアニメ：ねこのバルシクと仲間たち — 3〜7歳の子どものための知育アニメ（日本語）。\n\n"
                 "🔔 フィーリャが、ベルをもって走ってきて、雪にころんじゃった。でも、ベルは、チリンチリンとなっています。ベルは、どうして、なるのでしょう？ "
                 "考えは三つ：中に、ちいさなとりがすんでいる（ロン）、まほうのベル（トパ）、中でなにかがたたいている（フィーリャ）。"
                 "中にいるのは、とりではなく、ベロ。ふつうのカップも、スプーンでたたくと、なります。水を入れると、音がひくくなります。"
                 "音は、ふるえ：かべがふるえて、空気がふるえて、そのふるえが、みみにとどくのです。ベルやたいこを手でもつと、しずかになります。"
                 "ベルとやかんのなぞなぞ。"
                 "ピクが、音がなみになってとぶようすを、かきます。水のわみたいにひろがって、みみの中のまくを、たたくの。ちいさなベルはたかい音、大きなかねはひくい音。"
                 "王さまのかねは、ぞう四十頭ぶんのおもさで、いちども、なったことがありません。うちゅうには空気がないので、しーんとしています。"
                 "ふわふわの雪は、音をすいこみます。むかしは、そりをひく馬に、ベルをつけていました。"
                 "ともだちのみみもとで、さけばないでね。「なる？ならない？」ゲーム。"
                 "では、どうして、もみの木を、あかりで、かざるのでしょう？\n\n"
                 "音と、ベルと、冬について学べる、やさしい知育アニメです。\n\n"
                 "🐱 ねこのバルシク — 新しいお話を毎日おとどけします！\n👍 アニメが気に入ったら、ママかパパに「いいね」とチャンネル登録をたのんでね。\n\n"
                 "#子供向けアニメ #知育アニメ #ねこ #barsik #冬")},
 'tr': {'title': "🔔 ZİL NEDEN ÇALAR?! | Kedi Barsik | Çocuklar için çizgi film | Bölüm 56",
        'desc': ("Çocuklar için çizgi film: Kedi Barsik ve arkadaşları — 3-7 yaş çocuklar için eğitici çocuk çizgi filmleri (Türkçe).\n\n"
                 "🔔 Filya elinde zille koşuyor ve kara düşüyor, ama zil çalıyor: çın çın! Zil neden çalar?\n\n"
                 "Üç tahmin: içinde minik bir kuş yaşıyor (Ron), zil sihirli (Topa), içinde bir şey vuruyor (Filya). "
                 "İçeride kuş yok, dil var. Sıradan bir fincan da kaşıkla vurunca çalar, su koyunca sesi kalınlaşır. "
                 "Ses titreşimdir: kenarlar titrer, hava titrer ve titreşim kulağımıza gelir; zili ya da davulu patiyle tutarsan ses kesilir. "
                 "Zil ve çaydanlık bilmeceleri. "
                 "Pik sesin nasıl dalga dalga uçtuğunu çiziyor, sudaki halkalar gibi, kulaktaki zara vurur; küçük zil ince çalar, büyük çan kalın öter; "
                 "Çar Çanı kırk fil kadar ağır ve hiç çalmadı; uzayda hava yok, orada sessizlik var. "
                 "Yumuşak kar sesleri yutar; eskiden kızak çeken atlara zil takarlardı. "
                 "Arkadaşlarınızın kulağına bağırmayın; “Çalar mı, çalmaz mı?” oyunu. "
                 "Peki yılbaşı ağacına neden ışık takarız?\n\n"
                 "Ses, ziller ve kış hakkında sevimli, eğitici bir çizgi film.\n\n"
                 "🐱 Kedi Barsik — her gün yeni bölümler!\n👍 Çizgi filmi beğendin mi? Annenden ya da babandan beğenmesini ve kanala abone olmasını iste.\n\n"
                 "#çizgifilm #çocukçizgifilm #eğiticiçizgifilm #barsik #kış")},
 'id': {'title': "🔔 KENAPA LONCENG BERBUNYI?! | Kucing Barsik | Kartun Anak Bahasa Indonesia | Episode 56",
        'desc': ("🔔 Filya berlari membawa lonceng — dan jatuh ke salju, tapi loncengnya berbunyi: ting-ting! Kenapa lonceng berbunyi?\n\n"
                 "Tiga tebakan: di dalam ada burung kecil (Ron), loncengnya ajaib (Topa), di dalam ada yang mengetuk (Filya). "
                 "Di dalam tidak ada burung, tapi ada lidah. Cangkir biasa juga berbunyi kalau diketuk sendok, dan kalau diisi air bunyinya jadi lebih rendah. "
                 "Suara itu getaran: dinding lonceng bergetar, udara bergetar, dan getaran sampai ke telinga kita; kalau lonceng atau gendang dipegang tangan, langsung sepi. "
                 "Teka-teki tentang lonceng dan teko. "
                 "Pik menggambar suara yang terbang seperti gelombang, seperti lingkaran di air, lalu mengetuk selaput di telinga; lonceng kecil bunyinya tinggi, lonceng besar rendah; "
                 "Lonceng Tsar beratnya seperti empat puluh gajah dan tidak pernah berbunyi; di luar angkasa tidak ada udara, jadi di sana sepi. "
                 "Salju yang lembut meredam suara; dulu lonceng digantung di kuda penarik kereta salju. "
                 "Jangan teriak di telinga teman; permainan “Berbunyi atau tidak?”. "
                 "Lalu kenapa pohon cemara dihias lampu?\n\n"
                 "Kartun edukasi yang ramah untuk anak-anak tentang suara, lonceng, dan musim dingin.\n\n"
                 "🐱 Kucing Barsik — episode baru setiap hari!\n👍 Suka kartunnya? Minta ayah atau ibu klik suka dan berlangganan.")},
}
def yt():
    return {l: dict(v) for l, v in YT.items()}

if __name__ == '__main__':
    for l, v in YT.items():
        t = v['title']
        print(l, len(t), len(t.encode('utf-16-le')) // 2, t)
