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

# ───────────── партия 2 (22.12.2026) ─────────────

chat("tr_anne_cay", "Annem", "A", "anne", "Annem: «Çay demledim, gel» 😂 Annemle Mesajlaşma", """
< Oğlum çay demledim, gel
> Anne ben İstanbul'dayım
< Biliyorum
< Çay 4 saat sonra hazır olur, yola çık :smile:
""", """
— Сынок, я заварила чай, приходи
— Мам, я в Стамбуле
— Знаю
— Чай будет готов через 4 часа, выезжай 🙂
""")

chat("tr_baba_fatura", "Babam", "B", "baba", "Babam: «Doğalgaz faturası geldi» 😂 Babamla Mesajlaşma", """
< Doğalgaz faturası geldi
> Ne kadar?
< Söylemiyorum, sen otur
> Baba ben oturuyorum
< Şimdi kalk, kombiyi 18'e indir :angry:
""", """
— Пришёл счёт за газ
— Сколько?
— Не скажу, ты сядь
— Пап, я сижу
— А теперь встань и убавь котёл до 18 😠
""")

chat("tr_kayinvalide_tuz", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Yemeğin tuzu az olmuş» 🙈 Gelin ve Kayınvalide", """
< Kızım dünkü yemeğin tuzu az olmuş
> Anneciğim o yemeği Emre yaptı
< ...
< Ama çok sağlıklı olmuş :love:
""", """
— Доченька, во вчерашней еде мало соли
— Мама, эту еду готовил Эмре
— ...
— Но очень полезно получилось 😍
""")

chat("tr_babaanne_whatsapp_durum", "Babaannem", "B", "babaanne", "Babaannem: «Durumuma baktın mı?» 😂 Babaannemle Mesajlaşma", """
< Can, durumuma baktın mı?
> Hangi durum babaanne?
< WhatsApp durumu. 47 tane çiçek resmi koydum
> Hepsine baktım :love:
< Yalan. Sadece 3 kişi baktı, sen yoksun :eyes:
""", """
— Джан, ты смотрел мой статус?
— Какой статус, бабушка?
— Статус в WhatsApp. Я поставила 47 фото цветов
— Все посмотрел 😍
— Неправда. Посмотрели всего 3 человека, тебя нет 👀
""")

chat("tr_es_kargo", "Zeynep", "Z", "es", "Zeynep: «Kapıya bir kargo geldi» 😅 Eşimle Mesajlaşma", """
< Kapıya bir kargo geldi
> Benim değil
< Üstünde senin adın var
> Benim değil, oltanın
< Olta kendini mi sipariş etti? :eyes:
> Etti. Ben sadece ödedim :sweat:
""", """
— К двери пришла посылка
— Не моя
— На ней твоё имя
— Не моя, это удочка
— Удочка сама себя заказала? 👀
— Заказала. Я только оплатил 😅
""")

chat("tr_anne_simit", "Annem", "A", "anne", "Annem: «Simit al gel» 😂 Annemle Mesajlaşma", """
< Gelirken 2 simit al
> Aldım
< Neden 1 tane getirdin?
> Yolda biri bitti :sweat:
< Biri yolda mı bitti, yoksa sen mi bitirdin? :angry:
""", """
— Купи 2 симита по дороге
— Купил
— Почему принёс один?
— Один по дороге закончился 😅
— Он сам закончился, или ты его закончил? 😠
""")

chat("tr_grup_yilbasi_kim", "Aile grubu", "A", "group", "Aile grubu: «Yılbaşı kimde?» 🎄 Aile Grubu Mesajları", """
<Annem> Yılbaşı kimde toplanıyoruz?
<Ablam> Bende olmaz, ev küçük
<Emre> Bizde olmaz, Zeynep'in annesi geliyor
> Bende de olmaz, ben öğrenciyim
<Annem> O zaman hepiniz bizde. Herkes bir yemek getirsin :angry:
""", """
Мама: У кого собираемся на Новый год?
Сестра: У меня нельзя, квартира маленькая
Эмре: У нас нельзя, приезжает мама Зейнеп
— У меня тоже нельзя, я студент
Мама: Тогда все у нас. Каждый принесёт по блюду 😠
""")

chat("tr_baba_galatasaray", "Babam", "B", "baba", "Babam: «Maçı izliyor musun?» 😂 Babamla Mesajlaşma", """
< Maçı izliyor musun?
> Evet baba
< Gol oldu mu?
> Baba sen statta değil misin?
< Evet ama sucuk ekmek sırasındayım :sweat:
""", """
— Матч смотришь?
— Да, пап
— Гол был?
— Пап, ты же на стадионе?
— Да, но я в очереди за хлебом с суджуком 😅
""")

chat("tr_dede_bayram_harclik", "Dedem", "D", "dede", "Dedem: «Sana harçlık gönderdim» ❤️ Dedemle Mesajlaşma", """
< Can'ım sana harçlık gönderdim
> Sağ ol dedeciğim! :love:
< 20 lira
> ...
< 1995'te çok paraydı :smile:
""", """
— Джан, я отправил тебе карманные
— Спасибо, дедушка! 😍
— 20 лир
— ...
— В 1995-м это были большие деньги 🙂
""")

chat("tr_arkadas_mac", "Kanka", "K", "arkadas", "Kanka: «Maçı bizde izleyelim» 😂 Arkadaşla Mesajlaşma", """
< Akşam maçı bizde izleyelim
> Olur, ne getireyim?
< Cips, kola, çekirdek
> Sen ne yapacaksın?
< Ben evi vereceğim :smile:
""", """
— Вечером смотрим матч у нас
— Давай, что принести?
— Чипсы, колу, семечки
— А ты что сделаешь?
— Я предоставлю дом 🙂
""")

chat("tr_anne_zam", "Annem", "A", "anne", "Annem: «Zam gelmiş» 😂 Annemle Mesajlaşma", """
< Oğlum her şeye zam gelmiş
> Evet anne
< Sana zam geldi mi?
> Gelmedi
< O zaman ben sana yemek göndereyim :love:
""", """
— Сынок, всё подорожало
— Да, мам
— А тебе зарплату подняли?
— Нет
— Тогда я тебе еду пришлю 😍
""")

chat("tr_babaanne_dizi_oyuncu", "Babaannem", "B", "babaanne", "Babaannem: «Dizideki oğlan evlendi mi?» 😂 Babaannemle Mesajlaşma", """
< Can, dizideki o yakışıklı oğlan gerçekte evli mi?
> Bilmiyorum babaanne
< Bir bak internette
> Neden?
< Ablana söyleyeceğim :smile:
""", """
— Джан, этот красавчик из сериала в жизни женат?
— Не знаю, бабушка
— Посмотри в интернете
— Зачем?
— Скажу твоей сестре 🙂
""")

chat("tr_es_spor", "Zeynep", "Z", "es", "Zeynep: «Spor salonuna yazıldım» 😂 Eşimle Mesajlaşma", """
< Spor salonuna yazıldım
> Harika! Ne zaman başlıyorsun?
< Pazartesi
> Hangi pazartesi?
< Önemli değil, para ödendi :sweat:
""", """
— Я записалась в спортзал
— Отлично! Когда начинаешь?
— В понедельник
— В какой понедельник?
— Неважно, деньги заплачены 😅
""")

chat("tr_komsu_gurultu", "Komşu", "K", "komsu", "Komşu: «Gece matkap mı çalışıyor?» 😠 Komşuyla Mesajlaşma", """
< Gece 11'de matkap mı çalışıyor?
> Hayır, kocam horluyor
< Tamam, kusura bakmayın
< Bir dahaki sefere duvara halı asın :sweat:
""", """
— В 11 ночи дрель работает?
— Нет, муж храпит
— Ладно, извините
— В следующий раз повесьте ковёр на стену 😅
""")

chat("tr_baba_tamir", "Babam", "B", "baba", "Babam: «Musluğu tamir ettim» 😂 Babamla Mesajlaşma", """
< Mutfaktaki musluğu tamir ettim
> Helal baba!
< Ama şimdi banyodaki akıyor :sweat:
> Nasıl?
< Bilmiyorum. Su da bilmiyor :smile:
""", """
— Я починил кран на кухне
— Молодец, пап!
— Но теперь течёт в ванной 😅
— Как так?
— Не знаю. Вода тоже не знает 🙂
""")

chat("tr_anne_kiz_bul", "Annem", "A", "anne", "Annem: «Sana bir kız buldum» 🙈 Annemle Mesajlaşma", """
< Can, sana bir kız buldum
> Anne ben 20 yaşındayım, öğrenciyim
< Çok iyi yemek yapıyormuş
> Anne...
< Tamam, kızı değil, yemeğini getireyim :smile:
""", """
— Джан, я нашла тебе девушку
— Мам, мне 20, я студент
— Говорят, очень хорошо готовит
— Мам...
— Ладно, не девушку — её еду принесу 🙂
""")

chat("tr_kayinvalide_tarif", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Tarifi vereyim mi?» 🙈 Gelin ve Kayınvalide", """
> Anneciğim sarmanız çok güzeldi, tarifini verir misiniz?
< Tabii kızım
< Pirinç, salça, baharat
> Ne kadar?
< Göz kararı :smile:
> Benim gözüm o kadar tecrübeli değil :sweat:
""", """
— Мама, ваша сарма была очень вкусной, дадите рецепт?
— Конечно, доченька
— Рис, томатная паста, специи
— Сколько?
— На глаз 🙂
— Мой глаз не такой опытный 😅
""")

chat("tr_es_yildonumu", "Zeynep", "Z", "es", "Zeynep: «Bugün ne günü biliyor musun?» 😅 Eşimle Mesajlaşma", """
< Bugün ne günü biliyor musun?
> Salı?
< Bir daha düşün :angry:
> Evlilik yıldönümümüz! Tabii ki! Mutlu salılar :love:
""", """
— Знаешь, какой сегодня день?
— Вторник?
— Подумай ещё 😠
— Годовщина свадьбы! Конечно! Счастливого вторника 😍
""")

chat("tr_abla_cocuk", "Ablam", "E", "abla", "Ablam: «Çocuklara 1 saat bakar mısın?» 😅 Ablamla Mesajlaşma", """
< Can, çocuklara 1 saat bakar mısın?
> Tamam abla
< Kapındayız
> Zaten kapıda mıydınız?! :eyes:
< Hayır yanlışlıkla 3 saattir buradayız :smile:
""", """
— Джан, присмотришь за детьми час?
— Хорошо, сестра
— Мы у твоей двери
— Вы уже были у двери?! 👀
— Нет, мы тут случайно уже 3 часа 🙂
""")

chat("tr_taksi_yol", "Taksici", "T", "taksi", "Taksici: «Kestirmeden gidelim» 😂 Taksiciyle Mesajlaşma", """
< Abi kestirmeden gidelim mi?
> Olur
< 40 dakikadır kestirmedeyiz
> Ne kadar kaldı?
< Kestirmeyi ben de ilk defa görüyorum :sweat:
""", """
— Брат, поедем коротким путём?
— Давай
— Мы 40 минут едем коротким путём
— Сколько осталось?
— Я этот короткий путь тоже первый раз вижу 😅
""")

chat("tr_babaanne_alarm", "Babaannem", "B", "babaanne", "Babaannem: «Alarm kurdum» 😂 Babaannemle Mesajlaşma", """
< Can, telefona alarm kurdum
> Aferin babaanne!
< Ama nasıl susturulur?
> Neden?
< Sabah 5'ten beri çalıyor, dedeni uyandırdı :sweat:
""", """
— Джан, я поставила будильник на телефоне
— Молодец, бабушка!
— А как его выключить?
— А что?
— Звонит с 5 утра, деда разбудил 😅
""")

chat("tr_arkadas_borc", "Kanka", "K", "arkadas", "Kanka: «Borcu yarın veririm» 😂 Arkadaşla Mesajlaşma", """
> Kanka 500 lirayı ne zaman vereceksin?
< Maaş yatınca
> Maaşın yattı, gördüm, Instagram'da yeni ayakkabı var
< Ayakkabı borç değil, ihtiyaç :sweat:
""", """
— Братан, когда вернёшь 500 лир?
— Когда придёт зарплата
— Зарплата пришла, я видел, в Инстаграме новые кроссовки
— Кроссовки — не долг, а необходимость 😅
""")

chat("tr_anne_kazak_buyuk", "Annem", "A", "anne", "Annem: «Sana kazak aldım» ❤️ Annemle Mesajlaşma", """
< Sana kazak aldım
> Sağ ol anne! Beden?
< XXL
> Anne ben M giyiyorum
< Büyürsün :love:
> Anne ben 28 yaşındayım :sweat:
""", """
— Я купила тебе свитер
— Спасибо, мам! Размер?
— XXL
— Мам, я ношу M
— Вырастешь 😍
— Мам, мне 28 😅
""")

chat("tr_abla_davet", "Ablam", "E", "abla", "Ablam: «Düğüne kiminle geliyorsun?» 😅 Ablamla Mesajlaşma", """
< Can, düğüne kiminle geliyorsun?
> Tek başıma
< İyi
< Annem senin masana bir kız oturtmuş :eyes:
> Abla, beni kurtar :sweat:
""", """
— Джан, с кем идёшь на свадьбу?
— Один
— Хорошо
— Мама посадила за твой стол девушку 👀
— Сестра, спаси меня 😅
""")

chat("tr_baba_yazi", "Babam", "B", "baba", "Babam: «Telefondaki yazılar büyüdü» 😂 Babamla Mesajlaşma", """
< Oğlum telefondaki yazılar çok büyüdü
> Ayarlardan küçültürsün baba
< Küçülttüm
> Şimdi nasıl?
< Şimdi bir ekranda 3 harf var :sweat:
""", """
— Сынок, на телефоне буквы стали очень большие
— Уменьшишь в настройках, пап
— Уменьшил
— И как теперь?
— Теперь на экране 3 буквы 😅
""")

chat("tr_grup_teyze", "Aile grubu", "A", "group", "Aile grubu: «Teyzeyi kim arayacak?» 😂 Aile Grubu Mesajları", """
<Annem> Teyzenizi bayramda kim aradı?
<Ablam> Ben işteydim
<Emre> Ben yoldaydım
> Ben sınavdaydım
<Babaannem> Ben aradım. Bir hafta bize kalmaya geliyor :eyes:
""", """
Мама: Кто звонил тёте на праздник?
Сестра: Я была на работе
Эмре: Я был в дороге
— А у меня был экзамен
Бабушка: Я позвонила. Она едет к нам на неделю 👀
""")

chat("tr_dede_selfie", "Dedem", "D", "dede", "Dedem: «Selfie çektim» 😂 Dedemle Mesajlaşma", """
< Can, selfie çektim [photo]
> Dede sadece alnın görünüyor
< En güzel yerim orası :smile:
""", """
— Джан, я сделал селфи 📷 Фото
— Дедушка, видно только лоб
— Это моё самое красивое место 🙂
""")

chat("tr_kayinvalide_dolma", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Size dolma getirdim» 🙈 Gelin ve Kayınvalide", """
< Kızım size dolma getirdim, kapıdayım
> Anneciğim biz de sizin kapınızdayız
< Neden?
> Size börek getirdik :sweat:
""", """
— Доченька, я принесла вам долму, стою у двери
— Мама, а мы у вашей двери
— Зачем?
— Мы вам бёрек принесли 😅
""")

chat("tr_anne_bulasik", "Annem", "A", "anne", "Annem: «Bulaşık makinesi bozuldu» 😂 Annemle Mesajlaşma", """
< Oğlum bulaşık makinesi bozuldu
> Yenisini alalım mı?
< Gerek yok
> Nasıl yıkıyorsunuz?
< Artık bulaşık makinesi baban :smile:
""", """
— Сынок, посудомойка сломалась
— Купим новую?
— Не нужно
— А как моете?
— Теперь посудомойка — твой папа 🙂
""")

chat("tr_baba_bardak", "Babam", "B", "baba", "Babam: «Çay bardağımı kim kırdı?» 😠 Babamla Mesajlaşma", """
< Benim çay bardağımı kim kırdı?
> Kazara oldu baba
< O bardak 1987'den kalmaydı
> Eskiydi zaten
< Senden eskiydi. Ve daha az sorun çıkarıyordu :angry:
""", """
— Кто разбил мой стакан для чая?
— Случайно вышло, пап
— Этот стакан был с 1987 года
— Он и так был старый
— Он был старше тебя. И проблем от него было меньше 😠
""")

chat("tr_kayinvalide_cay", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Bu çay mı?» 🙈 Gelin ve Kayınvalide", """
< Kızım dün demlediğin çay çok açıktı
> Anneciğim ben açık severim
< O çay değildi
< Elma suyuydu :angry:
""", """
— Доченька, вчерашний чай, что ты заварила, был очень светлый
— Мама, я люблю светлый
— Это был не чай
— Это был яблочный сок 😠
""")

chat("tr_babaanne_kolonya", "Babaannem", "B", "babaanne", "Babaannem: «Telefonuna kolonya sürdüm» 😂 Babaannemle Mesajlaşma", """
< Can, telefonunu kolonyayla sildim, mikrop kalmadı
> Teşekkürler babaanne
< Ama şimdi açılmıyor
> ...
< Temiz ama :smile:
""", """
— Джан, протёрла твой телефон одеколоном, микробов не осталось
— Спасибо, бабушка
— Но теперь он не включается
— ...
— Зато чистый 🙂
""")

chat("tr_baba_ugurlu_mont", "Babam", "B", "baba", "Babam: «Derbiye iki bilet aldım» 😂 Babamla Mesajlaşma", """
< Derbiye iki bilet aldım
> Süper baba! Beraber mi gidiyoruz?
< Hayır
> Diğeri kimin?
< Uğurlu montumun. Onsuz kazanamıyoruz :sweat:
""", """
— Я купил два билета на дерби
— Супер, пап! Идём вместе?
— Нет
— А второй чей?
— Моей счастливой куртки. Без неё мы не выигрываем 😅
""")

chat("tr_anne_nazar", "Annem", "A", "anne", "Annem: «Nazar boncuğunu taktın mı?» 😂 Annemle Mesajlaşma", """
> Anne sınavı geçtim!
< Gördün mü, nazar boncuğu işe yaradı
> Anne 3 hafta çalıştım
< Boncuk sayesinde çalıştın :smile:
""", """
— Мам, я сдал экзамен!
— Видишь, назар помог
— Мам, я 3 недели занимался
— Благодаря назару и занимался 🙂
""")

chat("tr_es_kayinpeder", "Zeynep", "Z", "es", "Zeynep: «Baban beni 9 kere aradı» 😅 Eşimle Mesajlaşma", """
< Baban beni 9 kere aradı
> Bir şey mi oldu?
< Görüntülü aramayı öğreniyormuş
> Öğrendi mi?
< Hayır. Ama 9 kere tavanını gördüm :sweat:
""", """
— Твой папа звонил мне 9 раз
— Что-то случилось?
— Учится делать видеозвонки
— Научился?
— Нет. Но я 9 раз видела его потолок 😅
""")

chat("tr_arkadas_halay", "Kanka", "K", "arkadas", "Kanka: «Düğünde halayı sen çekeceksin» 😂 Arkadaşla Mesajlaşma", """
< Düğünde halayı sen çekeceksin
> Ben halay bilmiyorum
< Merak etme
< Mendili salla, gerisini mendil yapar :smile:
""", """
— На свадьбе халай ведёшь ты
— Я не умею танцевать халай
— Не волнуйся
— Маши платком, остальное платок сделает 🙂
""")

chat("tr_komsu_manti", "Komşu", "K", "komsu", "Komşu: «Ne pişiriyorsunuz?» 😂 Komşuyla Mesajlaşma", """
< Ne pişiriyorsunuz, kokusu bize geliyor
> Mantı
< Tamam
< Kaşıklarımızı alıp geliyoruz :smile:
""", """
— Что вы готовите, запах до нас доходит
— Манты
— Хорошо
— Берём ложки и идём 🙂
""")

chat("tr_dede_gazete", "Dedem", "D", "dede", "Dedem: «Gazete nerede?» 😂 Dedemle Mesajlaşma", """
< Can, bugünkü gazete gelmedi
> Dede, haberleri telefondan oku
< Okurum da
< Telefona balık sarılmıyor :smile:
""", """
— Джан, сегодняшняя газета не пришла
— Дедушка, читай новости в телефоне
— Читать-то прочитаю
— Но в телефон рыбу не завернёшь 🙂
""")

chat("tr_baba_otopark", "Babam", "B", "baba", "Babam: «Arabayı nereye park ettim?» 😅 Babamla Mesajlaşma", """
< Oğlum AVM'de arabayı nereye park ettiğimi unuttum
> Fotoğraf çekmedin mi?
< Çektim
> Nerede o zaman?
< Arabanın fotoğrafını çektim, yerinin değil :sweat:
""", """
— Сынок, забыл, где припарковал машину в торговом центре
— Ты не сфотографировал?
— Сфотографировал
— Тогда где она?
— Я сфотографировал машину, а не место 😅
""")

chat("tr_anne_saklama_kabi", "Annem", "A", "anne", "Annem: «Saklama kabımı getir» 😂 Annemle Mesajlaşma", """
< Oğlum geçen ay yemek gönderdiğim kap nerede?
> Bende anne
< Getir
> Hemen getiriyorum
< Boş getirme ama :smile:
""", """
— Сынок, где контейнер, в котором я в прошлом месяце передала еду?
— У меня, мам
— Принеси
— Сейчас принесу
— Только пустым не приноси 🙂
""")

chat("tr_es_maas", "Zeynep", "Z", "es", "Zeynep: «Maaş yattı mı?» 😅 Eşimle Mesajlaşma", """
< Maaş yattı mı?
> Yattı
< Akşam AVM'ye gidiyoruz
> Kira, faturalar, kart... Maaş gitti bile :sweat:
< O zaman AVM'ye sadece bakmaya gidiyoruz :smile:
""", """
— Зарплата пришла?
— Пришла
— Вечером идём в торговый центр
— Аренда, счета, карта... Зарплата уже ушла 😅
— Тогда идём в торговый центр просто посмотреть 🙂
""")

chat("tr_abla_kedi_isim", "Ablam", "E", "abla", "Ablam: «Kediye isim bul» 😂 Ablamla Mesajlaşma", """
< Can, yeni kedimize isim bul
> Muhallebi
< Güzel ama geç kaldın
> Babam ne koydu?
< «Cimbom» :sweat:
""", """
— Джан, придумай имя нашей новой кошке
— Мухаллеби
— Красиво, но ты опоздал
— Папа как назвал?
— «Цимбом» 😅
""")

chat("tr_kayinvalide_perde", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Perdeleri ne zaman yıkadın?» 🙈 Gelin ve Kayınvalide", """
< Kızım perdeleri ne zaman yıkadın?
> Geçen hafta anneciğim
< Görüntülü aramada toz görünüyor :eyes:
> Anneciğim o kameranın tozu :sweat:
""", """
— Доченька, когда ты стирала шторы?
— На прошлой неделе, мама
— По видеосвязи видно пыль 👀
— Мама, это пыль на камере 😅
""")

chat("tr_baba_tavla", "Babam", "B", "baba", "Babam: «Tavlada seni yendim» 😂 Babamla Mesajlaşma", """
> Baba 5 el üst üste kazandım :smile:
< Ben sana yedirdim
> 5 el mi?
< Ben iyi bir babayım :smile:
""", """
— Пап, я выиграл 5 партий подряд 🙂
— Это я тебе поддался
— 5 партий?
— Я хороший отец 🙂
""")

chat("tr_es_kedi_koltuk", "Zeynep", "Z", "es", "Zeynep: «Kedi yine senin koltuğunda» 😂 Eşimle Mesajlaşma", """
< Kedi yine senin koltuğunda uyuyor
> Kaldır onu
< Kaldıramam, çok tatlı uyuyor :love:
> Ben nereye oturacağım?
< Yere :smile:
""", """
— Кот опять спит в твоём кресле
— Подними его
— Не могу, он так мило спит 😍
— А я куда сяду?
— На пол 🙂
""")

chat("tr_babaanne_bir_bir", "Babaannem", "B", "babaanne", "Babaannem: «1 alana 1 bedava» 😂 Babaannemle Mesajlaşma", """
< Can, markette 1 alana 1 bedava deterjan vardı
> Kaç tane aldın babaanne?
< 10 alana 10 bedava :smile:
> Babaanne evde 20 deterjan mı var?!
< 2030'a kadar yeter :smile:
""", """
— Джан, в магазине была акция на порошок: 1+1
— Сколько ты взяла, бабушка?
— 10+10 🙂
— Бабушка, дома 20 пачек порошка?!
— До 2030 года хватит 🙂
""")

chat("tr_baba_harclik_simit", "Babam", "B", "baba", "Babam: «Sana 100 lira harçlık» 😂 Babamla Mesajlaşma", """
< Can, sana 100 lira harçlık gönderdim
> Sağ ol baba
> Baba 100 lirayla 3 simit alınıyor :sweat:
< O zaman 3 simit al
< Birini bana getir :smile:
""", """
— Джан, отправил тебе 100 лир карманных
— Спасибо, пап
— Пап, на 100 лир можно купить 3 симита 😅
— Тогда купи 3 симита
— Один принеси мне 🙂
""")

chat("tr_kayinvalide_zayif", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Emre zayıflamış» 🙈 Gelin ve Kayınvalide", """
< Kızım Emre zayıflamış
> Diyete başladı anneciğim
< Diyet mi?
< Yarın 3 kilo köfte gönderiyorum :angry:
""", """
— Доченька, Эмре похудел
— Он сел на диету, мама
— На диету?
— Завтра отправляю 3 кило кёфте 😠
""")

chat("tr_anne_iade", "Annem", "A", "anne", "Annem: «Ayakkabı küçük geldi» 😂 Annemle Mesajlaşma", """
< Oğlum internetten ayakkabı aldım, küçük geldi
> İade edelim anne
< Uğraşma
< Komşunun kızına verdim, o da bana kek yaptı :smile:
""", """
— Сынок, купила обувь в интернете, оказалась мала
— Давай вернём, мам
— Не возись
— Отдала дочке соседки, а она мне испекла кекс 🙂
""")

chat("tr_es_tatil", "Zeynep", "Z", "es", "Zeynep: «Bu yaz tatile gidelim» 😅 Eşimle Mesajlaşma", """
< Bu yaz tatile gidelim
> Olur! Nereye?
< Annemlere
> Bu tatil değil :sweat:
< Annem öyle duymasın :angry:
""", """
— Этим летом поедем в отпуск
— Давай! Куда?
— К моей маме
— Это не отпуск 😅
— Только чтобы мама этого не слышала 😠
""")

chat("tr_dede_kahvehane", "Dedem", "D", "dede", "Dedem: «Kahvehanedeyim» 😂 Dedemle Mesajlaşma", """
< Can, kahvehanedeyim, babaannene söyleme
> Neden?
< Pazara gidiyorum dedim
> Ne aldın pazardan?
< Okey'de 3 el kazandım. Domates almayı unuttum :sweat:
""", """
— Джан, я в кофейне, бабушке не говори
— Почему?
— Я сказал, что иду на рынок
— А что купил на рынке?
— Выиграл 3 партии в окей. Помидоры купить забыл 😅
""")

chat("tr_komsu_wifi_isim", "Komşu", "K", "komsu", "Komşu: «Wi-Fi adınızı değiştirin» 😂 Komşuyla Mesajlaşma", """
< Wi-Fi'nizin adını değiştirir misiniz?
> Neden?
< «Komşu şifreyi sorma» yazıyor
> E?
< Ben sormadım, oğlum sordu :sweat:
""", """
— Не могли бы вы переименовать ваш Wi-Fi?
— Почему?
— Там написано «Сосед, не спрашивай пароль»
— И что?
— Я не спрашивал, это сын спросил 😅
""")

chat("tr_anne_nokta", "Annem", "A", "anne", "Annem: «Sesin kötü geliyor» ❤️ Annemle Mesajlaşma", """
< Oğlum sesin kötü geliyor, iyi misin?
> Anne mesaj yazıyoruz
< Olsun, yazından anladım :love:
> Nasıl?
< Nokta koymuşsun. Sen hiç nokta koymazsın :eyes:
""", """
— Сынок, голос у тебя какой-то плохой, всё хорошо?
— Мам, мы же переписываемся
— Неважно, по тексту поняла 😍
— Как?
— Ты поставил точку. Ты никогда не ставишь точку 👀
""")

chat("tr_arkadas_kahve", "Kanka", "K", "arkadas", "Kanka: «Kahve ısmarlarım» 😂 Arkadaşla Mesajlaşma", """
< Akşam çıkalım, kahve benden
> Süper!
< Ama ben cüzdanı unuttum
> Daha buluşmadık bile :eyes:
< Önceden haber veriyorum :smile:
""", """
— Вечером выйдем, кофе с меня
— Супер!
— Но я забыл кошелёк
— Мы ещё даже не встретились 👀
— Заранее предупреждаю 🙂
""")

chat("tr_grup_ev_isleri", "Aile grubu", "A", "group", "Aile grubu: «Bulaşığı kim yıkayacak?» 😂 Aile Grubu Mesajları", """
<Annem> Bu akşam bulaşığı kim yıkıyor?
<Ablam> Benim derslerim var
> Benim de
<Babam> Benim de
<Annem> Babanın dersi ne?
<Babam> Maç dersi :smile:
""", """
Мама: Кто сегодня вечером моет посуду?
Сестра: У меня уроки
— У меня тоже
Папа: И у меня
Мама: А у папы какие уроки?
Папа: Урок футбола 🙂
""")

chat("tr_es_yemek_deneme", "Zeynep", "Z", "es", "Zeynep: «Yeni tarif denedim» 😅 Eşimle Mesajlaşma", """
< Yeni bir tarif denedim, akşam yiyeceğiz :love:
> Ne yaptın?
< Bilmiyorum
> Nasıl bilmiyorsun?
< Tarifteki fotoğrafa hiç benzemedi :sweat:
""", """
— Я попробовала новый рецепт, вечером едим 😍
— Что приготовила?
— Не знаю
— Как не знаешь?
— На фото в рецепте было совсем не похоже 😅
""")


ORDER += ['tr_anne_cay', 'tr_baba_fatura', 'tr_kayinvalide_tuz', 'tr_babaanne_whatsapp_durum', 'tr_es_kargo', 'tr_anne_simit', 'tr_grup_yilbasi_kim', 'tr_baba_galatasaray', 'tr_dede_bayram_harclik', 'tr_arkadas_mac', 'tr_anne_zam', 'tr_babaanne_dizi_oyuncu', 'tr_es_spor', 'tr_komsu_gurultu', 'tr_baba_tamir', 'tr_anne_kiz_bul', 'tr_kayinvalide_tarif', 'tr_es_yildonumu', 'tr_abla_cocuk', 'tr_taksi_yol', 'tr_babaanne_alarm', 'tr_arkadas_borc', 'tr_anne_kazak_buyuk', 'tr_abla_davet', 'tr_baba_yazi', 'tr_grup_teyze', 'tr_dede_selfie', 'tr_kayinvalide_dolma', 'tr_anne_bulasik', 'tr_baba_bardak', 'tr_kayinvalide_cay', 'tr_babaanne_kolonya', 'tr_baba_ugurlu_mont', 'tr_anne_nazar', 'tr_es_kayinpeder', 'tr_arkadas_halay', 'tr_komsu_manti', 'tr_dede_gazete', 'tr_baba_otopark', 'tr_anne_saklama_kabi', 'tr_es_maas', 'tr_abla_kedi_isim', 'tr_kayinvalide_perde', 'tr_baba_tavla', 'tr_es_kedi_koltuk', 'tr_babaanne_bir_bir', 'tr_baba_harclik_simit', 'tr_kayinvalide_zayif', 'tr_anne_iade', 'tr_es_tatil', 'tr_dede_kahvehane', 'tr_komsu_wifi_isim', 'tr_anne_nokta', 'tr_arkadas_kahve', 'tr_grup_ev_isleri', 'tr_es_yemek_deneme']
assert sorted(ORDER) == sorted(CHATS), set(CHATS) ^ set(ORDER)


# ───────── 27.12.2026 (Михаил «делай»): групповые истории по образцу лидера ниши ─────────
# Разбор «Yazıyor...» (@YaziyorMesaj, 27.12): его хиты — не цитата, а событие в группе от первого лица с 😳
# («тётя захватила семейную группу», «мама раскрыла моего парня в группе»): в группе 4–6 родственников, каждые
# несколько секунд новый поворот, в конце неожиданная развязка; 11–13 сообщений, ~50 с, тёмный WhatsApp.
# У нас — короткие диалоги «Babam: «цитата»», досматривают хуже. Эти 9 — свои сюжеты в его построении,
# по 2 в день (13:00 и 21:00) с 28.12; новогодние старые — на своих днях; остальные — за ними.
NAMES.update({"Can": (60, 140, 140), "Dedem": (150, 120, 80), "Babaannem": (200, 150, 90), "Halam": (170, 90, 170),
              "Zeynep": (196, 110, 160), "Burak": (110, 130, 60), "Yönetici": (90, 90, 160), "Daire 2": (60, 140, 140),
              "Daire 5": (200, 120, 60), "Daire 7": (190, 80, 110)})


def grp(key, title, msgs, ru, who="Aile Grubu", color="group"):
    chat(key, who, "A", color, title, msgs, ru, hook=title, pace=0.9)


grp("tr_g_acil", "Annem aile grubuna «ACİL» yazdı, herkes eve koştu 😳", """
<Annem> ACİL!!! Herkes hemen eve gelsin
<Ablam> Ne oldu anne?? Toplantıdan çıktım :sweat:
<Emre> Taksiye bindim, 10 dakikaya oradayım
<Babam> Ben de dükkânı kapattım, geliyorum
<Can> Anne korkutma, sınavdan koşarak çıktım
<Dedem> Ben merdivendeyim, nefes nefese :sweat:
<Annem> Geldiniz mi? Güzel
<Annem> Wi-Fi şifresi neydi? :think:
<Ablam> ANNE :angry:
<Babam> Şifre benim doğum günüm
<Annem> Senin doğum günün ne zamandı? :eyes:
""", """
Мама: СРОЧНО!!! Все немедленно домой
Сестра: Что случилось, мам?? Ушла с совещания 😅
Эмре: Сел в такси, через 10 минут буду
Папа: Я тоже закрыл лавку, еду
Джан: Мам, не пугай, выбежал с экзамена
Дед: Я на лестнице, задыхаюсь 😅
Мама: Пришли? Отлично
Мама: Какой пароль от Wi-Fi? 🤔
Сестра: МАМА 😠
Папа: Пароль — мой день рождения
Мама: А когда у тебя день рождения? 👀
""")

grp("tr_g_baklava", "Babaannem aile grubunda «Baklavayı kim yedi?» diye sordu 😳", """
<Babaannem> Dolaptaki baklavayı kim yedi? 24 taneydi, 3 kaldı :angry:
<Babam> Ben değilim. Can'a sorun
<Can> Ben diyetteyim babaanne! Dün Emre abim geldi
<Emre> Ben sadece 2 tane yedim :sweat:
<Ablam> Ben 1… belki 3
<Annem> Ben sayarak yedim, 4 tane
<Babaannem> 2+3+4 = 9. Gerisi nerede? :think:
<Dedem> Bana bakmayın
<Dedem> Ben sadece tadına baktım :smile:
<Babaannem> Kaç kere?
<Dedem> 12 :eyes:
""", """
Бабушка: Кто съел пахлаву из холодильника? Было 24, осталось 3 😠
Папа: Не я. Спросите Джана
Джан: Я на диете, бабушка! Вчера Эмре приходил
Эмре: Я съел всего 2 😅
Сестра: Я 1… может, 3
Мама: Я ела по счёту, 4
Бабушка: 2+3+4 = 9. Где остальные? 🤔
Дед: На меня не смотрите
Дед: Я только попробовал 🙂
Бабушка: Сколько раз?
Дед: 12 👀
""")

grp("tr_g_konum", "Babam «mesaideyim» dedi, konumu stadyumu gösterdi 😳", """
<Annem> Neredesin? Akşama misafir geliyor
<Babam> Mesaideyim, işler çok yoğun
<Annem> Konum at o zaman
<Babam> Konum: Ali Sami Yen Stadyumu
<Can> Baba orası stadyum :rofl:
<Babam> Yanlışlıkla eski konum gitti
<Ablam> Baba şu an maçı açtım
<Ablam> Kamerada sensin. Sarı-kırmızı atkıyla :eyes:
<Babam> Benzetmişsindir
<Annem> O atkıyı ben ördüm :angry:
<Babam> Gol oldu, sonra konuşuruz :laugh:
""", """
Мама: Ты где? Вечером гости придут
Папа: На работе, дел очень много
Мама: Тогда скинь геолокацию
Папа: Геолокация: стадион «Али Сами Йен»
Джан: Пап, это стадион 🤣
Папа: Случайно ушла старая геолокация
Сестра: Пап, я как раз включила матч
Сестра: На камере ты. В жёлто-красном шарфе 👀
Папа: Обозналась
Мама: Этот шарф я вязала 😠
Папа: Гол забили, потом поговорим 😂
""")

grp("tr_g_dede_arama", "Dedem sabah 6'da aile grubunu görüntülü aradı 😳", """
<Dedem> [call]
<Dedem> [call]
<Ablam> Dede saat 06:12 :sweat:
<Dedem> Sabah oldu, kalkın. Çay demledim
<Can> Dede herkes uyuyor…
<Dedem> [call]
<Babam> Baba yanlışlıkla görüntülü arıyorsun
<Dedem> Bilerek arıyorum. Ekranda bir kedi var, nereden geldi? :think:
<Emre> Dede o filtre
<Emre> Kedi sensin :rofl:
<Dedem> Güzel olmuş. Böyle kalsın :ok:
""", """
Дед: [звонок]
Дед: [звонок]
Сестра: Дед, 06:12 😅
Дед: Утро, вставайте. Я заварил чай
Джан: Дед, все спят…
Дед: [звонок]
Папа: Пап, ты случайно звонишь по видео
Дед: Специально звоню. На экране какая-то кошка, откуда она? 🤔
Эмре: Дед, это фильтр
Эмре: Кошка — это ты 🤣
Дед: Красиво. Пусть так и остаётся 👌
""")

grp("tr_g_nisan", "Ablam aile grubuna «Tanıştırayım» diye fotoğraf attı 😳", """
<Ablam> Tanıştırayım :love:
<Ablam> [photo]
<Annem> Kim bu?? Kaç yaşında? Ne iş yapıyor?
<Babaannem> Boyu kaç? Ailesi nereli?
<Babam> Galatasaraylı mı? :think:
<Halam> Düğün ne zaman? Ben şimdiden elbise bakıyorum :love:
<Can> Abla adı ne?
<Ablam> Durun! Bu şirketteki yeni müdürüm
<Ablam> Ekibe atacaktım, yanlış gruba gitti :sweat:
<Babam> Müdür mü? Maaşı ne kadar? :money:
<Halam> Elbiseyi aldım ama :angry:
""", """
Сестра: Познакомьтесь 😍
Сестра: [фото]
Мама: Кто это?? Сколько лет? Кем работает?
Бабушка: Какой рост? Откуда семья?
Папа: За «Галатасарай» болеет? 🤔
Тётя: Когда свадьба? Я уже платье смотрю 😍
Джан: Сестра, как его зовут?
Сестра: Стойте! Это мой новый начальник на работе
Сестра: Хотела скинуть команде, ушло не в ту группу 😅
Папа: Начальник? Какая у него зарплата? 💰
Тётя: А платье я уже купила 😠
""")

grp("tr_g_halam_maas", "Halam aile grubunda herkesin maaşını sordu 😳", """
<Halam> Çocuklar, herkes maaşını yazsın bakayım
<Emre> Hala neden? :sweat:
<Halam> Sorma, yaz
<Ablam> Hala ayıp ama…
<Can> Ben öğrenciyim, maaşım yok :smile:
<Halam> Yılbaşı harçlığını maaşa göre dağıtacağım. Az kazanana çok
<Emre> Hala ben geçen hafta işten çıktım :sweat:
<Ablam> Ben de 3 aydır maaş alamıyorum
<Babam> Benim emekli maaşım 5 lira
<Halam> Tamam, o zaman harçlık Can'a :ok:
<Can> Teşekkürler hala :love:
""", """
Тётя: Дети, пусть каждый напишет зарплату
Эмре: Тётя, зачем? 😅
Тётя: Не спрашивай, пиши
Сестра: Тётя, неудобно же…
Джан: Я студент, зарплаты нет 🙂
Тётя: Новогодние деньги раздам по зарплате. Кто меньше зарабатывает — тому больше
Эмре: Тётя, я на прошлой неделе уволился 😅
Сестра: А мне 3 месяца зарплату не платят
Папа: Моя пенсия — 5 лир
Тётя: Ладно, тогда деньги Джану 👌
Джан: Спасибо, тётя 😍
""")

grp("tr_g_liste", "Annem yılbaşı için «kim ne getiriyor» listesi açtı 😳", """
<Annem> Yılbaşı listesi: herkes ne getireceğini yazsın
<Ablam> Ben pasta :cake:
<Can> Ben… müzik :smile:
<Babam> Ben kendimi getiriyorum
<Annem> Emre?
<Emre> Zeynep sarma yapar, 3 tepsi. Bir de börek :ok:
<Zeynep> Ben buradayım Emre :angry:
<Emre> Aşkım grupta olduğunu bilmiyordum :sweat:
<Annem> Zeynep kızım sen yorulma, sarmayı Emre yapsın
<Babaannem> Emre sarma yapınca haber verin, videoya çekeceğim :laugh:
""", """
Мама: Новогодний список: пусть каждый напишет, что принесёт
Сестра: Я торт 🎂
Джан: Я… музыку 🙂
Папа: Я приношу себя
Мама: Эмре?
Эмре: Зейнеп сделает сарму, 3 противня. И ещё бёрек 👌
Зейнеп: Я здесь, Эмре 😠
Эмре: Дорогая, я не знал, что ты в группе 😅
Мама: Зейнеп, дочка, не утруждайся, сарму пусть делает Эмре
Бабушка: Когда Эмре будет делать сарму — скажите, сниму на видео 😂
""")

grp("tr_g_davetiye", "Kuzenim aile grubuna düğün davetiyesi attı 😳", """
<Burak> [photo]
<Burak> Hepinizi bekliyoruz :love:
<Annem> Burak?? Evleniyor musun? Neden bize söylemedin?
<Ablam> Kız kim?? Fotoğraf at!
<Babaannem> Ben daha kızı görmedim, ne düğünü? :angry:
<Babam> Salon nerede? Kaç kişilik?
<Burak> Durun! Davetiye benim değil
<Burak> Annemle babamın. 35. yıllarında yeniden düğün yapıyorlar :love:
<Annem> Ayy ne güzel :love:
<Babaannem> Dedene söyleyin, biz de 60. yılda yapıyoruz :laugh:
<Dedem> Ben duymadım :eyes:
""", """
Бурак: [фото]
Бурак: Ждём всех 😍
Мама: Бурак?? Ты женишься? Почему нам не сказал?
Сестра: Кто невеста?? Скинь фото!
Бабушка: Я ещё девушку не видела, какая свадьба? 😠
Папа: Где зал? На сколько человек?
Бурак: Стойте! Приглашение не моё
Бурак: Мамы с папой. На 35-летие они снова играют свадьбу 😍
Мама: Ой, как красиво 😍
Бабушка: Скажите деду — мы на 60-летие тоже сыграем 😂
Дед: Я не слышал 👀
""")

grp("tr_g_apartman", "Apartman grubunda «Çöpü kapıya kim bırakıyor?» kavgası 😳", """
<Yönetici> Arkadaşlar, biri her gece çöpü kapının önüne bırakıyor :angry:
<Daire 5> Biz değiliz, biz çöpü sabah atıyoruz
<Daire 2> Kedi koyuyordur belki :think:
<Daire 7> Kedi poşeti bağlıyor mu?
<Annem> Bizim kat tertemiz, her sabah bakıyorum
<Yönetici> Kamera kaydına baktım. Saat 23:40
<Daire 5> Kim kim??
<Yönetici> Mavi terlikli biri…
<Daire 7> Yönetici bey, sizin terlikler mavi :eyes:
<Yönetici> Toplantı yarına ertelendi :sweat:
""", """
Управдом: Друзья, кто-то каждую ночь оставляет мусор у двери 😠
Кв. 5: Это не мы, мы выносим мусор утром
Кв. 2: Может, кошка 🤔
Кв. 7: Кошка завязывает пакет?
Мама: На нашем этаже чистота, я каждое утро проверяю
Управдом: Посмотрел запись с камеры. 23:40
Кв. 5: Кто, кто??
Управдом: Кто-то в синих тапках…
Кв. 7: Господин управдом, у вас тапки синие 👀
Управдом: Собрание переносится на завтра 😅
""", who="Apartman Grubu", color="komsu")

# Очередь с 28.12 (после «tr_baba_sesli» 27.12 в 21:00): 13:00 и 21:00 — новые, 18:00 — старые;
# новогодние «hindi», «piyango», «Yılbaşı kimde?», «Dedem: Yeni yılın…» (31.12 в 21:00) — на своих днях.
_PLAN = ["tr_g_acil", "tr_komsu_araba", "tr_g_baklava",                        # 28.12
         "tr_g_konum", "tr_anne_hindi", "tr_g_dede_arama",                      # 29.12
         "tr_g_nisan", "tr_grup_piyango", "tr_g_halam_maas",                    # 30.12
         "tr_g_liste", "tr_grup_yilbasi_kim", "tr_dede_yilbasi",                # 31.12
         "tr_g_davetiye", "tr_es_derbi", "tr_g_apartman"]                       # 01.01
_i = ORDER.index("tr_komsu_araba")
ORDER = ORDER[:_i] + _PLAN + [k for k in ORDER[_i:] if k not in _PLAN]
assert sorted(ORDER) == sorted(CHATS), set(CHATS) ^ set(ORDER)

# ───────── 31.12.2026 (Михаил: «пополни на 30 дней»): +90. Разбор: лучше всех — kayınvalide едет/просит
# («Cumartesi geliyorum» — лучший ролик канала), babam и деньги («Daha ayın 5'i!»), annem и еда, новый телефон
# папы в группе. Слабо — длинные групповые (их хуже досматривают) и узкие темы. Поэтому 5–7 сообщений, развязка — одна.
chat("tr3_kv_hafta", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Bir haftalığına geliyorum» 🙈 Gelin ve Kayınvalide", """
< Kızım, yarın geliyorum, bir hafta kalacağım :smile:
> Hoş gelirsiniz anneciğim :smile:
< Emre'ye söyle, beni havalimanından alsın
> Emre yarın çalışıyormuş :sweat:
< Emre'ye söyle, onu 9 ay karnımda taşıdım :angry:
> Emre soruyor: «Saat kaçta?» :sweat:
""", """
Дочка, завтра приеду, побуду неделю 🙂
Добро пожаловать, мамочка 🙂
Скажи Эмре, пусть встретит меня в аэропорту
Эмре, говорит, завтра работает 😅
Скажи Эмре, что я его 9 месяцев носила 😠
Эмре спрашивает: «Во сколько?» 😅
""")

chat("tr3_baba_harclik", "Babam", "B", "baba", "Babam: «Harçlık mı? Daha ayın 10'u!» 😅 Babamla Mesajlaşma", """
> Baba, harçlığım bitti
< Daha ayın 10'u!
> Biliyorum…
< Ne yaptın 1000 lirayı?
> Kitap aldım
< Hangi kitap 600 lira ve kulaklık şeklinde? :eyes:
""", """
Пап, карманные закончились
Ещё только 10-е число!
Знаю…
Куда дел 1000 лир?
Книгу купил
Какая книга стоит 600 лир и выглядит как наушники? 👀
""")

chat("tr3_anne_yemek", "Annem", "A", "anne", "Annem: «Akşama ne yiyelim?» — cevabın önemi yok 😂 Annemle Mesajlaşma", """
< Akşama ne yiyelim?
> Mantı?
< Uğraştırır
> Makarna?
< Dün yedik
> Ne istersen anne
< Kuru fasulye yaptım zaten :smile:
""", """
Что поедим на ужин?
Манты?
Долго возиться
Макароны?
Вчера ели
Что хочешь, мам
Я уже сварила фасоль 🙂
""")

chat("tr3_g_baba_telefon", "Aile Grubu", "A", "group", "Babam yeni telefonla aile grubuna sesli yazdı 😳", """
<Babam> MERHABA ÇOCUKLAR NASILSINIZ
<Ablam> Baba neden bağırıyorsun?
<Babam> BAĞIRMIYORUM, TELEFON BÜYÜK HARF YAPIYOR
<Annem> Sol alttaki oka bas
<Babam> tamam oldu. şimdi nokta da koyamıyorum
""", """
Папа: ПРИВЕТ ДЕТИ КАК ВЫ
Сестра: Пап, почему ты кричишь?
Папа: Я НЕ КРИЧУ, ТЕЛЕФОН ДЕЛАЕТ БОЛЬШИЕ БУКВЫ
Мама: Нажми стрелку слева внизу
Папа: ну всё получилось. теперь не могу поставить точку
""")

chat("tr3_anne_yedin_mi", "Annem", "A", "anne", "Annem: «Yemek yedin mi?» — 5 dakikada bir 😂 Annemle Mesajlaşma", """
< Yemek yedin mi?
> Evet anne
< Ne yedin?
> Tost
< Tost yemek mi? :angry:
> Anne 28 yaşındayım
< 28 yaşındakiler de çorba içer :heart:
""", """
Ты поел?
Да, мам
Что ел?
Тост
Тост — это еда? 😠
Мам, мне 28 лет
28-летние тоже едят суп ❤️
""")

chat("tr3_es_dogum_gunu", "Zeynep", "Z", "es", "Zeynep: «Yarın ne günü biliyor musun?» 😠 Eşimle Mesajlaşma", """
< Yarın ne günü biliyor musun?
> Cuma
< Başka?
> Maaş günü? :money:
< Benim doğum günüm :angry:
> Şaka yaptım, hediyen hazır :love:
< Ne aldın?
> …şimdi alıyorum :sweat:
""", """
Знаешь, какой завтра день?
Пятница
Ещё?
День зарплаты? 💰
Мой день рождения 😠
Шучу, подарок готов 😍
Что купил?
…сейчас покупаю 😅
""")

chat("tr3_kv_anahtar", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Evinizin anahtarını bana verin» 🙈 Gelin ve Kayınvalide", """
< Kızım, evinizin bir anahtarını bana verin
> Neden anneciğim?
< Bir şey olursa diye
> Mesela?
< Mesela gelip evi temizledin mi bakmak istersem :smile:
""", """
Дочка, дайте мне один ключ от вашей квартиры
Зачем, мамочка?
На всякий случай
Например?
Например, захочу прийти посмотреть, убралась ли ты 🙂
""")

chat("tr3_baba_kombi", "Babam", "B", "baba", "Babam: «Kombiyi kim 27'ye açtı?» 😂 Babamla Mesajlaşma", """
< Kombiyi kim 27'ye açtı?
> Ben değilim baba
< Faturası gelince anlaşılır :angry:
> Ben odamda bile değildim
< O zaman kumanda neden senin yastığının altında? :eyes:
""", """
Кто поставил котёл на 27?
Не я, пап
Придёт счёт — разберёмся 😠
Меня вообще в комнате не было
Тогда почему пульт у тебя под подушкой? 👀
""")

chat("tr3_babaanne_goruntulu", "Babaannem", "B", "babaanne", "Babaannem ilk kez görüntülü aradı 😂 Babaannemle Mesajlaşma", """
< Oğlum görüntülü aradım, seni göremiyorum
> Babaanne, kamerayı parmağınla kapatmışsın
< Şimdi?
> Şimdi sadece burnunu görüyorum :rofl:
< Olsun, bu da yeter :heart:
""", """
Внучок, позвонила по видео, тебя не вижу
Бабушка, ты закрыла камеру пальцем
А сейчас?
Сейчас вижу только твой нос 🤣
Ну и этого хватит ❤️
""")

chat("tr3_komsu_tencere", "Komşu", "K", "komsu", "Komşu: «Tencerenizi bir günlüğüne verir misiniz?» 😂 Komşuyla Mesajlaşma", """
< Merhaba, büyük tencerenizi bir günlüğüne verir misiniz?
> Tabii, alın
< Teşekkürler! Bir hafta oldu, geri getireyim mi?
> Evet, lütfen
< Tamam. Yarın pilav yapayım, sonra :smile:
""", """
Здравствуйте, дадите вашу большую кастрюлю на день?
Конечно, берите
Спасибо! Уже неделя прошла, вернуть?
Да, пожалуйста
Хорошо. Завтра сварю плов, потом 🙂
""")

chat("tr3_anne_mont", "Annem", "A", "anne", "Annem: «Montunu giydin mi?» 😂 Annemle Mesajlaşma", """
< Montunu giydin mi? Dışarısı soğuk
> Evet anne
< Bere?
> Evet
< Yün çorap?
> Anne Antalya'dayım :sweat:
< Antalya'da üşünmüyor mu? :heart:
""", """
Куртку надел? На улице холодно
Да, мам
Шапку?
Да
Шерстяные носки?
Мам, я в Анталье 😅
А в Анталье не мёрзнут? ❤️
""")

chat("tr3_es_liste", "Zeynep", "Z", "es", "Zeynep: «Bir ekmek al» — ve liste uzuyor 😂 Eşimle Mesajlaşma", """
< Markete uğra, bir ekmek al
> Tamam
< Süt de
< Yumurta da
< Bir pasta da
< Bir elbise gördüm, onu da :love:
> Ben bakkala geldim Zeynep :sweat:
""", """
Зайди в магазин, купи хлеб
Хорошо
И молоко
И яйца
И торт
Ещё я видела платье, его тоже 😍
Зейнеп, я в продуктовый пришёл 😅
""")

chat("tr3_dede_gozluk", "Dedem", "D", "dede", "Dedem gözlüğünü arıyor 😂 Dedemle Mesajlaşma", """
< Torunum, gözlüğümü bulamıyorum
> Nereye koymuştun dede?
< Bilsem sormazdım :angry:
> Dede, başının üstünde
< Nereden biliyorsun?
> Görüntülü konuşuyoruz, gözlükle oturuyorsun :rofl:
""", """
Внучок, не могу найти очки
Куда ты их положил, дед?
Если бы знал, не спрашивал бы 😠
Дед, они у тебя на голове
Откуда знаешь?
Мы по видео говорим, ты в очках 🤣
""")

chat("tr3_kv_yemek", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Yemeğin güzeldi ama…» 🙈 Gelin ve Kayınvalide", """
< Kızım, dolman güzeldi
> Teşekkürler anneciğim :love:
< Sadece tuzu azdı
< Pirinci de çiğdi
< Bir de fazla limon koymuşsun
> O zaman ne güzeldi anneciğim?
< Benim tarifim olması :smile:
""", """
Дочка, долма была хорошая
Спасибо, мамочка 😍
Только соли мало
И рис недоварен
И лимона многовато
Тогда что было хорошего, мамочка?
То, что это мой рецепт 🙂
""")

chat("tr3_abla_elbise", "Ablam", "A", "abla", "Ablam: «Yeni elbisemi sen mi giydin?» 😅 Ablamla Mesajlaşma", """
< Yeni elbisemi sen mi giydin?
> Hayır abla
< Instagram'daki fotoğrafında o elbise var
> O başka elbise
< O zaman neden etiketi hâlâ üstünde? :angry:
""", """
Ты надевала моё новое платье?
Нет, сестра
На твоём фото в Instagram то самое платье
Это другое платье
Тогда почему на нём ещё бирка? 😠
""")

chat("tr3_anne_misafir", "Annem", "A", "anne", "Annem: «Çabuk eve gel, misafir geliyor!» 😂 Annemle Mesajlaşma", """
< Çabuk eve gel, misafir geliyor!
> Kim?
< Nermin teyzen
> Ne zaman?
< 10 dakikaya. Gelirken ekmek, pasta, meyve ve bir de perde al :sweat:
""", """
Скорее домой, гости едут!
Кто?
Тётя Нермин
Когда?
Через 10 минут. По дороге купи хлеб, торт, фрукты и одну штору 😅
""")

chat("tr3_baba_navigasyon", "Babam", "B", "baba", "Babam: «Navigasyon beni yanlış yere götürüyor» 😂 Babamla Mesajlaşma", """
< Navigasyon beni yanlış yere götürüyor
> Nereye gidiyorsun baba?
< Fırına, ekmek almaya
> Navigasyon nereyi gösteriyor?
< Ankara'yı. 5 saat :sweat:
""", """
Навигатор ведёт меня не туда
Куда едешь, пап?
В пекарню, за хлебом
А навигатор куда?
В Анкару. 5 часов 😅
""")

chat("tr3_g_pasta", "Aile Grubu", "A", "group", "Aile grubu: «Pastamı kim yedi?» 😂 Aile Grubu Mesajları", """
<Ablam> Buzdolabındaki pastamı kim yedi?
<Can> Ben değilim
<Babam> Ben değilim
> Ben de değilim
<Annem> Ben yedim. Ben annenim, hakkım var :smile:
""", """
Сестра: Кто съел мой торт из холодильника?
Джан: Не я
Папа: Не я
Я: И не я
Мама: Я съела. Я ваша мама, мне можно 🙂
""")

chat("tr3_es_kahvalti", "Zeynep", "Z", "es", "İlk kez kahvaltı hazırladım 😂 Eşimle Mesajlaşma", """
> Bugün kahvaltıyı ben hazırlıyorum :love:
< Gerçekten mi? Ne yapıyorsun?
> Menemen
< Harika!
> 20 dakika sonra: simitçiyi çağırır mısın :sweat:
""", """
Сегодня завтрак готовлю я 😍
Правда? Что готовишь?
Менемен
Отлично!
Через 20 минут: позови продавца симитов 😅
""", at=(8, 10))

chat("tr3_kv_torun_foto", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Torunumun fotoğrafını at» 🙈 Gelin ve Kayınvalide", """
< Kızım, torunumun fotoğraflarını at
> Hemen anneciğim :love:
< Neden sadece 3 tane?
> Dün 50 tane attım
< O dündü, ben bugünküleri istiyorum :love:
""", """
Дочка, пришли фото внука
Сейчас, мамочка 😍
Почему всего 3?
Вчера отправила 50
То было вчера, я хочу сегодняшние 😍
""")

chat("tr3_baba_araba_yikama", "Babam", "B", "baba", "Babam: «Arabayı kim yıkadı?» 😂 Babamla Mesajlaşma", """
< Arabayı kim yıkadı?
> Ben baba :smile:
< Aferin! Ama neden annenin şampuanıyla?
> Kapının yanındaydı :sweat:
< Annen o şampuana 800 lira verdi :angry:
""", """
Кто помыл машину?
Я, пап 🙂
Молодец! Но почему маминым шампунем?
Он стоял у двери 😅
Мама за этот шампунь 800 лир отдала 😠
""")

chat("tr3_anne_torun", "Annem", "A", "anne", "Annem: «Torunları bana getir» ❤️ Annemle Mesajlaşma", """
< Oğlum, torunları bir haftalığına getir, özledim
> Anne, evi yıkarlar
< Yıksınlar
> Ciddi misin?
< Evet, zaten tadilat yaptırmak istiyordum :heart:
""", """
Сынок, привези внуков на неделю, соскучилась
Мам, они разнесут весь дом
Пусть разносят
Серьёзно?
Да, я всё равно хотела ремонт ❤️
""")

chat("tr3_arkadas_borc", "Burak", "B", "arkadas", "Burak: «Haftaya veririm» 😂 Arkadaşla Mesajlaşma", """
> Burak, borcunu ne zaman vereceksin?
< Haftaya
> Bunu 3 aydır söylüyorsun :angry:
< Evet, haftaya hep geliyor :smile:
""", """
Бурак, когда вернёшь долг?
На следующей неделе
Ты это говоришь уже 3 месяца 😠
Ну да, следующая неделя всегда наступает 🙂
""")

chat("tr3_babaanne_tarif", "Babaannem", "B", "babaanne", "Babaannem tarif verdi: «Göz kararı» 😂 Babaannemle Mesajlaşma", """
< Torunum, sana sarma tarifini yazıyorum
> Teşekkürler babaanne :heart:
< Yaprak, pirinç, soğan, baharat
> Kaç gram?
< Göz kararı
> Kimin gözü?
< Benim gözüm :smile:
""", """
Внучок, пишу тебе рецепт сармы
Спасибо, бабушка ❤️
Листья, рис, лук, специи
Сколько грамм?
На глаз
На чей глаз?
На мой 🙂
""")

chat("tr3_kv_iscilik", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Biraz işim var» 🙈 Gelin ve Kayınvalide", """
< Kızım, yarın gel, biraz işim var
> Tamam anneciğim. Ne iş?
< Halıları yıkamak, camları silmek, börek açmak
> Bu biraz mı?
< Evet, asıl işler öbür gün :smile:
""", """
Дочка, приходи завтра, есть немного работы
Хорошо, мамочка. Какая?
Постирать ковры, помыть окна, раскатать бёрек
Это немного?
Да, основное — послезавтра 🙂
""")

chat("tr3_es_elbise", "Zeynep", "Z", "es", "Zeynep: «Hangisi daha güzel?» 😅 Eşimle Mesajlaşma", """
< İki elbisem var: kırmızı ve kırmızı. Hangisi?
> İkisi aynı ki
< Hayır! Biri kırmızı, biri vişne çürüğü :angry:
> Kırmızı :sweat:
< Ben vişne çürüğünü giyeceğim :smile:
""", """
У меня два платья: красное и красное. Какое?
Они же одинаковые
Нет! Одно красное, другое вишнёвое 😠
Красное 😅
Я надену вишнёвое 🙂
""")

chat("tr3_baba_mac", "Babam", "B", "baba", "Babam maç izlemek istiyor, annem dizi 😂 Babamla Mesajlaşma", """
< Oğlum, kumanda nerede?
> Annemde
< Maç başladı!
> Annem dizi izliyor
< Bu maçı 4 yıl bekledim :angry:
> Annem de bu diziyi 4 yıldır izliyor :rofl:
""", """
Сынок, где пульт?
У мамы
Матч начался!
Мама смотрит сериал
Я этот матч 4 года ждал 😠
А мама этот сериал 4 года смотрит 🤣
""")

chat("tr3_g_anne_yanlis", "Apartman Grubu", "A", "komsu", "Annem mesajı apartman grubuna attı 😳", """
<Annem> Emre, kalın çoraplarını giy oğlum
<Daire 5> Teşekkürler, giydim :smile:
<Daire 7> Bana da hatırlatır mısınız?
<Annem> Aman, yanlış gruba yazmışım :sweat:
<Yönetici> Yok yok devam edin, grup ilk kez bu kadar sıcak :love:
""", """
Мама: Эмре, надень тёплые носки, сынок
Кв. 5: Спасибо, надел 🙂
Кв. 7: А мне напомните?
Мама: Ой, я не в ту группу написала 😅
Управдом: Нет-нет, продолжайте, в группе впервые так тепло 😍
""")

chat("tr3_anne_telefon_yuzde", "Annem", "A", "anne", "Annem: «Telefonum kapanıyor» 😂 Annemle Mesajlaşma", """
< Oğlum telefonum kapanıyor
> Şarj ettin mi?
< Her gün
> Yüzde kaç?
< Yüzde 3. Uzun gitsin diye hep yüzde 3'te tutuyorum :smile:
""", """
Сынок, у меня телефон выключается
Заряжала?
Каждый день
Сколько процентов?
3 процента. Всегда держу на 3 процентах, чтобы дольше хватало 🙂
""")

chat("tr3_dede_tiktok", "Dedem", "D", "dede", "Dedem TikTok'ta ünlü oldu 😂 Dedemle Mesajlaşma", """
< Torunum, videomu 10 bin kişi izlemiş
> Hangi video dede?
< Telefona 10 dakika «alo, alo» dediğim
> Sen mi çektin?
< Hayır, babaannen çekmiş :rofl:
""", """
Внучок, моё видео посмотрели 10 тысяч человек
Какое видео, дед?
Где я 10 минут говорю в телефон «алло, алло»
Это ты снимал?
Нет, бабушка сняла 🤣
""")

chat("tr3_es_kayinvalide_ne_zaman", "Zeynep", "Z", "es", "Zeynep: «Annen ne zaman gidiyor?» 🙈 Eşimle Mesajlaşma", """
< Annen ne zaman evine dönüyor?
> Bir hafta kalacağım dedi
< Bu üçüncü hafta :eyes:
> «Bir hafta daha» dedi :sweat:
""", """
Когда твоя мама вернётся домой?
Она сказала, что побудет неделю
Это уже третья неделя 👀
Она сказала «ещё одну неделю» 😅
""")

chat("tr3_komsu_muzik", "Komşu", "K", "komsu", "Komşu: «Müziği kısar mısınız?» 😂 Komşuyla Mesajlaşma", """
< Komşu, müziği kısar mısınız, saat 23
> Biz müzik açmadık
< Bu ses ne o zaman?
> Babaannem uyudu :sweat:
""", """
Сосед, сделайте музыку тише, 23 часа
Мы музыку не включали
А что это за звук?
Бабушка уснула и храпит 😅
""", at=(23, 2))

chat("tr3_baba_sms", "Babam", "B", "baba", "Babama bankadan SMS geldi 😳 Babamla Mesajlaşma", """
< 500 lira nereye gitti?
> Hangisi?
< Hesabımdan. SMS geldi: «Oyun mağazası»
> O… eğitici bir oyundu baba
< Hangi derste ateş etmeyi öğretiyorlar? :angry:
""", """
Куда делись 500 лир?
Какие?
С моего счёта. Пришло SMS: «Магазин игр»
Это… обучающая игра, пап
На каком уроке учат стрелять? 😠
""")

chat("tr3_kv_torun_giyim", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Torunumu sıkı giydir» 🙈 Gelin ve Kayınvalide", """
< Kızım, torunumu sıkı giydir, hava soğuk
> Giydirdim anneciğim
< İki kazak mı?
> Evet
< Mont da?
> Anneciğim evdeyiz, kalorifer yanıyor :sweat:
""", """
Дочка, одень внука потеплее, холодно
Одела, мамочка
Два свитера?
Да
И куртку?
Мамочка, мы дома, батареи горячие 😅
""")

chat("tr3_anne_saklama", "Annem", "A", "anne", "Annem: «Saklama kabımı geri getir» 😂 Annemle Mesajlaşma", """
< Geçen ay sana yemek koyduğum kabı getir
> Hangi kap anne?
< Mavi kapaklı olan
> Onu iade ettim
< Ettiğin kabın kapağı yeşil :angry:
""", """
Верни контейнер, в котором я тебе давала еду в прошлом месяце
Какой контейнер, мам?
С синей крышкой
Я его вернул
У того, что ты вернул, крышка зелёная 😠
""")

chat("tr3_g_kim_geliyor", "Aile Grubu", "A", "group", "Aile grubu: «Teyzeniz saat 5'te geliyor» 😂 Aile Grubu Mesajları", """
<Annem> Teyzeniz saat 5'te geliyor, herkes evde olsun
<Ablam> Ben 7'de gelirim
<Can> Ben 9'da
> Ben iş yerindeyim
<Annem> O zaman teyzenizi ben karşılarım, ben de sizin gibi «işteyim» derim :angry:
""", """
Мама: Тётя приедет в 5, все будьте дома
Сестра: Я приду в 7
Джан: Я в 9
Я: Я на работе
Мама: Тогда я встречу тётю сама и тоже скажу, как вы, «я на работе» 😠
""")

chat("tr3_abla_cocuk", "Ablam", "A", "abla", "Ablam: «Çocuklara 2 saat bakar mısın?» 😅 Ablamla Mesajlaşma", """
< Çocuklara 2 saat bakar mısın?
> Tamam
< 5 saat oldu, yoldayım
> Abla, duvarı boyamışlar :sweat:
< Neyle?
> Senin aldığın boyalarla :rofl:
""", """
Присмотришь за детьми 2 часа?
Хорошо
Уже 5 часов прошло, я в пути
Сестра, они разрисовали стену 😅
Чем?
Теми красками, которые ты купила 🤣
""")

chat("tr3_baba_emekli", "Babam", "B", "baba", "Babam emekli oldu 😂 Babamla Mesajlaşma", """
< Oğlum, bugün emekli oldum
> Tebrikler baba! Artık dinlenirsin
< Hayır. Annen iş listesi yazmış bile
> Kaç iş?
< 3 sayfa. Arkalı önlü :sweat:
""", """
Сынок, сегодня вышел на пенсию
Поздравляю, пап! Теперь отдохнёшь
Нет. Мама уже написала список дел
Сколько дел?
3 страницы. С двух сторон 😅
""")

chat("tr3_es_spor", "Zeynep", "Z", "es", "Zeynep spor salonuna gitti 😂 Eşimle Mesajlaşma", """
< Bugün spor salonuna gittim!
> Aferin! Ne yaptın?
< Hocayla tanıştım, fotoğraf çektim, çay içtim :love:
> Antrenman?
< Antrenman yarın :smile:
""", """
Сегодня ходила в спортзал!
Молодец! Что делала?
Познакомилась с тренером, сфоткалась, выпила чай 😍
А тренировка?
Тренировка завтра 🙂
""")

chat("tr3_anne_ilac", "Annem", "A", "anne", "Annem doktordan iyi bilir ❤️ Annemle Mesajlaşma", """
> Anne başım ağrıyor
< Ihlamur iç
> Midem de
< Ihlamur iç
> Ayağım da
< Ihlamur iç :heart:
""", """
Мам, у меня болит голова
Пей липовый чай
И живот
Пей липовый чай
И нога тоже
Пей липовый чай ❤️
""")

chat("tr3_kv_grup", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem «Gelinler» grubunu buldu 🙈 Gelin ve Kayınvalide", """
< Kızım, «Gelinler» diye bir grup buldum
> Hangi grup anneciğim?
< Benim hakkımda yazdığın grup :eyes:
> Hep iyi şeyler yazdım :sweat:
< Evet, «Kayınvalidem en iyisi». Okudum :love:
""", """
Дочка, я нашла группу «Невестки»
Какую группу, мамочка?
Ту, где ты писала про меня 👀
Я всегда писала хорошее 😅
Да, «Моя свекровь лучшая». Прочитала 😍
""")

chat("tr3_babaanne_wifi", "Babaannem", "B", "babaanne", "Babaannem Wi-Fi şifresini duvara yazdı 😂 Babaannemle Mesajlaşma", """
< Torunum, Wi-Fi şifresini unutmayayım diye duvara yazdım
> İyi yapmışsın babaanne
< Komşu da okudu
> Belki o da kullanır :sweat:
< Yok, «Ben bu şifreyi 5 yıldır kullanıyorum» dedi :rofl:
""", """
Внучок, чтобы не забыть пароль от Wi-Fi, написала его на стене
Хорошо придумала, бабушка
Соседка тоже прочитала
Может, она тоже будет пользоваться 😅
Нет, она сказала: «Я этим паролем уже 5 лет пользуюсь» 🤣
""")

chat("tr3_baba_anahtar", "Babam", "B", "baba", "Babam ev anahtarını kaybetti 😂 Babamla Mesajlaşma", """
< Oğlum, ev anahtarını kaybettim
> Cebine bak
< Yok
> Arabada?
< Yok
> Baba, kapıda unutmuşsun, komşu fotoğraf attı :rofl:
""", """
Сынок, потерял ключ от дома
Посмотри в кармане
Нет
В машине?
Нет
Пап, ты оставил его в двери, сосед прислал фото 🤣
""")

chat("tr3_es_tamam", "Zeynep", "Z", "es", "Zeynep: «Bir şey istemiyorum» 🤔 Eşimle Mesajlaşma", """
> Yıldönümünde ne istersin?
< Hiçbir şey
> Emin misin?
< Evet
> Tamam
< «Tamam» ne demek? Gerçekten bir şey almayacak mısın? :angry:
""", """
Что хочешь на годовщину?
Ничего
Уверена?
Да
Хорошо
Что значит «хорошо»? Ты правда ничего не купишь? 😠
""")

chat("tr3_anne_kazak", "Annem", "A", "anne", "Annem kazak ördü 😂 Annemle Mesajlaşma", """
< Sana kazak ördüm
> Teşekkürler anne :heart:
< Biraz büyük oldu
> Ne kadar büyük?
< Babanla ikiniz birlikte giyebilirsiniz :smile:
""", """
Связала тебе свитер
Спасибо, мам ❤️
Немного великоват
Насколько?
Вы с папой можете носить его вдвоём одновременно 🙂
""")

chat("tr3_g_babaanne_dogum", "Aile Grubu", "A", "group", "Babaannemin doğum gününü unuttuk 😳", """
<Babaannem> Bugün benim doğum günümdü
<Babam> İyi ki doğdun anne!
<Ablam> İyi ki doğdun babaanne!
> İyi ki doğdun!
<Babaannem> Saat 23 oldu :angry:
""", """
Бабушка: Сегодня был мой день рождения
Папа: С днём рождения, мама!
Сестра: С днём рождения, бабушка!
Я: С днём рождения!
Бабушка: Уже 23 часа 😠
""", at=(22, 58))

chat("tr3_komsu_kedi", "Komşu", "K", "komsu", "Komşu: «Kediniz bizim balkonda» 😂 Komşuyla Mesajlaşma", """
< Beyaz kediniz 3 gündür bizim balkonda
> Evet, kaybetmiştik! Besliyor musunuz?
< Evet, her gün tavuk veriyoruz
> O zaman artık sizin kediniz :rofl:
""", """
Ваша белая кошка уже 3 дня у нас на балконе
Да, мы её потеряли! Вы её кормите?
Да, каждый день курицей
Тогда она теперь ваша 🤣
""")

chat("tr3_baba_market", "Babam", "B", "baba", "Babam markete ekmek almaya gitti 😂 Babamla Mesajlaşma", """
< Markete geldim, ne alayım?
> Annem ekmek ve süt dedi
< Aldım
> Başka bir şey aldın mı?
< Evet, 3 kilo şeker, 2 kilo lokum ve bir olta :smile:
""", """
Я в магазине, что купить?
Мама сказала хлеб и молоко
Купил
Ещё что-то купил?
Да, 3 кило сахара, 2 кило лукума и удочку 🙂
""")

chat("tr3_kv_cay", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Bu hafta gelmiyorum» — sonra… 🙈 Gelin ve Kayınvalide", """
< Kızım, bu hafta size gelmiyorum
> Peki anneciğim
< Neden sevindin? :eyes:
> Sevinmedim :sweat:
< Tamam. O zaman yarın geliyorum :smile:
""", """
Дочка, на этой неделе к вам не приеду
Хорошо, мамочка
Почему обрадовалась? 👀
Я не обрадовалась 😅
Хорошо. Тогда приеду завтра 🙂
""")

chat("tr3_arkadas_telefon", "Can", "C", "arkadas", "Can yeni telefon aldı 😂 Arkadaşla Mesajlaşma", """
< Yeni telefon aldım!
> Kaça?
< 60 bin
> Para nereden?
< Borç. Senden :smile:
> Ben daha kabul etmedim :angry:
""", """
Купил новый телефон!
За сколько?
60 тысяч
Откуда деньги?
В долг. У тебя 🙂
Я ещё не согласился 😠
""")

chat("tr3_anne_gelin", "Annem", "A", "anne", "Annem: «Ne zaman evleneceksin?» 🙈 Annemle Mesajlaşma", """
< Oğlum, ne zaman evleneceksin?
> Anne, daha iş arıyorum
< İş sonra. Gelin önce
> Gelini neyle geçindireceğim?
< Benimle. Ben her şeyi bilirim :heart:
""", """
Сынок, когда женишься?
Мам, я ещё работу ищу
Работа потом. Невестка сначала
А на что я буду её содержать?
На меня. Я всё знаю ❤️
""")

chat("tr3_dede_doktor", "Dedem", "D", "dede", "Dedem doktorun dediğini yaptı 😂 Dedemle Mesajlaşma", """
> Dede, doktor ne dedi?
< Günde 10 bin adım at dedi
> Atıyor musun?
< Evet, buzdolabına kadar gidip geliyorum, 200 kere :smile:
""", """
Дед, что сказал врач?
Сказал проходить 10 тысяч шагов в день
Проходишь?
Да, до холодильника и обратно, 200 раз 🙂
""")

chat("tr3_es_misafir", "Zeynep", "Z", "es", "Zeynep: «Bu akşam kaç kişi geliyor?» 🙈 Eşimle Mesajlaşma", """
< Bu akşam kaç kişi geliyor?
> 3 arkadaşım
< Tamam, yemek yaparım
> Eşleri ve çocuklarıyla geliyorlar
< Kaç kişi oldu?
> 14 :sweat:
""", """
Сколько человек придёт вечером?
3 моих друга
Хорошо, приготовлю ужин
Они придут с жёнами и детьми
Сколько получается?
14 😅
""")

chat("tr3_baba_fatura", "Babam", "B", "baba", "Babam elektrik faturasını gördü 😂 Babamla Mesajlaşma", """
< Elektrik faturası 3 katına çıktı!
> Neden baba?
< Bütün gece bilgisayar oynadın
> Ders için kullanıyorum
< Ders «piu piu» sesiyle mi oluyor? :angry:
""", """
Счёт за свет вырос в 3 раза!
Почему, пап?
Ты всю ночь играл в компьютер
Я его для учёбы использую
Учёба бывает со звуком «пиу-пиу»? 😠
""")

chat("tr3_babaanne_emoji", "Babaannem", "B", "babaanne", "Babaannem emojileri farklı anlıyor 😂 Babaannemle Mesajlaşma", """
< Oğlum 😭😭😭
> Babaanne ne oldu?!
< Hiç. Bu emojinin güldüğünü sanıyordum :smile:
> İşten koşarak geldim :sweat:
< Gelmişken otur, yemek ye :heart:
""", """
Внучок 😭😭😭
Бабушка, что случилось?!
Ничего. Я думала, этот смайлик смеётся 🙂
Я с работы прибежал 😅
Раз пришёл, садись поешь ❤️
""")

chat("tr3_g_araba_anahtar", "Aile Grubu", "A", "group", "Aile grubu: «Arabanın anahtarı nerede?» 😂 Aile Grubu Mesajları", """
<Babam> Arabanın anahtarı nerede?
<Ablam> Can'ın cebinde
<Can> Hayır, bende değil
<Annem> Can, fotoğrafında arabada oturuyorsun :eyes:
<Can> O eski fotoğraf
<Babam> 5 dakika önce paylaşıldı :angry:
""", """
Папа: Где ключ от машины?
Сестра: У Джана в кармане
Джан: Нет, у меня нет
Мама: Джан, на твоём фото ты сидишь в машине 👀
Джан: Это старое фото
Папа: Его выложили 5 минут назад 😠
""")

chat("tr3_anne_kilo", "Annem", "A", "anne", "Annem yeni tartıyı beğenmedi 😂 Annemle Mesajlaşma", """
< Yeni tartı aldım
> İyi anne
< Yanlış gösteriyor
> Neden?
< Dün 2 kilo fazla gösterdi. Mutfağa götürdüm, şimdi et tartıyorum :smile:
""", """
Купила новые весы
Хорошо, мам
Неправильно показывают
Почему?
Вчера показали на 2 кило больше. Унесла на кухню, теперь взвешиваю мясо 🙂
""")

chat("tr3_kv_hediye", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem hediyemi komşuya verdi 🙈 Gelin ve Kayınvalide", """
< Kızım, verdiğin eşarbı komşuya verdim
> Neden anneciğim? Beğenmediniz mi?
< Beğendim. Komşu da beğendi :smile:
> Sonra?
< Sonra «Al, gelinim yine alır» dedim :love:
""", """
Дочка, платок, который ты подарила, я отдала соседке
Почему, мамочка? Не понравился?
Понравился. Соседке тоже понравился 🙂
И?
И я сказала: «Бери, невестка ещё купит» 😍
""")

chat("tr3_arkadas_tatil", "Burak", "B", "arkadas", "Burak yaz tatilini planladı 😂 Arkadaşla Mesajlaşma", """
< Bu yaz Bodrum'a gidiyoruz!
> Gidelim!
< Herkes 5 bin atsın
> Tamam…
< Neden herkes sustu? :eyes:
""", """
Этим летом едем в Бодрум!
Едем!
Каждый скидывает по 5 тысяч
Ладно…
Почему все замолчали? 👀
""")

chat("tr3_baba_otopark", "Komşu", "K", "komsu", "Komşu: «Arabanızı çeker misiniz?» 😠 Komşuyla Mesajlaşma", """
< Komşu, arabanız yolumu kapatmış
> Hemen çekiyorum
< 30 dakika oldu
> Anahtarı bulamıyorum :sweat:
< Anahtar arabada. Camdan görüyorum :angry:
""", """
Сосед, ваша машина перегородила мне дорогу
Сейчас уберу
Уже 30 минут прошло
Не могу найти ключ 😅
Ключ в машине. Я вижу через окно 😠
""", jumps={2: 28})

chat("tr3_es_dizi", "Zeynep", "Z", "es", "Zeynep: «Sadece bir bölüm» 😅 Eşimle Mesajlaşma", """
< Bir bölüm izleyip yatacağım
> Tamam
> Saat gece 2 oldu
< Bir bölüm dedim ya
> Her bölüm «sadece bir bölüm»dü :sweat:
""", """
Посмотрю одну серию и спать
Хорошо
Уже 2 часа ночи
Я же сказала одну серию
Каждая серия была «всего одной» 😅
""", at=(23, 15), jumps={2: 150})

chat("tr3_dede_whatsapp", "Dedem", "D", "dede", "Dedem arkadaşlarını WhatsApp'ta buldu 😂 Dedemle Mesajlaşma", """
< Torunum, askerlik arkadaşlarımı WhatsApp'ta buldum!
> Aferin dede!
< Şimdi grubumuz var, 15 kişi
> Ne yazıyorsunuz?
< Her sabah çiçekli «Günaydın», 15 tane :heart:
""", """
Внучок, нашёл своих армейских друзей в WhatsApp!
Молодец, дед!
Теперь у нас группа, 15 человек
Что пишете?
Каждое утро «Доброе утро» с цветами, 15 штук ❤️
""")

chat("tr3_anne_sinav", "Annem", "A", "anne", "Annem notlarımı gördü 😳 Annemle Mesajlaşma", """
< Can, notlarını gördüm
> İyi ya?
< Fizikten 45
> Ortalama bir not
< 100 üzerinden 45 ortalama mı? :angry:
""", """
Джан, я видела твои оценки
Хорошие же?
По физике 45
Средняя оценка
45 из 100 — это средняя? 😠
""")

chat("tr3_kv_dolap", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem dolabımı düzenledi 🙈 Gelin ve Kayınvalide", """
< Kızım, dolabını düzenledim
> Teşekkürler anneciğim… ama neden?
< Kıyafetlerin karmakarışıktı
> Şimdi hiçbir şeyi bulamıyorum :sweat:
< Her şey yerinde. Benim yerimde :smile:
""", """
Дочка, я навела порядок в твоём шкафу
Спасибо, мамочка… но зачем?
Одежда лежала как попало
Теперь я ничего не могу найти 😅
Всё на своих местах. На моих местах 🙂
""")

chat("tr3_abla_sac", "Ablam", "A", "abla", "Ablam saçını kestirdi 😅 Ablamla Mesajlaşma", """
< Saçımı kestirdim!
> Güzel olmuş
< Sadece «güzel» mi? :angry:
> Çok güzel!
< İlk hangi fotoğrafı gördün?
> Daha hiçbirini görmedim, atmadın ki :sweat:
""", """
Я подстриглась!
Красиво получилось
Просто «красиво»? 😠
Очень красиво!
Какое фото ты увидел первым?
Я ещё ни одного не видел, ты не прислала 😅
""")

chat("tr3_baba_balik", "Babam", "B", "baba", "Babam: «Balığa gittim» 😂 Babamla Mesajlaşma", """
< Balığa gittim :fish:
> Kaç tane tuttun?
< Henüz hiç
> O zaman fotoğrafta neden mangal yapıyorsun? :eyes:
< Balık bekliyorum :sweat:
""", """
Я на рыбалке 🐟
Сколько поймал?
Пока ни одной
Тогда почему на фото ты жаришь шашлык? 👀
Жду рыбу 😅
""")

chat("tr3_anne_buzdolabi", "Annem", "A", "anne", "Annem: «Buzdolabından hiçbir şey alma» 😂 Annemle Mesajlaşma", """
< Buzdolabından hiçbir şey alma
> Neden?
< Hepsi misafirler için
> Biz ne yiyeceğiz?
< Dünkü ekmeği :heart:
""", """
Ничего не бери из холодильника
Почему?
Всё для гостей
А мы что будем есть?
Вчерашний хлеб ❤️
""")

chat("tr3_es_vazo", "Zeynep", "Z", "es", "Zeynep annene hediye aldı 😅 Eşimle Mesajlaşma", """
< Annene hediye aldım
> Ne aldın?
< Geçen yıl bana verdiği vazoyu :smile:
> Tanır!
< Hayır, yeni kurdele bağladım :love:
""", """
Купила твоей маме подарок
Что купила?
Ту вазу, которую она мне подарила в прошлом году 🙂
Она же узнает!
Нет, я повязала новую ленту 😍
""")

chat("tr3_g_tatil_plan", "Aile Grubu", "A", "group", "Aile grubu: «Bayramda kim nereye?» 😂 Aile Grubu Mesajları", """
<Annem> Bayramda herkes bize geliyor, tamam mı?
<Ablam> Biz kayınvalidemdeyiz
<Can> Ben tatildeyim
> Ben nöbetteyim
<Babam> O zaman baklavayı ikimiz yiyeceğiz :smile:
<Annem> Herkes geliyor! :angry:
""", """
Мама: На праздник все приезжают к нам, хорошо?
Сестра: Мы у свекрови
Джан: Я в отпуске
Я: Я на дежурстве
Папа: Тогда баклаву съедим вдвоём 🙂
Мама: Все приезжают! 😠
""")

chat("tr3_babaanne_hava", "Babaannem", "B", "babaanne", "Babaannem hava durumunu telefondan iyi bilir 😂 Babaannemle Mesajlaşma", """
< Torunum, yarın yağmur yağacak
> Telefonda güneşli diyor
< Dizim ağrıyor, demek ki yağmur
> Babaanne, telefondan iyi mi biliyorsun?
< 70 yıldır hiç yanılmadı :heart:
""", """
Внучок, завтра будет дождь
В телефоне написано солнечно
У меня колено болит, значит дождь
Бабушка, ты лучше телефона знаешь?
70 лет ни разу не ошиблось ❤️
""")

chat("tr3_anne_pasta_sakla", "Annem", "A", "anne", "Annem pastayı sakladı 😂 Annemle Mesajlaşma", """
< Pastayı kim yedi?
> Hangi pasta?
< Nereye sakladığımı söylemedim
> …çamaşır makinesinde mi?
< Gördün mü! :angry:
""", """
Кто съел торт?
Какой торт?
Я не говорила, где его спрятала
…в стиральной машине?
Вот видишь! 😠
""")

chat("tr3_baba_kitap_para", "Babam", "B", "baba", "Babam: «Kitap için para mı?» 😂 Babamla Mesajlaşma", """
> Baba, kitap için 300 lira lazım
< Hangi kitap?
> Matematik
< Öğretmeninle konuştum, kitaplar ücretsiz :eyes:
> …başka kitap :sweat:
""", """
Пап, нужно 300 лир на книгу
Какую книгу?
По математике
Я говорил с твоим учителем, учебники бесплатные 👀
…другую книгу 😅
""")

chat("tr3_kv_sabah", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem sabah 6'da görüntülü aradı 🙈 Gelin ve Kayınvalide", """
< Günaydın kızım! Görüntülü arıyorum
> Anneciğim saat 6 :sweat:
< Ben çoktan kalktım, börek yaptım
> Biz uyuyorduk anneciğim :sweat:
< Görüyorum. Mutfak neden dağınık? :eyes:
""", """
Доброе утро, дочка! Звоню по видео
Мамочка, 6 часов 😅
Я давно встала, бёрек испекла
Мы спали, мамочка 😅
Вижу. Почему на кухне беспорядок? 👀
""", at=(6, 2))

chat("tr3_es_maas2", "Zeynep", "Z", "es", "Maaş yattı ve gitti 😅 Eşimle Mesajlaşma", """
> Maaş yattı mı?
< Yattı ve gitti
> Nereye?
< Senin sepetine :sweat:
> Ben bir şey sipariş etmedim
< Henüz. Sepetine bak, bir aylık plan var :rofl:
""", """
Зарплата пришла?
Пришла и ушла
Куда?
В твою корзину 😅
Я ничего не заказывала
Пока. Посмотри корзину, там план на месяц 🤣
""")

chat("tr3_komsu_su", "Komşu", "K", "komsu", "Komşu: «Tavanımızdan su damlıyor» 😠 Komşuyla Mesajlaşma", """
< Tavanımızdan su damlıyor!
> Bizden değil, şu an evde değiliz
< O zaman nereden?
> Musluğu kapatmayı unutmuşum :sweat:
""", """
У нас с потолка капает вода!
Это не от нас, нас сейчас нет дома
Тогда откуда?
Я забыл закрыть кран 😅
""")

chat("tr3_dede_harclik", "Dedem", "D", "dede", "Dedem harçlık verdi 😂 Dedemle Mesajlaşma", """
< Torunum, sana harçlık gönderdim
> Teşekkürler dede! Ne kadar?
< 20 lira
> Dede…
< Bizim zamanımızda 20 lirayla ev alınırdı :smile:
""", """
Внучок, отправил тебе карманные
Спасибо, дед! Сколько?
20 лир
Дед…
В наше время на 20 лир можно было дом купить 🙂
""")

chat("tr3_anne_komsu_gelin", "Annem", "A", "anne", "Annem: «Komşunun gelini her gün arıyor» 🙈 Annemle Mesajlaşma", """
< Komşunun gelini kayınvalidesini her gün arıyormuş
> Güzel
< Zeynep beni aramadı
> Dün aradı ya anne
< Dün dündü :heart:
""", """
Невестка соседки звонит свекрови каждый день
Хорошо
А Зейнеп мне не позвонила
Она же вчера звонила, мам
Вчера — это было вчера ❤️
""")

chat("tr3_g_dugun_kiyafet", "Aile Grubu", "A", "group", "Aile grubu: «Düğüne kim geliyor?» 😂 Aile Grubu Mesajları", """
<Babam> Cumartesi düğün var. Kim geliyor?
<Ablam> Ben! Ama giyecek bir şeyim yok
<Annem> Benim de yeni elbisem yok
> Benim param yok :sweat:
<Babam> O zaman herkes evde kalsın, ben tek giderim :smile:
""", """
Папа: В субботу свадьба. Кто идёт?
Сестра: Я! Но мне нечего надеть
Мама: У меня тоже нет нового платья
Я: У меня нет денег 😅
Папа: Тогда все сидят дома, я пойду один 🙂
""")

chat("tr3_baba_wifi", "Babam", "B", "baba", "Babam Wi-Fi şifresini değiştirdi 😂 Babamla Mesajlaşma", """
< Wi-Fi şifresini değiştirdim
> Neden baba?
< Yeni şifre: «öncedersleriniyap»
> Büyük harfle mi?
< Hayır. Şu an büyük harfin zamanı değil, ders yap :angry:
""", """
Я поменял пароль от Wi-Fi
Почему, пап?
Новый пароль: «сначаласделайуроки»
С большой буквы?
Нет. Сейчас не время для больших букв, делай уроки 😠
""")

chat("tr3_es_mobilya", "Zeynep", "Z", "es", "Zeynep: «Sadece mobilyaya bakacağız» 😂 Eşimle Mesajlaşma", """
< Hafta sonu sadece mobilyaya bakalım
> Sadece bakacak mıyız?
< Evet, hiçbir şey almıyoruz
> Emin misin?
< Eminim. Sadece mutfak, dolap ve koltuk :love:
""", """
На выходных просто посмотрим мебель
Просто посмотрим?
Да, ничего не покупаем
Уверена?
Уверена. Только кухню, шкаф и диван 😍
""")

chat("tr3_babaanne_patates", "Babaannem", "B", "babaanne", "Babaannem köyden koli gönderdi ❤️ Babaannemle Mesajlaşma", """
< Torunum, otobüsle sana koli gönderdim
> Ne var babaanne?
< Tarhana, salça, peynir, reçel ve bir tavuk
> Tavuk mu?!
< Canlı. Yumurtlar :heart:
> Babaanne 9. katta oturuyorum :sweat:
""", """
Внучок, отправила тебе с автобусом посылку
Что там, бабушка?
Тархана, томатная паста, сыр, варенье и одна курица
Курица?!
Живая. Несётся ❤️
Бабушка, я живу на 9 этаже 😅
""")

chat("tr3_kv_sevmek", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem: «Oğlum zayıflamış» 🙈 Gelin ve Kayınvalide", """
< Kızım, oğlum zayıflamış
> Anneciğim, 5 kilo aldı :sweat:
< O stresten
> Hangi stresten?
< Senin evinde yemek az olduğundan :smile:
""", """
Дочка, мой сын похудел
Мамочка, он набрал 5 кило 😅
Это от стресса
От какого стресса?
Что у тебя дома мало еды 🙂
""")

chat("tr3_arkadas_kosu", "Can", "C", "arkadas", "Can koşuya başladı 😂 Arkadaşla Mesajlaşma", """
< Bugünden itibaren her sabah koşuyorum!
> Aferin
< Bir saat koştum!
> Kaç kilometre?
< Fırına kadar gidip geldim. Simitle :smile:
""", """
С сегодняшнего дня бегаю каждое утро!
Молодец
Бегал целый час!
Сколько километров?
До пекарни и обратно. С симитом 🙂
""")

chat("tr3_anne_iade", "Annem", "A", "anne", "Annem dolandırıcıyı nasıl kandırdı 😂 Annemle Mesajlaşma", """
< Oğlum, bankadan aradılar, şifremi sordular
> Anne, hiçbir şey söyleme!
< Söylemedim
> Aferin!
< Onlara «Yemek yediniz mi?» diye sordum. Telefonu kapattılar :smile:
""", """
Сынок, звонили из банка, спросили пароль
Мама, ничего не говори!
Не сказала
Молодец!
Я у них спросила: «Вы поели?» Они бросили трубку 🙂
""")

chat("tr3_g_babaanne_yanlis", "Aile Grubu", "A", "group", "Babaannem sesli mesajı yanlış gruba attı 😳", """
<Babaannem> [voice 0:48]
<Ablam> Babaanne bu ne?
<Babaannem> Komşuya dedikodu anlattım
<Annem> Bu aile grubu anne :sweat:
<Babam> Devam et anne, komşu kim? :eyes:
""", """
Бабушка: 🎤 Голосовое 0:48
Сестра: Бабушка, это что?
Бабушка: Рассказала соседке сплетню
Мама: Мама, это семейная группа 😅
Папа: Продолжай, мама, а кто соседка? 👀
""")

chat("tr3_baba_tavla", "Babam", "B", "baba", "Babam tavlada yenildi 😂 Babamla Mesajlaşma", """
< Kahvede tavla oynadık
> Kazandın mı baba?
< Rakip çok iyiydi
> Kimdi?
< Annen. Kahveye o da gelmiş :sweat:
""", """
Играли в нарды в кофейне
Выиграл, пап?
Соперник был очень сильный
Кто это был?
Твоя мама. Она тоже пришла в кофейню 😅
""")

chat("tr3_kv_isim", "Kayınvalidem", "K", "kayinvalide", "Kayınvalidem torununa isim buldu 🙈 Gelin ve Kayınvalide", """
< Kızım, torunuma isim buldum
> Hangi isim anneciğim?
< Dedesinin adı
> Biz zaten isim koyduk :smile:
< Tamam, ben evde ona dedesinin adıyla seslenirim :smile:
""", """
Дочка, я нашла имя для внука
Какое, мамочка?
Имя дедушки
Мы уже дали имя 🙂
Хорошо, дома я буду звать его именем дедушки 🙂
""")

chat("tr3_es_parola", "Zeynep", "Z", "es", "Zeynep: «Telefonunun şifresini neden değiştirdin?» 👀 Eşimle Mesajlaşma", """
< Telefonunun şifresini neden değiştirdin?
> Güvenlik için
< Kimden?
> Şey… sana sürpriz :sweat:
< Tamam. Yarın sürprizi bekliyorum :love:
> Şimdi sürpriz bulmam lazım :sweat:
""", """
Почему ты сменил пароль на телефоне?
Для безопасности
От кого?
Ну… это сюрприз для тебя 😅
Хорошо. Завтра жду сюрприз 😍
Теперь придётся найти сюрприз 😅
""")

chat("tr3_anne_zaman", "Annem", "A", "anne", "Annem: «Kaçta evdesin?» 😂 Annemle Mesajlaşma", """
< Kaçta evdesin?
> 10 dakikaya
< Bir saat oldu
> Trafik
< Sen yürüyordun :eyes:
""", """
Во сколько будешь дома?
Через 10 минут
Уже час прошёл
Пробки
Ты же пешком шёл 👀
""", jumps={2: 55})

# с 02.01 (после «tr_g_apartman» 01.01): новые 31.12 через одну со старыми — новые сделаны по разбору
_new31 = [k for k in CHATS if k.startswith("tr3_")]
_j = ORDER.index("tr_g_apartman") + 1
_old = [k for k in ORDER[_j:] if k not in _new31]
_mix = []
while _new31 or _old:
    if _new31:
        _mix.append(_new31.pop(0))
    if _old:
        _mix.append(_old.pop(0))
ORDER = ORDER[:_j] + _mix
assert sorted(ORDER) == sorted(CHATS), set(CHATS) ^ set(ORDER)
