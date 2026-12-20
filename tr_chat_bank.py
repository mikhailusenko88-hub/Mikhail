"""«Bizim Aile Grubu» (@bizimailegrubu) — семейные переписки на турецком, 20.12.2026.
Михаил: «если нужен турецкий, его отдельно делай». В Турции семейные переписки (канал «Yazıyor...», с ~10.12) набирают
25–110 тыс. за 1–5 дней; похожих каналов 3–4, все молодые (сканы yt-status 20.12).
Язык — живой разговорный турецкий, как пишут в WhatsApp. Перевод на русский (ru) — для Михаила, в описание не идёт.

Одна семья: Emre (~28, старший сын, работает в Стамбуле, женат на Zeynep), Zeynep (gelin — переписки
с kayınvalide = мама Emre), Can (~20, младший брат, студент), Annem, Babam (болеет за «Галатасарай»), Babaanne,
Dedem, Ablam (Elif). «Я» — Emre (мама, папа, жена, друг), Zeynep (свекровь) или Can (бабушка, дед, сестра, мама).
Турецкие реалии: котёл (kombi) и счета, дерби, сериалы, лотерея на Новый год, симит, «1+1», инфляция, чай.
Шутки — свои: не повторяют «Yazıyor...», «Aile Komedisi» (бабушка вступила в группу, тётя захватила группу,
«aşkım» начальнику, мама нашла девушку в Instagram, автозамена и т. п.) и наши Oila chati, Үй-бүлө чаты, Чати оилавӣ.

Запись: chat(key, who, avatar, color, title, msgs, ru, **kw)
  «< текст» — собеседник, «> текст» — «я», «<Имя> текст» — групповой чат.
  эмодзи — :smile: :eyes: :love: :sweat: :heart: :rofl: :angry: :think: :money: :ok: :laugh: :cake: :tree:
  особые — [voice 0:42] [call] [deleted] [sticker:laugh] [photo]
  at=(чч, мм) — время первого сообщения; jumps={№ сообщения: минуты или (минуты, «плашка дня»)}.
Правила: поворот в конце однозначный; короткие фразы; одна шутка; широкие роли (мама и еда, папа и деньги, жена,
свекровь, бабушка) — чаще. Очередь ORDER — 3 в день: 13:00, 18:00, 21:00 по Турции.
"""
import re

CHATS = {}
COL = {"anne": (214, 120, 120), "baba": (96, 140, 190), "es": (196, 110, 160), "babaanne": (200, 150, 90),
       "dede": (150, 120, 80), "kayinvalide": (190, 110, 90), "abla": (210, 130, 150), "group": (40, 140, 150),
       "arkadas": (110, 150, 110), "komsu": (170, 120, 170), "taksi": (230, 170, 40)}
NAMES = {"Annem": (190, 80, 110), "Babam": (60, 110, 180), "Ablam": (200, 120, 60), "Emre": (70, 150, 80)}


def chat(key, who, avatar, color, title, msgs, ru, **kw):
    out = []
    for line in msgs.strip().splitlines():
        line = line.strip()
        if line.startswith("> "):
            out.append(("me", line[2:]))
        elif line.startswith("< "):
            out.append(("them", line[2:]))
        else:
            m = re.match(r"<([^>]+)> (.+)", line)
            assert m, (key, line)
            out.append(("them", m.group(2), m.group(1)))
    ru_l = [r.strip() for r in ru.strip().splitlines()]
    assert len(ru_l) == len(out), (key, len(ru_l), len(out))
    assert len(title) <= 92, (key, len(title))
    names = sorted({m[2] for m in out if len(m) > 2})
    d = dict(who=who, avatar=avatar, color=COL.get(color, color), msgs=out, title=title, ru=ru_l, **kw)
    if names:
        d["names"] = {n: NAMES.get(n, (60, 120, 170)) for n in names}
        d.setdefault("status", f"{len(names) + 1} katılımcı")
    assert key not in CHATS, key
    CHATS[key] = d


# ───────────── партия 1 (20.12.2026): 42 переписки — 20.12–03.01 ─────────────

chat("tr_anne_yemek", "Annem", "A", "anne", "Annem: «Yemek yedin mi?» 😂 Annemle Mesajlaşma", """
< Emre, yemek yedin mi?
> Yedim anne :smile:
< Ne yedin?
> Tost :sweat:
< Tost yemek değil. Akşam bize gel.
> Anne, akşam işim var
< Patronunla konuştum, erken çıkıyorsun :smile:
""", """
Эмре, поел?
Поел, мам 🙂
Что ел?
Тост 😅
Тост — это не еда. Вечером приходи к нам.
Мам, вечером у меня работа
Я поговорила с твоим начальником, уходишь пораньше 🙂
""")

chat("tr_baba_kombi", "Babam", "B", "baba", "Babam: «Kombiyi kim 25'e açtı?!» 😂 Babamla Mesajlaşma", """
< Kombiyi kim 25'e açtı?!
> Ben baba, üşüyoruz :sweat:
< Üşüyen kazak giysin
> Baba dışarısı eksi 3
< Tamam. Bu ayın faturasını da sen ödüyorsun :angry:
> Kombi 20'ye indi baba :smile:
""", """
Кто включил котёл на 25?!
Я, пап, мёрзнем 😅
Кто мёрзнет — пусть наденет свитер
Пап, на улице минус 3
Хорошо. Тогда счёт за этот месяц оплачиваешь ты 😠
Котёл уже на 20, пап 🙂
""")

chat("tr_kayinvalide_pilav", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Pilavı nasıl yapıyorsun?» 🙈 Gelin ve Kayınvalide", """
< Zeynep kızım, pilavı nasıl yapıyorsun?
> Tereyağında şehriyeyi kavuruyorum anne :smile:
< Ben zeytinyağıyla yaparım
> Tamam, öyle de yaparım
< Pirinci de 1 saat ıslatırım
> Tamam anne
< Emre benim pilavımı daha çok sever :smile:
> Emre yanımda. «İkiniz de haklısınız» deyip mutfaktan kaçtı :sweat:
""", """
Зейнеп, доченька, как ты делаешь плов?
Обжариваю вермишель на сливочном масле, мам 🙂
Я делаю на оливковом
Хорошо, могу и так
И рис замачиваю на час
Хорошо, мам
Эмре мой плов любит больше 🙂
Эмре рядом. Сказал «вы обе правы» и сбежал с кухни 😅
""")

chat("tr_babaanne_siri", "Babaannem", "B", "babaanne", "Babaannem: «Telefondaki kadın kim?» 😂 Babaannemle Mesajlaşma", """
< Can, bu telefondaki kadın kim?
> Hangi kadın babaanne?
< Konuşuyorum, cevap veriyor. «Anlamadım» diyor
> O Siri babaanne :smile:
< Ona üç kere «evlen artık» dedim, «anlamadım» dedi
< Aynı sen :angry:
""", """
Джан, кто эта женщина в телефоне?
Какая женщина, бабуль?
Я с ней говорю, она отвечает. Говорит «не поняла»
Это Siri, бабуль 🙂
Я ей три раза сказала «женись уже», она говорит «не поняла»
Прямо как ты 😠
""")

chat("tr_es_ekmek", "Zeynep", "Z", "es", "Zeynep: «Bir ekmek al» 😅 Eşimle Mesajlaşma", """
< Emre, eve gelirken bir ekmek al. Yumurta varsa 6 tane al
> Tamam aşkım
> Geldim :smile:
< Neden 6 ekmek aldın?!
> Yumurta vardı :sweat:
""", """
Эмре, по дороге домой купи хлеб. Если есть яйца — возьми 6
Хорошо, любимая
Я дома 🙂
Почему ты купил 6 хлебов?!
Яйца были 😅
""", jumps={2: 35})

chat("tr_anne_fasulye", "Annem", "A", "anne", "Annem: «Akşam ne yiyelim?» 😂 Annemle Mesajlaşma", """
< Can, akşam ne yiyelim?
> Fark etmez anne :smile:
< Kuru fasulye?
> Olmaz :sweat:
< Mercimek?
> Dün yedik
< Karnıyarık?
> Olur!
< Yok. Kuru fasulye yaptım zaten, sadece sordum :smile:
""", """
Джан, что на ужин?
Без разницы, мам 🙂
Фасоль?
Нет 😅
Чечевичный суп?
Вчера ели
Карныярык?
Давай!
Нет. Фасоль я уже приготовила, просто спросила 🙂
""")

chat("tr_abla_bulusma", "Ablam", "E", "abla", "Ablam: «10 dakika sonra beni ara» 😅 Ablamla Mesajlaşma", """
< Can, 10 dakika sonra beni ara, «acil bir şey var» de
> Neden abla?
< Buluşmadayım, çok sıkıcı :sweat:
> Tamam
> Abla, aradım, açmadın
> Ben de annemi aradım. «Acil durum» dedim :sweat:
< CAN!!!
< Annem kafeye geliyor :angry:
""", """
Джан, через 10 минут позвони мне и скажи «срочное дело»
Зачем, сестра?
Я на свидании, очень скучно 😅
Ладно
Сестра, я позвонил, ты не взяла
Тогда я позвонил маме. Сказал «срочно» 😅
ДЖАН!!!
Мама едет в кафе 😠
""", jumps={4: 10})

chat("tr_baba_yapayzeka", "Babam", "B", "baba", "Babam: «Yapay zekâya sordum» 😅 Babamla Mesajlaşma", """
< Emre, yapay zekâya bir soru sordum
> Ne sordun baba?
< «Oğlum neden babasını aramıyor?» diye
> ...
< Cevap: «Belki meşguldür, siz arayın» dedi
< Arıyorum, aç :smile:
< [call]
""", """
Эмре, я задал вопрос искусственному интеллекту
Что спросил, пап?
«Почему сын не звонит отцу?»
...
Ответ: «Может, занят, позвоните сами»
Звоню, бери трубку 🙂
📞 Пропущенный звонок
""")

chat("tr_kayinvalide_ziyaret", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Cumartesi geliyorum» 🙈 Gelin ve Kayınvalide", """
< Zeynep, cumartesi size geliyorum :smile:
> Hoş gelirsiniz anne :smile:
< Bir gece kalırım
> Tabii
< Belki iki
> Olur...
< Emre'nin dedesi de geliyor, o bir hafta kalır
> Anne, bizim ev 1+1 :sweat:
< Sığarız kızım. Eskiden 8 kişi bir odada kalırdık :smile:
""", """
Зейнеп, в субботу приеду к вам 🙂
Добро пожаловать, мама 🙂
Останусь на ночь
Конечно
Может, на две
Хорошо...
Дедушка Эмре тоже едет, он на неделю
Мама, у нас квартира «1+1» 😅
Поместимся, доченька. Раньше мы ввосьмером в одной комнате жили 🙂
""")

chat("tr_anne_sinav", "Annem", "A", "anne", "Annem: «Sınav sonucu açıklandı mı?» 😅 Annemle Mesajlaşma", """
< Can, sınav sonucu açıklandı mı?
> Açıklandı anne
< Kaç?
> Teyzemin oğlundan 5 puan fazla :love:
< Aferin! Kaç peki?
> 20 :sweat:
< Teyzene söyleme. Ben de söylemem :smile:
""", """
Джан, результаты экзамена объявили?
Объявили, мам
Сколько?
На 5 баллов больше, чем у сына тёти 😍
Молодец! А сколько?
20 😅
Тёте не говори. Я тоже не скажу 🙂
""")

chat("tr_komsu_araba", "Komşu", "K", "komsu", "Komşu: «Yine benim yerime park etmişsiniz» 😠 Komşuyla Mesajlaşma", """
< Komşu, arabanızı yine benim yerime park etmişsiniz :angry:
> Bizim araba garajda ama?
< Beyaz Doğan sizin değil mi?
> Hayır, bizimki gri
< ...
< Doğru, beyaz Doğan benim. Yeni aldım, unuttum :sweat:
""", """
Сосед, вы опять поставили машину на моё место 😠
Но наша машина в гараже?
Белый «Доган» не ваш?
Нет, наша серая
...
Точно, белый «Доган» мой. Только купил, забыл 😅
""")

chat("tr_dede_fal", "Dedem", "D", "dede", "Dedem: «Babaannen fal baktı» 😂 Dedemle Mesajlaşma", """
< Can, babaannen fal baktı
> Ne çıktı dede?
< Yakında para gelecekmiş :money:
> Süper!
< Senin cebinden çıkacakmış. Harçlık ver :smile:
""", """
Джан, бабушка погадала
Что вышло, дедушка?
Скоро придут деньги 💰
Супер!
Выходит, из твоего кармана. Давай карманные 🙂
""")

chat("tr_grup_derbi", "Aile Grubu", "A", "group", "Aile grubu: «Bu akşam derbi var» 😂 Aile Grubu Mesajları", """
<Babam> Bu akşam Galatasaray kazanır, iddiaya var mısın?
<Emre> Fener kazanır baba
<Babam> Kaybeden bulaşık yıkar
<Emre> Anlaştık
<Annem> Bulaşıklar sizi bekliyor, ikinizi de :smile:
<Babam> Neden ikimiz?
<Annem> Maç berabere bitti :smile:
""", """
Папа: Сегодня Галатасарай выиграет, спорим?
Эмре: Фенер выиграет, пап
Папа: Проигравший моет посуду
Эмре: Договорились
Мама: Посуда ждёт вас обоих 🙂
Папа: Почему обоих?
Мама: Матч закончился вничью 🙂
""", jumps={4: 150})

chat("tr_babaanne_sarma", "Babaannem", "B", "babaanne", "Babaannem: «Sarma yaptım, gel» 😂 Babaannemle Mesajlaşma", """
< Can, sarma yaptım, gel
> Babaanne sınav haftası, gelemem
< 200 tane sarma
> Babaanne, çalışmam lazım :sweat:
< Sarma beyne de iyi gelir
> Hangi bilim insanı söylemiş?
< Ben söyledim. 50 yıldır sarma yapıyorum :angry:
""", """
Джан, я сделала сарму, приходи
Бабуль, неделя экзаменов, не могу
200 штук сармы
Бабуль, мне надо учиться 😅
Сарма и для мозга полезна
Какой учёный это сказал?
Я сказала. 50 лет делаю сарму 😠
""")

chat("tr_es_derbi", "Zeynep", "Z", "es", "Zeynep: «Akşam annemlere gidiyoruz» 😅 Eşimle Mesajlaşma", """
< Emre, akşam annemlere gidiyoruz
> Bu akşam derbi var aşkım :sweat:
< Annem senin için karnıyarık yapıyor
> ...
> Saat kaçta?
< 21:00
> Maç da 21:00 :sweat:
< Babam da Fenerli. Televizyon açık olacak :smile:
> Geliyorum! :love:
""", """
Эмре, вечером идём к моим родителям
Сегодня дерби, любимая 😅
Мама делает тебе карныярык
...
Во сколько?
В 21:00
Матч тоже в 21:00 😅
Папа тоже болеет за Фенер. Телевизор будет включён 🙂
Иду! 😍
""")

chat("tr_baba_isik", "Babam", "B", "baba", "Babam: «Odadan çıkarken ışığı kapat» 😂 Babamla Mesajlaşma", """
< Can, odandan çıkarken ışığı kapat
> Kapattım baba
< Kapatmamışsın, elektrik faturası 2 bin lira
> Baba, 3 gündür yurttayım :sweat:
< O zaman ışığı kim açık bıraktı?
< ...
< Tamam, garajdaki benim. Annene söyleme :sweat:
""", """
Джан, выходя из комнаты, выключай свет
Выключил, пап
Не выключил, счёт за свет — 2 тысячи лир
Пап, я уже 3 дня в общежитии 😅
Тогда кто оставил свет?
...
Ладно, это в гараже, мой. Маме не говори 😅
""")

chat("tr_kayinvalide_kedi", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Komşunun gelini bebek bekliyormuş» 🙈 Gelin ve Kayınvalide", """
< Zeynep kızım, komşunun gelini bebek bekliyormuş :love:
> Ne güzel anne :smile:
< Ayşe teyzenin gelini de
> Çok güzel...
< Bizim evde de bebek sesi duymak isterim :smile:
> Anne, size bir kedi yavrusu aldık. Yarın getiriyoruz :smile:
""", """
Зейнеп, доченька, невестка соседки ждёт ребёнка 😍
Как хорошо, мам 🙂
И невестка тёти Айше тоже
Очень хорошо...
Я тоже хочу услышать в нашем доме детский голос 🙂
Мама, мы купили вам котёнка. Завтра привезём 🙂
""")

chat("tr_arkadas_referans", "Kanka", "K", "arkadas", "Kanka: «Seni referans verdim» 😂 Arkadaşla Mesajlaşma", """
< Kanka, iş görüşmesinde seni referans verdim
> Tamam :smile:
< Aradılar mı?
> Aradılar, uzun uzun konuştuk
< Ne dedin?
> Merak etme. İşi bana verdiler :smile:
""", """
Бро, на собеседовании я дал тебя как рекомендателя
Окей 🙂
Звонили?
Звонили, долго разговаривали
Что ты сказал?
Не переживай. Работу дали мне 🙂
""")

chat("tr_baba_sesli", "Babam", "B", "baba", "Babam: 12 dakikalık sesli mesaj 😂 Babamla Mesajlaşma", """
< [voice 12:47]
> Baba, 12 dakika?! Kısaca yazar mısın?
< Kısaca: ben askerdeyken...
> Baba :sweat:
< Tamam. Pazar günü bize gel, mangal var :smile:
""", """
🎤 Голосовое 12:47
Пап, 12 минут?! Можешь коротко написать?
Коротко: когда я был в армии...
Пап 😅
Ладно. В воскресенье приходи, будет мангал 🙂
""")

chat("tr_babaanne_instagram", "Babaannem", "B", "babaanne", "Babaannem: «Instagram'da çok tatlı bir kız var» 😳 Babaannemle Mesajlaşma", """
< Can, Instagram'da Selin diye bir kız var, çok tatlı
> Babaanne... nereden buldun?
< Senin fotoğraflarında vardı. Hepsini beğendim :love:
> Babaanne, o benim eski kız arkadaşım :sweat:
< Ben de ona yazdım: «Torunum seni özlüyor» :smile:
> BABAANNE!!!
""", """
Джан, в Инстаграме есть девушка Селин, такая милая
Бабуль... где ты её нашла?
Она была на твоих фото. Я все лайкнула 😍
Бабуль, это моя бывшая 😅
А я ей написала: «Внук по тебе скучает» 🙂
БАБУЛЬ!!!
""")

chat("tr_es_ruya", "Zeynep", "Z", "es", "Zeynep: «Seninle konuşmuyorum» 😠 Eşimle Mesajlaşma", """
< Emre, seninle konuşmuyorum :angry:
> Ne yaptım?
< Rüyamda başka bir kızla yemek yiyordun
> Aşkım, o bir rüya!
< Rüyamda bile beni çağırmadın :angry:
> Bu akşam nereye istersen oraya gidelim :love:
< Rüyadaki restorana :smile:
""", """
Эмре, я с тобой не разговариваю 😠
Что я сделал?
Во сне ты ужинал с другой девушкой
Любимая, это же сон!
Даже во сне ты меня не позвал 😠
Сегодня вечером пойдём, куда захочешь 😍
В ресторан из сна 🙂
""")

chat("tr_anne_staj", "Annem", "A", "anne", "Annem: «Ben de geliyorum» 😅 Annemle Mesajlaşma", """
< Can, yarın iş görüşmen var mı?
> Evet anne, staj görüşmesi
< Ben de geliyorum
> Anne, olmaz :sweat:
< Neden? Seni ben daha güzel anlatırım
> Anne, görüşme online
< Kameranın arkasında dururum :smile:
""", """
Джан, завтра у тебя собеседование?
Да, мам, на стажировку
Я тоже иду
Мам, нельзя 😅
Почему? Я тебя лучше представлю
Мам, собеседование онлайн
Постою за камерой 🙂
""")

chat("tr_kayinvalide_dizi", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Beni hiç aramıyorsunuz» 🙈 Gelin ve Kayınvalide", """
< Zeynep, beni hiç aramıyorsunuz
> Anne, dün 2 saat konuştuk ya
< Dün dündü :sweat:
> Tamam, akşam ararız
< Akşam olmaz, dizim var
> Dizi bitince?
< Bitince yenisi başlıyor :smile:
> O zaman siz bizi arayın anne :love:
""", """
Зейнеп, вы мне совсем не звоните
Мама, мы же вчера 2 часа говорили
Вчера было вчера 😅
Хорошо, вечером позвоним
Вечером нельзя, у меня сериал
А когда сериал закончится?
Тогда начинается следующий 🙂
Тогда звоните вы нам, мама 😍
""")

chat("tr_taksi", "Taksici", "T", "taksi", "Taksici: «Hangi takımı tutuyorsunuz?» 😂 Taksiciyle Mesajlaşma", """
< Merhaba, ben şoförünüz. Kapıdayım
> Geliyorum :smile:
< Hangi takımı tutuyorsunuz?
> Beşiktaş
< Hmm. Başka taksi çağırın :angry:
> Şaka mı?
< Şaka. Ama radyoda Galatasaray maçı var, sesini kısmam :smile:
""", """
Здравствуйте, я ваш водитель. Я у двери
Иду 🙂
За какую команду болеете?
«Бешикташ»
Хм. Вызывайте другое такси 😠
Шутите?
Шучу. Но по радио матч «Галатасарая», звук не убавлю 🙂
""")

chat("tr_grup_test", "Aile Grubu", "A", "group", "Aile grubu: babamın yeni telefonu 😂 Aile Grubu Mesajları", """
<Babam> Test
<Babam> Test
<Babam> Test test
<Ablam> Baba, yeni telefon mu? :smile:
<Babam> Evet. Mesajlar gidiyor mu?
<Annem> Gidiyor. Ama yanımda oturuyorsun, neden yazıyorsun? :sweat:
<Babam> Test ediyorum :laugh:
""", """
Папа: Тест
Папа: Тест
Папа: Тест тест
Сестра: Пап, новый телефон? 🙂
Папа: Да. Сообщения доходят?
Мама: Доходят. Но ты сидишь рядом со мной, зачем пишешь? 😅
Папа: Тестирую 😂
""")

chat("tr_anne_hindi", "Annem", "A", "anne", "Annem: «Yılbaşında hindi yapalım mı?» 🎄 Annemle Mesajlaşma", """
< Can, yılbaşında hindi yapalım mı?
> Anne, hindi çok pahalı :sweat:
< Haklısın
< Tavuk alırım, «küçük hindi» derim :smile:
> Babam anlar
< Babana gözlüğünü takmamasını söyleriz :smile:
""", """
Джан, на Новый год сделаем индейку?
Мам, индейка очень дорогая 😅
Ты прав
Куплю курицу, скажу «маленькая индейка» 🙂
Папа поймёт
Попросим папу не надевать очки 🙂
""")

chat("tr_grup_piyango", "Aile Grubu", "A", "group", "Aile grubu: «Yılbaşı bileti aldım» 🎄 Aile Grubu Mesajları", """
<Annem> Yılbaşı için piyango bileti aldım :love:
<Babam> Çıkarsa ne yapacağız?
<Ablam> Ben araba alırım
<Emre> Ben ev
> Ben okulu bırakırım :smile:
<Annem> Bilet çeyrek. Çıkarsa herkese birer simit :smile:
""", """
Мама: Купила лотерейный билет на Новый год 😍
Папа: А если выиграем, что будем делать?
Сестра: Я куплю машину
Эмре: Я — квартиру
Я: А я брошу учёбу 🙂
Мама: Билет — четвертушка. Если выиграет — всем по симиту 🙂
""")

chat("tr_dede_yilbasi", "Dedem", "D", "dede", "Dedem: «Yeni yılın kutlu olsun!» 🎄 Dedemle Mesajlaşma", """
< Can, yeni yılın kutlu olsun! :love:
> Dede, daha saat 9 :smile:
< Ben 10'da yatıyorum. Benim yeni yılım 10'da başlıyor
> O zaman senin de yeni yılın kutlu olsun dede!
< Gece 12'de arama beni :angry:
""", """
Джан, с Новым годом! 😍
Дедушка, ещё только 9 🙂
Я в 10 ложусь. У меня Новый год начинается в 10
Тогда и тебя с Новым годом, дедушка!
В полночь мне не звони 😠
""", at=(21, 0))

chat("tr_anne_karekod", "Annem", "A", "anne", "Annem: «Menü yok, masada bir kare var» 😂 Annemle Mesajlaşma", """
< Can, restorandayız, menü yok, masada bir kare var
> Karekod anne, telefonla okut :smile:
< Okuttum, telefon «kamera» diyor
< Fotoğrafını çektim
> Anne, kamerayla bak, link çıkacak
< Boş ver. Garsona «ne güzelse getir» dedik. 40 tabak geldi :sweat:
""", """
Джан, мы в ресторане, меню нет, на столе какой-то квадрат
Это QR-код, мам, отсканируй телефоном 🙂
Отсканировала, телефон пишет «камера»
Я его сфотографировала
Мам, наведи камеру, появится ссылка
Да ладно. Сказали официанту «принесите всё вкусное». Принесли 40 тарелок 😅
""")

chat("tr_baba_harclik", "Babam", "B", "baba", "Babam: «Daha ayın 5'i!» 😅 Babamla Mesajlaşma", """
> Baba, harçlığım bitti :sweat:
< Daha ayın 5'i!
< Ben senin yaşındayken 50 lirayla bir ay geçirirdim
> Baba, o zaman ekmek 25 kuruştu
< ...
< Haklısın. 100 lira yolladım :smile:
> Baba, 100 lira 4 simit :sweat:
""", """
Пап, мои карманные закончились 😅
Ещё только 5-е число!
Когда я был в твоём возрасте, я жил месяц на 50 лир
Пап, тогда хлеб стоил 25 курушей
...
Ты прав. Отправил 100 лир 🙂
Пап, 100 лир — это 4 симита 😅
""")

chat("tr_kayinvalide_eldiven", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Sürpriz! Kapıyı aç» 🙈 Gelin ve Kayınvalide", """
< Zeynep, geldim, kapıyı aç
> Anne, haber vermediniz :sweat:
< Sürpriz! :love:
< Beyaz eldivenimi de getirdim :smile:
> Neden eldiven?
< Kışın elim üşüyor kızım. Sen ne düşündün? :smile:
""", """
Зейнеп, я приехала, открывай
Мама, вы не предупредили 😅
Сюрприз! 😍
И белую перчатку свою взяла 🙂
Зачем перчатка?
Зимой руки мёрзнут, доченька. А ты что подумала? 🙂
""")

chat("tr_komsu_top", "Komşunun oğlu", "K", "komsu", "Komşunun oğlu: «Topumuz balkonunuza düştü» 😂 Komşuyla Mesajlaşma", """
< Abla merhaba, topumuz balkonunuza düştü :sweat:
> Yine mi? Bu hafta 4. kez
< Atabilir misiniz?
> Attım
< Teşekkürler!
< Abla... yine düştü :sweat:
> Gelin, maçı artık bizim balkonda oynayın :smile:
""", """
Тётя, здравствуйте, наш мяч упал к вам на балкон 😅
Опять? Четвёртый раз за неделю
Можете бросить?
Бросила
Спасибо!
Тётя... опять упал 😅
Приходите, играйте матч уже у нас на балконе 🙂
""")

chat("tr_abla_diyet", "Ablam", "E", "abla", "Ablam: «Artık diyetteyim» 😂 Ablamla Mesajlaşma", """
< Can, artık diyetteyim. Bana tatlı getirme
> Tamam abla
< Akşam baklava alacak mısın?
> Hayır, diyettesin ya
< Sadece soruyorum
< Babama al... ben de ona yardım ederim :smile:
""", """
Джан, я теперь на диете. Сладкое мне не приноси
Хорошо, сестра
Вечером пахлаву купишь?
Нет, ты же на диете
Я просто спрашиваю
Купи папе... а я ему помогу 🙂
""")

chat("tr_es_anahtar", "Zeynep", "Z", "es", "Zeynep: «Annen anahtar istedi» 😠 Eşimle Mesajlaşma", """
< Emre, annen evimizin anahtarını istedi :angry:
> Acil durum için aşkım
< Hangi acil durum?
> Mesela... yemek getirmek :smile:
< Dün getirdi. Biz yokken. Buzdolabını da düzenledi :angry:
> Dolmalar güzel miydi bari? :sweat:
""", """
Эмре, твоя мама попросила ключ от нашей квартиры 😠
На экстренный случай, любимая
Какой экстренный случай?
Например... принести еды 🙂
Вчера принесла. Пока нас не было. И холодильник переставила 😠
Долма хоть вкусная была? 😅
""")

chat("tr_arkadas_tasinma", "Kanka", "K", "arkadas", "Kanka: «Cumartesi taşınıyorum» 😅 Arkadaşla Mesajlaşma", """
< Kanka, cumartesi taşınıyorum, yardım eder misin?
> Tabii! Kaçıncı kat?
< 5
> Asansör var mı?
< Var
> Süper :smile:
< Ama bozuk :sweat:
> Kanka, cumartesi ben de şehir dışındayım :sweat:
""", """
Бро, в субботу переезжаю, поможешь?
Конечно! Какой этаж?
5-й
Лифт есть?
Есть
Отлично 🙂
Но сломан 😅
Бро, в субботу я тоже уезжаю из города 😅
""")

chat("tr_babaanne_dizi", "Babaannem", "B", "babaanne", "Babaannem: «Akşam diziyi izledin mi?» 😂 Babaannemle Mesajlaşma", """
< Can, akşam diziyi izledin mi?
> Daha izlemedim babaanne, izleyeceğim
< Ali gitmiyormuş, rüyaymış
> BABAANNE!!!
< Sen sordun ya :smile:
> Ben sormadım!
< Bir de Zehra aslında onun kız kardeşiymiş :smile:
""", """
Джан, вечером смотрел сериал?
Ещё нет, бабуль, посмотрю
Оказалось, Али никуда не уезжает, это был сон
БАБУЛЬ!!!
Ты же спросил 🙂
Я не спрашивал!
А ещё Захра на самом деле его сестра 🙂
""")

chat("tr_grup_tatil", "Aile Grubu", "A", "group", "Aile grubu: «Yazın tatile nereye gidelim?» 😂 Aile Grubu Mesajları", """
<Annem> Yazın tatile nereye gidelim?
<Ablam> Bodrum!
<Emre> Antalya
> Kapadokya :love:
<Babam> Köye gidiyoruz. Biletleri aldım :smile:
<Annem> Herkes sustu :sweat:
""", """
Мама: Куда летом поедем в отпуск?
Сестра: Бодрум!
Эмре: Анталья
Я: Каппадокия 😍
Папа: Едем в деревню. Билеты уже купил 🙂
Мама: Все замолчали 😅
""")

chat("tr_dede_filtre", "Dedem", "D", "dede", "Dedem: görüntülü aramada köpek kulakları 😂 Dedemle Mesajlaşma", """
> Dede, görüntülü aramada kafanda köpek kulakları var :laugh:
< Ne kulağı?
> Filtre açık dede
< Ben de diyorum, herkes neden gülüyor
< Ama kapatmıyorum. Torunlar beni ilk defa bu kadar dinledi :smile:
""", """
Дедушка, на видеозвонке у тебя на голове собачьи уши 😂
Какие уши?
Фильтр включён, дедушка
А я думаю, почему все смеются
Но выключать не буду. Внуки впервые так меня слушают 🙂
""")

chat("tr_baba_mangal", "Babam", "B", "baba", "Babam: «Pazar günü mangal yapıyoruz» 😂 Babamla Mesajlaşma", """
< Pazar günü mangal yapıyoruz, herkes gelsin
> Baba, pazar kar yağacak
< Mangal kar dinlemez
> Baba, eksi 5 derece
< Şemsiye altında yaparız. Şemsiyeyi sen tutarsın :smile:
""", """
В воскресенье делаем мангал, пусть все приходят
Пап, в воскресенье будет снег
Мангалу снег не помеха
Пап, минус 5 градусов
Сделаем под зонтом. Зонт держишь ты 🙂
""")

chat("tr_kayinvalide_kazak", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Ördüğüm kazağı neden giymiyor?» 🙈 Gelin ve Kayınvalide", """
< Zeynep, Emre'ye ördüğüm kazağı neden giymiyor?
> Giyiyor anne, evde giyiyor :smile:
< Fotoğraf at
> [photo]
< Bu kazak değil, köpeğinizin yatağı :angry:
> Köpek çok seviyor anne :sweat:
""", """
Зейнеп, почему Эмре не носит свитер, который я связала?
Носит, мама, дома носит 🙂
Пришли фото
📷 Фото
Это не свитер, это лежанка вашей собаки 😠
Собаке очень нравится, мама 😅
""")

chat("tr_grup_netflix", "Aile Grubu", "A", "group", "Aile grubu: «Netflix şifresini kim değiştirdi?!» 😂 Aile Grubu Mesajları", """
<Ablam> Netflix şifresini kim değiştirdi?!
<Emre> Ben değil
<Annem> Ben şifreyi bilmem bile
<Babam> Ben değiştirdim. Hesap benim kartımda :smile:
<Ablam> Baba, yeni şifre ne?
<Babam> Şifre: «Hafta sonu bizi ziyaret edin» :smile:
""", """
Сестра: Кто сменил пароль от Netflix?!
Эмре: Не я
Мама: Я пароль даже не знаю
Папа: Я сменил. Аккаунт на моей карте 🙂
Сестра: Пап, какой новый пароль?
Папа: Пароль: «Приезжайте к нам на выходных» 🙂
""")

# Очередь: сначала самые широкие (мама и еда, папа и счета, свекровь, бабушка); новогодние — на 29–31.12
# (20.12 — до 3 роликов, дальше по 3 в день; «Dedem: Yeni yılın kutlu olsun» — 31.12 в 21:00, время совпадает).
ORDER = [
    "tr_anne_yemek", "tr_baba_kombi", "tr_kayinvalide_pilav",                               # 20.12
    "tr_babaanne_siri", "tr_es_ekmek", "tr_anne_fasulye",                                   # 21.12
    "tr_abla_bulusma", "tr_baba_yapayzeka", "tr_kayinvalide_ziyaret",                       # 22.12
    "tr_anne_sinav", "tr_grup_derbi", "tr_babaanne_instagram",                              # 23.12
    "tr_es_ruya", "tr_baba_harclik", "tr_kayinvalide_dizi",                                 # 24.12
    "tr_dede_fal", "tr_grup_test", "tr_babaanne_sarma",                                     # 25.12
    "tr_es_anahtar", "tr_baba_isik", "tr_kayinvalide_kedi",                                 # 26.12
    "tr_anne_staj", "tr_arkadas_referans", "tr_baba_sesli",                                 # 27.12
    "tr_komsu_araba", "tr_es_derbi", "tr_anne_karekod",                                     # 28.12
    "tr_kayinvalide_eldiven", "tr_anne_hindi", "tr_taksi",                                  # 29.12
    "tr_babaanne_dizi", "tr_grup_piyango", "tr_abla_diyet",                                 # 30.12
    "tr_kayinvalide_kazak", "tr_baba_mangal", "tr_dede_yilbasi",                            # 31.12
    "tr_grup_netflix", "tr_komsu_top", "tr_dede_filtre",                                    # 01.01
    "tr_arkadas_tasinma", "tr_grup_tatil",                                                  # 02.01
]
assert sorted(ORDER) == sorted(CHATS), set(CHATS) ^ set(ORDER)
