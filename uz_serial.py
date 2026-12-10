# -*- coding: utf-8 -*-
"""Oila chati — длинный сериал в переписке «Katta oila: To'y» (8–10 мин серия, 16:9).

Формат сообщений как в uz_chat_bank: «<Имя> текст» — участник группы, «> текст» — я (жених Jasur),
спецсообщения [voice 0:04] / [call] / [deleted], смайлы :love: :eyes: :sweat: :angry: :smile: :ok: :pray: :heart:.
Михаил 10.12.2026: длинные ролики — сюжет вокруг местных традиций (свадьба), смешно, никого не обижая.
Правила: без шуток про религию, регионы, бедность/богатство конкретных людей и внешность.
"""

GROUP = "Katta oila"
MEMBERS = ["Oyim", "Dadam", "Buvim", "Ammam", "Xolam", "Tog'am", "Amakim", "Kelinoyim"]

EPISODES = {}

EPISODES["toy_1"] = dict(
    title="Katta oila: Toʻy 💍 1-qism — Sovchilik 😂 Oilaviy yozishma",
    next="2-qism: Fotiha",
    format="sq",          # вышла 10.12 горизонтальной (16:9); со 2-й серии — вертикальные (format="v", по умолчанию)
    msgs="""
> Hammaga salom! Bir muhim gap bor :sweat:
<Oyim> Nima bo'ldi, bolam? :eyes:
<Buvim> [voice 0:04]
<Xolam> Tinchlikmi?
> Men… uylanmoqchiman :sweat:
<Oyim> VOY!!! :love: :love: :love:
<Xolam> Alhamdulillah!!! :pray:
<Ammam> Nihoyat! 28 yoshda-ya!
<Tog'am> Qoyil, jiyan! :smile:
<Kelinoyim> Tabriklayman, qaynim! :heart:
<Dadam> :ok:
<Ammam> Qiz kim? Qayerdan? Otasi kim? Onasi kim? Necha yoshda?
> Ismi Madina. Chilonzorda turadi. Universitetda birga o'qiganmiz
<Ammam> Qaysi universitet? Qaysi fakultet? Nechanchi kurs?
> Ammajon, bu so'roq-ku :sweat:
<Buvim> [voice 3:48]
> Buvijon, yozib yuborsangiz-chi :pray:
<Buvim> Osh qila oladimi?
> Qila oladi, buvijon :smile:
<Buvim> Ko'ramiz.
<Oyim> Unda shanba kuni sovchilikka boramiz!
<Ammam> Men boraman. Bizning oilada sovchilikka doim men boraman
<Xolam> Opa, o'tgan safar siz borgandingiz, qiz «yo'q» degan edi :sweat:
<Ammam> U qizning o'zi aybdor edi!
<Tog'am> Men ham boraman. Mashina meniki :smile:
<Oyim> Uka, sovchilikka erkaklar bormaydi-ku
<Tog'am> Men mashinada kutib turaman :smile:
<Kelinoyim> Men ham borsam bo'ladimi? Yangi ko'ylak olgandim :love:
<Ammam> Sen uyda qolib, choy damlaysan :sweat:
<Kelinoyim> Har safar shunaqa :think:
<Oyim> Kelinjon, keyingisiga sen borasan :heart:
<Oyim> Xullas: men, ammang, xolang boramiz. Tamom.
<Ammam> Gapni kim boshlaydi?
<Xolam> Men
<Ammam> Yo'q, men
<Xolam> Opa, siz juda uzun gapirasiz
<Ammam> Uzun gapirish — hurmat belgisi!
<Dadam> Men ham bir narsa desam bo'ladimi?
<Oyim> Yo'q :smile:
<Dadam> :ok:
<Xolam> Nima olib boramiz?
<Ammam> Non, qand, shirinlik. Dasturxon to'kis bo'lsin
<Xolam> Tort ham olaylik, «Napoleon»
<Ammam> Do'kon torti?! Uyat-ku! O'zim chak-chak pishiraman
<Xolam> O'tgan yilgi chak-chakingiz hali ham qattiq :sweat:
<Ammam> :angry:
<Tog'am> Men qovun olib boraman, Mirzacho'ldan :smile:
<Oyim> Uka, dekabrda qovun qayerdan??
<Tog'am> Qishki qovun bor! Yerto'lamda 3 ta turibdi :smile:
<Buvim> [voice 6:40]
> Buvijon? :sweat:
<Buvim> 1974-yilda meni sovchilar so'raganda, 12 patnis olib kelishgan edi
<Buvim> Bizdan kam bo'lmasin!
<Dadam> 12 patnis qancha turadi?
<Oyim> Dadasi :angry:
<Dadam> Jim turaman :sweat:
<Kelinoyim> Men patnislarni bezab beraman! Instagramda ko'rdim :love:
<Ammam> Instagram emas, buvijonday qil!
> Iltimos, ozgina kamtarroq bo'lsin :pray:
<Oyim> Sen jim tur, bu kattalarning ishi
> Lekin men uylanyapman-ku :sweat:
<Ammam> Shuning uchun jim tur :smile:
<Ammam> Men gapimni yozib qo'ydim. Eshitinglar:
<Ammam> «Assalomu alaykum, aziz va hurmatli xonadon sohiblari! Bugun biz sizning ostonangizga eng ezgu niyat bilan…»
<Ammam> «…ota-bobolarimizdan qolgan udum bo'yicha, yaxshi niyat va pok yurak bilan…»
<Xolam> Opa, bu ma'ruza-ku :sweat: Ular uxlab qoladi
<Ammam> Hali kirish qismi!
<Tog'am> Men mashinada qo'shiq qo'yib turaman, kayfiyat uchun
<Oyim> Uka, karnay-surnay emas, sovchilik!
<Tog'am> Sekinroq qo'yaman :smile:
<Ammam> Aytgancha, qizning onasining ismi nima?
> Dilorom opa
<Ammam> Qaysi Dilorom?
<Ammam> Chilonzordagi? Familiyasi Karimova emasmi?
> Ha… siz qayerdan bilasiz? :eyes:
<Ammam> [voice 0:02]
<Xolam> Opa? :eyes:
<Ammam> U mening sinfdoshim!!!
<Ammam> 1988-yilda bitiruv kechasiga MENING ko'ylagimni kiyib kelgan!!! :angry:
<Xolam> Voy… :eyes:
<Oyim> Opajon, 38 yil o'tdi-ku…
<Ammam> Men unutmaganman!
> Ammajon, iltimos :pray:
<Ammam> Mayli. Lekin gapni men boshlayman. Va o'sha ko'ylakni eslatib qo'yaman :smile:
<Oyim> Opa!!!
<Amakim> Hammaga salom
<Kelinoyim> Voy, amakim ham shu guruhda ekan-ku :eyes:
<Amakim> Dilorom opaning eri — Rustam aka. Mening boshlig'im.
<Oyim> :eyes:
<Xolam> :eyes:
<Tog'am> :eyes:
<Ammam> …
<Ammam> Ko'ylak masalasi yopildi :sweat:
<Dadam> Unda gapni men boshlayman
<Oyim> Dadasi, siz sovchilikka bormaysiz!
<Buvim> [voice 7:15]
> Buvijon, nima dedingiz? :sweat:
<Buvim> Shanba kuni men ham boraman. Tamom.
<Oyim> :sweat:
> :sweat:
""",
)
