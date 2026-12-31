"""Flagball Arena → English text stories (H62, 06.12.2026, Михаил: «попробуй туда какие-нибудь сюжетные интересные
заложить, которые их цепляют»). Гонки упёрлись в ~1K; зрители — США, Индонезия, Вьетнам, Филиппины (английский).
В нише английских переписок тесно, выстреливают истории с поворотом в конце — так и пишем.

Запись: chat(key, who, avatar, color, title, msgs)
  msgs — «< текст» — собеседник, «> текст» — «я», «<Имя> текст» — групповой чат.
  эмодзи — :smile: :eyes: :love: :sweat: :heart: :rofl: :photo: :angry: :think: :pray: :cake: :tree: :money: :ok: :laugh:
Очередь — ORDER (с 09.12.2026 — 3 в день: 04:30, 14:00 и 00:30 МСК, ci_run.CHAT_HOURS). Праздничные — SEASON_0912.
"""
import re

CHATS = {}
COL = {"mom": (214, 120, 120), "dad": (96, 140, 190), "wife": (196, 110, 160), "unk": (140, 140, 150),
       "gma": (200, 150, 90), "gpa": (150, 120, 90), "boss": (120, 120, 130), "group": (40, 140, 150),
       "nb": (150, 130, 90), "sis": (210, 130, 150), "bro": (90, 130, 170), "bff": (220, 100, 120),
       "drv": (220, 165, 40), "land": (110, 110, 110), "kid": (110, 150, 110)}
NAMES = {"Mom": (190, 80, 110), "Dad": (60, 110, 180), "Sis": (200, 120, 60), "Bro": (70, 150, 80),
         "Grandma": (160, 120, 60), "Grandpa": (120, 100, 80), "Boss": (90, 90, 160), "Kevin": (60, 140, 140),
         "Sarah": (170, 90, 170), "Mike": (110, 130, 60)}


def chat(key, who, avatar, color, title, msgs, **kw):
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
    names = sorted({m[2] for m in out if len(m) > 2})
    d = dict(who=who, avatar=avatar, color=COL.get(color, color), msgs=out, title=title, **kw)
    if names:
        d["names"] = {n: NAMES.get(n, (60, 120, 170)) for n in names}
        d.setdefault("status", f"{len(names) + 1} members")
    assert key not in CHATS, key
    CHATS[key] = d


chat("en_mom_house", "Mom", "M", "mom", "Mom sold the house… but there's a twist 😳", """
< Your father and I sold the house
> WHAT?? Where am I supposed to live?
< You're 34, sweetie. In your apartment
> I don't have an apartment. I live with you
< Exactly :smile:
< Your boxes are by the front door :heart:
""")

chat("en_wrong_number", "Unknown number", "?", "unk", "He texted the wrong number… she wasn't a stranger 😳", """
< Hey it's Jake from last night! Had a great time :love:
> Sorry, wrong number
< Oh no. She gave me a fake number :sweat:
> Ouch. Want some advice?
< Sure
> Next time don't talk about crypto for 2 hours
< …How do you know about the crypto?
> I'm her sister. She's sitting right next to me :smile:
""")

chat("en_grandma_scam", "Unknown number", "?", "unk", "Scammer texted the wrong grandma 💀", """
< Hi Grandma! It's me, I lost my phone. Can you send $500?
> Oh sweetie! Which grandson is this?
< Your favorite one :smile:
> Michael?
< Yes! Michael!
> That's strange. Michael is sitting here eating my cookies
< …
> Don't worry, honey. I called the police. They're great at finding lost phones :smile:
""")

chat("en_boss_beach", "Boss", "B", "boss", "Called in sick… forgot the boss follows him 💀", """
> I can't come in today. I'm really sick :sweat:
< Oh no! Rest up
> Thanks, boss
< By the way, nice tan in your beach story today :smile:
> …
< Bring me a coconut. See you at 8 tomorrow :ok:
""")

chat("en_group_news", "Family Group", "F", "group", "\"I have BIG news\" — the family group chat lost it 😂", """
<Sis> I have BIG news!!
<Mom> ARE YOU PREGNANT??
<Dad> I'M GOING TO BE A GRANDPA?!
<Grandma> I'm already knitting!!
<Sis> …I got a dog :photo:
<Mom> Oh.
<Dad> Welcome to the family, buddy :heart:
""")

chat("en_dad_library", "Dad", "D", "dad", "\"I'm at the library, Dad\" 📚 …Dad: turn around 😳", """
< Where are you?
> At the library, studying :pray:
< Which library?
> City library
< Funny. Your location says you're at the mall
> The library is inside the mall now
< Turn around.
> …Hi Dad :sweat:
""")

chat("en_wife_flowers", "Wife", "W", "wife", "\"I'm bringing you flowers\" — wife knew instantly 😂", """
> I'm bringing you flowers :love:
< What did you do?
> Nothing! Can't I just be nice?
< Last time you brought flowers, you crashed the car
> …
< What did you hit?
> The car is totally fine!
> Just the garage door :sweat:
""")

chat("en_neighbor_book", "Neighbor", "N", "nb", "Neighbor opened my package… and saw THIS 😳", """
< Hi! I think I got your package by mistake
> Oh thank you! I'll come grab it
< Sorry, I opened it. Thought it was mine
> No problem :smile:
< Nice book by the way. "How to Deal With Annoying Neighbors" :smile:
> …It's a gift :sweat:
""")

chat("en_mom_lol", "Mom", "M", "mom", "Mom thought LOL means \"lots of love\"… for a week 💀", """
< Got promoted at work today! LOL
> Congrats Mom! But why LOL?
< Lots of love :heart:
> Mom… LOL means "laughing out loud"
< Oh no
< I've been writing it to my new boss all week
> What did you write?
< "Sorry I'm late again LOL" :sweat:
""")

chat("en_sis_car", "Sis", "S", "sis", "Sister asked to borrow my car… a little too late 😂", """
< Can I borrow your car tonight?
> No
< Please! I'll fill the tank
> No
< I'll wash it too
> …Fine
< Thanks!! Which side is the gas tank on? :smile:
> Wait. Where are you?
< At the gas station :love:
""")

chat("en_group_dad_jokes", "Family Group", "F", "group", "Who added Dad to the group chat?! 😭", """
<Dad> I'm reading a book about anti-gravity
<Sis> ?
<Dad> I can't put it down :rofl:
<Bro> Who added Dad?
<Mom> I did. He was lonely
<Dad> I'm not lonely. I'm alone-ly :smile:
<Bro> Leaving the group
<Dad> Wait! I have a million of these
<Bro> That's why.
""")

chat("en_landlord", "Landlord", "L", "land", "\"Can I pay rent next week?\" Landlord saw everything 😳", """
> Can I pay rent next week? Money is tight :pray:
< Sure. Nice new PlayStation in your window btw
> It's my roommate's
< You don't have a roommate
> …He's new
< Great. Then rent doubles :smile:
""")

chat("en_grandpa_tiktok", "Grandpa", "G", "gpa", "Grandpa tried to FaceTime me… now he's famous 😂", """
< Can you see me?
> Grandpa, I only see the ceiling
< How about now?
> Now I see your ear :smile:
< Never mind. I called to say I'm on TikTok now
> You?! On TikTok?
< 2 million views already
> WHAT? Of what?
< Me trying to FaceTime you :smile:
""")

chat("en_meatloaf", "Mom", "M", "mom", "Sent it to the wrong chat… Mom read it 💀", """
> Ugh, Mom made meatloaf AGAIN :angry:
> Wait
> That was for Jake :sweat:
< I know
< Jake is coming to dinner. He LOVES my meatloaf :smile:
< And you're doing the dishes :heart:
""")

chat("en_screen_time", "Mom", "M", "mom", "\"Mom, why is my phone locked??\" 😂", """
> Mom, why is my phone locked??
< Screen time limit :smile:
> I need it for school!
< Which subject?
> …Biology
< Perfect. Go outside and study a tree :tree:
""")

chat("en_bff_crush", "Bestie", "B", "bff", "My crush liked my best friend's photo… then THIS happened 😍", """
< OMG your crush just liked my photo
> WHAT? Which photo??
< The one with YOU in it :love:
> Wait, really?
< He zoomed in on your face and everything
> How do you know he zoomed in?
< Because he just asked me if you're single :smile:
""")

chat("en_wife_sofa", "Wife", "W", "wife", "Wife bought \"something small\"… 😳", """
< I bought something small today :smile:
> How small?
< Tiny
< :photo:
> THAT'S A SOFA
< It's a small sofa
> Where will it even go?
< Where your gaming chair was :love:
""")

chat("en_new_number", "Unknown number", "?", "unk", "\"Hi it's Mom, new number\" — scam or real? 😂", """
< Hi it's Mom! New number :heart:
> Prove it. What's my nickname?
< Sweetie?
> Nope. Nice try, scammer :smile:
< "Captain Messy Room"?
> …Hi Mom :sweat:
""")

chat("en_group_lasagna", "Family Group", "F", "group", "Nobody could come to dinner… until Mom said ONE word 😂", """
<Mom> Dinner at 7! Who's coming?
<Bro> Can't, working late
<Sis> Can't, studying
> Busy, sorry
<Mom> Ok. I'll eat the lasagna alone
<Bro> On my way
<Sis> Studying can wait
> Already in the car :rofl:
<Dad> I live here and nobody asked me
""")

chat("en_party", "Mom", "M", "mom", "\"Can I go to a party Friday?\" Mom found out WHERE 😳", """
> Mom, can I go to a party on Friday?
< Whose party?
> Emma's
< Emma's mom says there is no party
> …It's a small party
< Emma's mom says it's at OUR house :eyes:
> Surprise? :sweat:
""")

chat("en_cat_sitter", "Neighbor", "N", "nb", "Neighbor fed my cat for a week… plot twist 😳", """
< Your cat is doing great! Fed him twice a day
> Thank you so much!!
< He's so friendly
> Friendly? My cat hates everyone
< :photo:
< Isn't this him?
> …That's not my cat
< Then whose cat have I been feeding all week? :eyes:
""")

chat("en_bro_haircut", "Bro", "B", "bro", "Brother cut his own hair to save money 💀", """
< Cut my own hair to save money :smile:
< :photo:
> How much did you save?
< $30
> And how much will the hat cost? :rofl:
""")

chat("en_job_mom", "Mom", "M", "mom", "\"Mom, I got the job!\" Mom: \"I know\" 😳", """
> Mom, I got the job!!
< I know :smile:
> How do you know?
< The manager is my friend from yoga
> MOM. Did you get me this job?
< No, sweetie. You did. I just told her you're very tidy
> I'm not tidy
< You are now. She's coming to dinner on Sunday :heart:
""")

chat("en_uber", "Driver", "D", "drv", "\"I'm here, white Toyota\" — the driver tried 😂", """
< I'm here
> Where? I don't see you
< White Toyota
> There are 6 white Toyotas here :sweat:
< I'm waving
> Everyone is waving :rofl:
""")

chat("en_mom_visit", "Mom", "M", "mom", "Mom: \"We're coming to visit!\" Me: \"When?\" 😳", """
< Dad and I are coming to visit you this weekend! :heart:
> Great! When?
< Now. We're outside :smile:
> My apartment is a mess :sweat:
< We know. We can see through the window
""")

chat("en_office_lunch", "Office", "O", "group", "Someone ate my lunch at work… the boss confessed 💀", """
<Kevin> Who ate my lunch from the fridge?? :angry:
<Sarah> Not me
<Mike> Not me either
<Boss> Whoever it was, that fish was amazing
<Kevin> Boss
<Kevin> That wasn't fish
<Kevin> That was the office cat's food :eyes:
""")

chat("en_kid_gift", "Son", "S", "kid", "Kid asked for $20… for my birthday present 😂", """
< Dad, can I have $20?
> What for?
< I'm saving for your birthday present :smile:
> Aww, ok :heart:
< Happy birthday Dad! Here's $20 :cake:
> …That's my $20
< It's the thought that counts :smile:
""")

chat("en_grandma_wifi", "Grandma", "G", "gma", "Grandma paid for the internet… waiting at the door 😂", """
< Sweetie, I paid for the internet today
> Great job, Grandma :smile:
< So when do they deliver it?
> It's already working
< But I left the door open all day and nobody came :think:
""")

chat("en_gf_nothing", "Babe", "B", "bff", "\"I don't want anything for my birthday\" 💀", """
> What do you want for your birthday?
< Nothing :smile:
> Really?
< Really
> Ok :ok:
< You got me NOTHING?! :angry:
> You said nothing!
< When a girl says nothing, she means EVERYTHING :angry:
""")

chat("en_dad_signature", "Dad", "D", "dad", "Dad signs every text… then drops THIS 😳", """
< Hello son. Are you coming home for the holidays? Love, Dad
> Dad, you don't have to sign your texts :smile:
< Ok. Love, Dad
> Yes, I'm coming
< Good. Your mother says bring a date. Love, Dad
> I don't have a date
< She already invited one for you. Love, Dad :sweat:
""")


# ───────── 08.12.2026: голосовые, пропущенные, удалённые, стикеры, картинки ─────────
# Михаил: «американский давай попробуем». [voice 0:42], [call], [deleted], [sticker:laugh], [photo:en_…]
# (картинки — brand/photos ветки quotes, brand/make_photos.py; людей и чужих логотипов нет).
# В очереди через одну со старыми (см. NEW_0812 внизу) — чтобы сравнить с обычными в те же дни.

chat("en_mom_calls", "Mom", "M", "mom", "Mom called me 4 times… for THIS 😳", """
< [call]
< [call]
< [call]
< [call]
> MOM?? What happened?? Are you ok??
< Yes
< How do I send a heart?
> You just type it
< :heart:
< Oh. Ok. Bye :heart:
""")

chat("en_gf_deleted", "Emma", "E", "bff", "She deleted the message… but I saw the notification 👀", """
< [deleted]
> I saw the notification
< What notification?
> "Don't tell him about Saturday"
< Oh. Wrong chat :sweat:
> What's on Saturday?
< Nothing!!
> My mom just texted me "act surprised on Saturday" :eyes:
< YOUR MOM IS IN THE GROUP CHAT?? :angry:
""")

chat("en_dad_voice", "Dad", "D", "dad", "Dad sent a 4-minute voice message… I should've listened 😳", """
< [voice 4:37]
> Dad, I'm at work. Can you just text it?
< Ok
< I'm outside your office
> Why??
< It's in the voice message :angry:
> Ok I listened
> WHY DID YOU BRING A GOAT?? :eyes:
< It was in the voice message :angry:
""")

chat("en_wife_card", "Wife", "W", "wife", "He used our joint card… then she checked the balance 😳", """
< How was dinner with the guys? :smile:
> Amazing. Best steak of my life :love:
< Which card did you use?
> The joint one
< [photo:en_balans_0]
< Hope the steak was worth it :angry:
> Payday is in 5 days :sweat:
< Great. You're cooking for 5 days :smile:
""")

chat("en_report_card", "Mom", "M", "mom", "I told Mom the school system had a glitch… 😳", """
< Your report card came :smile:
> Mom, the school system has a glitch
< What glitch?
> My math grade should be an A
< [photo:en_kundalik_2]
< I called your teacher. No glitch :angry:
> Then I'm sleeping at Kevin's tonight :sweat:
< Kevin's mom is sitting next to me :smile:
""")

chat("en_grandma_snow", "Grandma", "G", "gma", "Grandma offered to pay me to stay home… then she asked how much 😂", """
< [photo:en_ob_havo]
< Don't go to work today sweetie. Stay home
> Grandma, I'll lose a day's pay :sweat:
< I'll pay you :heart:
> Really? :love:
< How much do you make a day?
> $180
< Wear a warm coat sweetie :smile:
""")

chat("en_wife_receipt", "Wife", "W", "wife", "She went grocery shopping… then sent me the receipt 😳", """
< Back from the store :smile:
> What did you get?
< [photo:en_chek]
> $101?? :eyes:
< I got you a cake too :love:
> A $38 cake??
< You love chocolate :smile:
> You put me on a diet last week
< Exactly. I'll eat it :smile:
""")

chat("en_ride_receipt", "Driver", "D", "drv", "The driver said $40… then sent the receipt 😳", """
> Hi, how much from downtown to the airport?
< About $40
> Deal
< [photo:en_taksi_narx]
> $148?? 62 MILES?? :eyes:
< There was traffic. I took a shortcut :smile:
> Through Canada?? :angry:
""")

chat("en_mom_battery", "Mom", "M", "mom", "Mom texted: \"If my phone dies, don't panic\" 😅", """
< Where are you?
> On my way, Mom
< [photo:en_batareya]
< If my phone dies, don't panic
> Put it on the charger then
< You took the charger :angry:
> …I'll bring it back :sweat:
""")

chat("en_dad_steps", "Dad", "D", "dad", "The doctor told Dad: 10,000 steps a day… 😂", """
< [photo:en_qadam]
< 312 steps today :smile:
> Dad, the doctor said 10,000 a day
< I'll do the rest tomorrow
> Tomorrow you'd need 19,688 :eyes:
< Then the day after :sweat:
""")

chat("en_payday", "Wife", "W", "wife", "PAYDAY! Then my wife made a list 😂", """
> [photo:en_balans_oylik]
> PAYDAY! :money:
< YAY! :love:
< A new coat for me, shoes for the kids, a gift for my mom…
> Wait. I haven't bought anything for myself
< I'll get you… a coffee :smile:
""")

chat("en_group_pizza", "Family", "F", "group", "Who ate the last slice? Dad deleted his answer 👀", """
<Mom> Who ate the last slice of pizza? :angry:
<Bro> Not me
<Sis> Not me
<Dad> [deleted]
<Sis> Dad deleted "it was delicious" :eyes:
<Dad> That was about something else
<Mom> [voice 0:52]
<Dad> Ok fine. It was me :sweat:
""")

chat("en_gf_stickers", "Emma", "E", "bff", "My girlfriend only answers in stickers… 😳", """
> Are you mad at me?
< [sticker:ok]
> That's a yes
< [sticker:think]
> Is it because I forgot our anniversary?
< [sticker:angry]
> It's tomorrow, right?
< It was YESTERDAY
> [call]
< Don't call. Bring flowers :love:
""")

# ---------------------------------------------------------------------------------------------------------
# 08.12.2026 (проверка каналов по просьбе Михаила): +35 историй — очередь кончалась ~27.12. Праздничные (снег,
# свитера, эльф, Рождество 24–25.12, канун Нового года, 1–3.01) стоят на свои даты: SEASON_0912 ниже — номер места
# в очереди; с 09.12 переписки выходят в 14:00 и 00:30 МСК, чётное место = 00:30 МСК = 16:30 Нью-Йорка того же дня.

chat("en_snow_day", "Mom", "M", "mom", "SNOW DAY! Then Mom made plans for me 😭", """
< School is closed tomorrow. SNOW DAY :tree:
> YESSS! I'm sleeping until noon
< Great. Then you'll have energy to shovel the driveway
< And the neighbor's
> Why the neighbor's??
< I told her you'd do it. For free :heart:
""")

chat("en_ugly_sweater", "Wife", "W", "wife", "Ugly sweater party… she picked my BEST sweater 💀", """
< Ugly sweater party tonight! Wear your ugliest one
> I don't have an ugly sweater
< Wear the one you wore to my parents' dinner
> That's my BEST sweater :eyes:
< I know :smile:
""")

chat("en_elf_shelf", "Son", "S", "kid", "The Elf ate the last cupcake… Dad had crumbs on his shirt 👀", """
< Mom, the Elf on the Shelf moved again!
> Wow! Christmas magic!
< He's on the fridge now. And he ate the last cupcake
> Elves love cupcakes
< Then why does Dad have crumbs on his shirt? :eyes:
""")

chat("en_xmas_santa", "Son", "S", "kid", "My son asked if Santa is real… then he dropped THIS 😳", """
< Dad, is Santa real?
> Of course, buddy
< Then why does his handwriting look like yours?
> Santa is very busy. I help him
< Ok. Then tell him I know where the presents are
< In the garage. Behind the tires :smile:
> …Merry Christmas :sweat:
""")

chat("en_secret_santa", "Office", "O", "group", "Office Secret Santa went wrong 💀", """
<Boss> Secret Santa reveal tomorrow! $20 limit
<Kevin> Who got the mug that says "World's Okayest Employee"?
<Sarah> Me :angry:
<Kevin> Wasn't me
<Mike> Wasn't me
<Boss> It was me. Merry Christmas, Sarah :smile:
""")

chat("en_lights_neighbor", "Neighbor", "N", "nb", "My neighbor loved my Christmas lights… then THIS 😳", """
< Hey, your Christmas lights are amazing!
> Thanks! 4,000 bulbs :tree:
< Can you see them from space?
> Haha probably
< Because I can see them from my bedroom
< At 3 AM. Every night :angry:
""")

chat("en_family_photo", "Family", "F", "group", "Mom planned the Christmas card photo… Dad had other plans 😂", """
<Mom> Christmas card photo Saturday! Everyone wears RED
<Bro> Ok
<Sis> Ok
<Dad> I'll wear green
<Mom> RED
<Dad> [voice 0:03]
<Sis> Dad just said "I'm the tree" :rofl:
""")

chat("en_dad_lights", "Dad", "D", "dad", "Dad fixed the Christmas lights… in one step 😂", """
< Son, the Christmas lights don't work
> Did you check the fuse?
< Yes
> Did you check every bulb?
< Yes. All 300
> Is it plugged in?
< …
< Merry Christmas :tree:
""")

chat("en_airport", "Mom", "M", "mom", "Mom picked me up from the airport… a day early 😂", """
< Your flight lands at 6?
> Yes! Can you pick me up?
< Of course. I'm here
> Mom, I land TOMORROW at 6
< I know. Parking is crazy, I wanted a good spot :heart:
""")

chat("en_xmas_gift", "Wife", "W", "wife", "'Surprise me' she said… then she listed everything 😂", """
> What do you want for Christmas?
< Surprise me :love:
> Ok
< Not a vacuum
> Ok
< Not a gym membership
> Ok
< Why do you keep saying ok? :eyes:
> I'm at the store. Returning things :sweat:
""")

chat("en_cookies_santa", "Son", "S", "kid", "My kid tested if Santa is real… with salty cookies 💀", """
< Dad, did Santa eat the cookies?
> Yes! All of them
< Even the ones I made with salt instead of sugar?
> …
> Santa loves salt
< Then why did you drink 3 glasses of water at midnight? :eyes:
""")

chat("en_return_gift", "Wife", "W", "wife", "Returning gifts… ran into my mother-in-law 😳", """
< Where are you?
> Returning the sweater your mom got me
< She's at the same store
> WHAT
< Returning the scarf you got her :smile:
""")

chat("en_regift", "Sis", "S", "sis", "My sister found out I re-gifted her present 💀", """
< Thanks for the candle! :heart:
> You're welcome! Picked it myself
< Sweet. There was a card inside
> Oh?
< "Merry Christmas Jessica, love Aunt Linda" :eyes:
> …Merry Christmas Jessica :sweat:
""")

chat("en_fruitcake", "Grandma", "G", "gma", "Grandma caught me lying about her fruitcake 💀", """
< Did you get my fruitcake?
> Yes Grandma, thank you!
< Did you eat it?
> Of course! Delicious :love:
< Interesting
< I mailed it to your brother :eyes:
""")

chat("en_nye", "Squad", "S", "group", "New Year's Eve: I went to the wrong party 💀", at=(23, 57), msgs="""
<Kevin> Where is everyone? It's 11:58!
<Sarah> Stuck in traffic
<Mike> Still looking for my shoes
> I'm at the party. Alone. With the host's dog :sweat:
<Kevin> Wait, which party?
> 1520 Oak Street
<Kevin> We're at 1520 Oak AVENUE :rofl:
""")

chat("en_resolution", "Bro", "B", "bro", "New year, new me… day 1 💀", """
< New year, new me :ok:
> What's the resolution?
< Gym every day
> Proud of you bro
< Day 1 done
> Nice! How was it?
< I found where it is :sweat:
""")

chat("en_boss_ny", "Boss", "B", "boss", "Boss approved my vacation… at the holiday party 😂", """
< Happy New Year, team!
< Quick question: who's in the office on Jan 2?
> Not me, I'm on vacation
< Who approved your vacation?
> You did
< When??
> At the holiday party. On the dance floor :smile:
""")

chat("en_wife_diet", "Wife", "W", "wife", "She started her diet… I helped 😂", """
< I'm starting my diet today
> Proud of you :heart:
< Hide the cookies please
> Done
< Where?
> Somewhere you'll never find them :cake:
< You ATE them?! :angry:
""")

chat("en_mom_typo", "Mom", "M", "mom", "Mom said I'm her favorite… then she sent it to my brother 💀", """
< Happy birthday to my favorite son! So prod of you
> Prod? :smile:
< PROUD. Stupid phone
< Also I'm sorry
> For what?
< I sent the same message to your brother :sweat:
""")

chat("en_dad_venmo", "Dad", "D", "dad", "Dad sent me $50… or did he? 😂", """
< Sent you $50 for lunch :ok:
> Thanks Dad!! :love:
> Wait
> It says you REQUESTED $50 :eyes:
< That button was bigger :sweat:
""")

chat("en_teacher_mom", "Mom", "M", "mom", "My teacher emailed my mom… 😳", """
< Why did your teacher email me?
> Which teacher?
< Mrs. Parker
> I don't know :sweat:
< She says you're doing great and she's proud of you :heart:
> Oh
< Who are you and what did you do with my son? :eyes:
""")

chat("en_dog_love", "Babe", "B", "bff", "She asked if I love her more than my dog 💀", """
< Can I ask you something?
> Sure
< Do you love me more than your dog?
> …
< Why are you typing for 5 minutes? :angry:
> I'm asking the dog :sweat:
""")

chat("en_landlord_heat", "Landlord", "L", "land", "Landlord said wait a week… so I did the same 😂", """
> The heat is broken again
< I'll send someone next week
> It's 40 degrees in here
< Wear a sweater :smile:
> Ok. I'll pay rent next week then :smile:
< Technician is on his way :sweat:
""")

chat("en_grandpa_emoji", "Grandpa", "G", "gpa", "Grandpa learned what this emoji means 💀", """
< Happy birthday kiddo :rofl:
> Thanks Grandpa! Why the crying face?
< That's crying? I thought it was a happy face
< I've been sending it to everyone for a year
< I sent it to the pastor when he said he's retiring :sweat:
""")

chat("en_mom_print", "Mom", "M", "mom", "Mom tried to print from her phone… 😂", """
< How do I print from my phone?
> Tap the three dots, then Print
< Ok
< Nothing happened
> Is the printer on?
< We don't have a printer :think:
""")

chat("en_sis_wedding", "Sis", "S", "sis", "My sister asked me to be maid of honor… then the price 💀", """
< I'M ENGAGED!!! :love:
> OMG congrats!!! When's the wedding?
< June. You're my maid of honor!
> I'd love to!!
< The dress is $600 :money:
> …I'd love to send a card :sweat:
""")

chat("en_dad_wifi", "Dad", "D", "dad", "Dad asked for the WiFi password… 😂", """
< What's the WiFi password?
> It's on the router
< It says "password"
> Yes. That's the password
< So I typed "it's on the router" for nothing? :think:
""")

chat("en_lost_dog", "Neighbor", "N", "nb", "Neighbor found my dog… now he lives there 😂", """
< Is this your dog? He's in my yard
> Yes! So sorry, I'll come get him
< No rush. He's eating my steak
> I'm SO sorry
< Don't be. I'm grilling him another one :love:
""")

chat("en_grandma_cookies", "Grandma", "G", "gma", "Grandma's secret cookie recipe 😂", """
> Grandma, your cookies are amazing! What's the secret?
< Love :heart:
> Aww
< And three sticks of butter
< Per cookie :smile:
""")

chat("en_kid_spelling", "Son", "S", "kid", "My son asked how to spell 'grounded'… 😳", """
< Mom, how do you spell "definitely"?
> D-E-F-I-N-I-T-E-L-Y
< Thanks
< And "grounded"?
> Why?
< Asking for a friend :sweat:
""")

chat("en_husband_dinner", "Husband", "H", "dad", "My husband said he's 'making dinner' 😂", """
< I'm making dinner tonight :smile:
> Wow! What are you making?
< Reservations
< 7 PM. Wear the blue dress :heart:
""")

chat("en_roommate", "Roommate", "R", "bro", "My roommate's yogurt said JASON… 😂", """
< Did you eat my yogurt?
> No
< It had my name on it
> I didn't see a name
< It says JASON in huge letters
> I thought that was the brand :sweat:
""")

chat("en_interview", "Bestie", "B", "bff", "'Don't call us, we'll call you' — good sign? 💀", """
< How did the interview go?
> Great! They loved me
< Did they say when they'll call?
> They said "don't call us, we'll call you"
< …
> That's good, right? :smile:
""")

chat("en_dad_car", "Dad", "D", "dad", "Dad was being REALLY nice with my car… 😳", """
< Took your car for a wash :ok:
> Aw thanks Dad!
< And an oil change
< And new tires
> You're the best!! :love:
< And there's a small dent. That's why I did everything else :sweat:
""")

chat("en_wife_asleep", "Wife", "W", "wife", "'Are you asleep?' 💀", """
< Are you asleep?
> Yes
< Then why are you answering?
> I'm sleep-texting
< Great. Sleep-walk the trash outside :angry:
""")


# 08.12.2026 23:59 (Михаил: «Может по 3 надо было?» — три истории в день): ещё 25 историй.

chat("en_mom_story", "Mom", "M", "mom", "Too sick for Sunday dinner… Mom checked my story 💀", """
< I saw your post :heart:
> Which one?
< The one where you're "too sick" for Sunday dinner
> Mom, I really am sick
< Then who's at the concert in your story? :eyes:
> That's an old video
< It says LIVE :angry:
""")

chat("en_dad_netflix", "Dad", "D", "dad", "Dad asked for the Netflix password… whose account is it? 😳", """
< What's the Netflix password?
> Why? You have your own account
< I canceled mine in 2023
> So whose account are you using??
< Yours :smile:
< But I changed the password and now I forgot it :sweat:
""")

chat("en_wife_gym", "Wife", "W", "wife", "'I'm at the gym' — my location said otherwise 💀", """
< Where are you?
> At the gym :ok:
< Send a selfie
> Camera is broken
< Funny. Your location says Burger King :eyes:
> The gym is INSIDE Burger King :sweat:
""")

chat("en_wifi_name", "Neighbor", "N", "nb", "My neighbor asked about my WiFi name 💀", """
< Hi neighbor! Is "FBI Surveillance Van 3" your WiFi?
> Haha yes
< Could you change it?
> Why?
< My husband hasn't left the house in two weeks :angry:
""")

chat("en_grandma_caps", "Family Group", "F", "group", "Grandma found caps lock… then she sent everyone money 😂", """
<Grandma> WHY IS EVERYONE YELLING IN THE FAMILY CHAT
> Grandma, that's you. Caps lock is on
<Grandma> OH
<Grandma> i'm so sorry. i thought everyone was mad at me
<Grandma> That's why I sent everyone $50 :money:
<Bro> GRANDMA PLEASE KEEP YELLING
""")

chat("en_babysitter", "Mom", "M", "mom", "Date night… the babysitter dropped a bomb 😳", """
< How are the kids?
> All asleep! :ok:
< Great. Did they eat?
> Yes, pizza
< Wonderful. Who are you?
> The babysitter?
< We didn't hire a babysitter :eyes:
> …Your son hired me. With your card :sweat:
""")

chat("en_job_ny", "Dad", "D", "dad", "I got a job in New York… Dad did the math 💀", """
> Dad, I got a job offer in New York!
< Proud of you! What's the salary?
> $95k
< And the rent?
> $4,000 a month
< So you got a job offer to be poor in New York :think:
""")

chat("en_first_date", "Mom", "M", "mom", "Mom asked about my first date… she knew too much 😳", """
< How's the date going?
> Great! She's really nice :love:
< Is she wearing a green dress?
> …How do you know?
< Look to your left. Table by the window :smile:
< It's our anniversary. Dad says hi :heart:
""")

chat("en_teacher_homework", "Ms. Lopez", "L", "boss", "My son sold homework answers… even the teacher bought 💀", """
< Hi, this is Ms. Lopez, Tyler's teacher
> Hi! Is everything ok?
< Tyler is selling homework answers to the class. $2 each
> Oh no. I'm so sorry. I'll talk to him
< Please do
< I bought the math ones to check. They were all wrong
< I want my $2 back :angry:
""")

chat("en_screenshot_mom", "Mom", "M", "mom", "I sent Mom a screenshot of her own message 💀", """
> [deleted]
< I saw it
> Saw what?
< The screenshot of my message. With "she's doing it again 🙄"
> Mom, it's not what it looks like
< It's exactly what it looks like. Your sister sent it to me too :angry:
""")

chat("en_dad_review", "Dad", "D", "dad", "Dad left a 1-star review on my restaurant 😂", """
< Saw your new restaurant online! :heart:
> Thanks Dad! Did you leave a review?
< Yes
> Dad, why 1 star??
< The waiter didn't give me a family discount
> Dad, the waiter was ME :sweat:
< Exactly :angry:
""")

chat("en_snoring", "Wife", "W", "wife", "'I don't snore' — she had proof 😂", """
< You snore SO loud
> I don't snore
< I recorded it
< [voice 0:47]
> That's the dog
< The dog is at your mother's this week :eyes:
""")

chat("en_gf_dad", "Emma", "E", "bff", "Meeting her dad… he already knew me 😳", """
< My parents want to meet you Saturday :love:
> I'm nervous. What should I bring?
< Dad likes fishing
> Got it
< And he's a police officer
> Ok…
< He says hi. And that you ran a red light on Tuesday :eyes:
""")

chat("en_kid_calculator", "Son", "S", "kid", "My son found the best calculator 😂", """
< Dad, what's 7 x 8?
> 56
< Thanks
< And 9 x 6?
> 54. Why aren't you using a calculator?
< I am. You're the calculator :smile:
""")

chat("en_fries", "Driver", "D", "drv", "Food delivery: where did my fries go? 💀", """
< Your order is here!
> Thanks! Why is the bag open?
< Long drive
> Where are my fries?
< Long drive :sweat:
""")

chat("en_landlord_max", "Landlord", "L", "land", "'No dogs here!' — landlord checked Instagram 😂", """
< Do you have a dog? Neighbors hear barking
> No dogs here!
< Then who is "Max" on your Instagram?
> My roommate
< Your roommate has four legs and a tail? :eyes:
> He's very hairy :sweat:
""")

chat("en_sis_dress", "Sis", "S", "sis", "My sister 'borrowed' my dress… name tag says otherwise 💀", """
< Did you take my red dress?
> No
< It's in your story
> That's a similar dress
< It has my name tag inside. Mom sewed it in 2009 :angry:
""")

chat("en_grandpa_car", "Grandpa", "G", "gpa", "Grandpa is selling his old car… then the offer came 😳", """
< I'm selling my old car online. How much should I ask?
> Grandpa, it's from 1987
< It's a classic!
> Ask $500
< Someone offered $15,000 :money:
> …Grandpa, don't sell it to anyone. I'm coming over :eyes:
""")

chat("en_paint_color", "Husband", "H", "dad", "He painted the bedroom my 'favorite color' 💀", """
< I painted the bedroom! Surprise :love:
> What color?
< Your favorite. Blue
> My favorite is green
< Since when??
> Since we met. 11 years ago :angry:
""")

chat("en_raise", "Boss", "B", "boss", "Asked my coworker how to get a raise… sent it to the boss 💀", """
> Kevin, how do I ask the boss for a raise without sounding desperate?
< Start by not texting the boss by accident :smile:
> …Oh no
< Monday, 9 AM. Bring your speech :ok:
""")

chat("en_casserole", "Family", "F", "group", "Sent it to the family chat… Aunt Karen is IN the family chat 💀", """
> Can't believe Aunt Karen brought that casserole AGAIN :sweat:
<Mom> …
<Aunt Karen> I'm in this group, sweetie
> That was autocorrect
<Aunt Karen> Autocorrect wrote "AGAIN"? :angry:
<Dad> I liked the casserole
<Mom> You threw it in the trash
""")

chat("en_doorbell", "Mom", "M", "mom", "'I'm in bed, Mom' — the doorbell camera disagreed 😳", """
< Are you home?
> Yes Mom, in bed
< Ok
< Then why did the doorbell camera just show you leaving? :eyes:
> Getting milk
< At 2 AM? With Jake?
> [call]
< Don't call. Come home :angry:
""")

chat("en_ex_netflix", "Unknown number", "?", "unk", "My ex texted 'I miss you'… then the real reason 💀", """
< Hey. I miss you
> Who is this?
< Wow. It's Ryan. We dated for 2 years
> Sorry, I deleted your number
< That's fair
< Can you log out of my Netflix? My new girlfriend keeps seeing your shows :sweat:
""")

chat("en_parking_ticket", "Dad", "D", "dad", "Dad got a parking ticket… with a photo 😳", """
< Did you take my car yesterday?
> No, Dad
< I got a parking ticket at the mall
> Weird
< There's a photo. You're in it. Holding 6 shopping bags :eyes:
> That's a lookalike
< Wearing my jacket :angry:
""")

chat("en_gym_6am", "Squad", "S", "group", "Gym at 6 AM — who's in? Plot twist 😂", at=(5, 52), msgs="""
<Mike> Gym at 6 AM, who's in?
<Kevin> Me
<Sarah> Me
> Me!
<Mike> I'm here. Where is everyone?
<Kevin> Sleeping
<Sarah> Sleeping
> Sleeping :sweat:
<Mike> Me too. I just wanted to see who would lie :smile:
""")


ORDER = [
    # 07.12
    "en_wrong_number", "en_mom_house",
    # 08.12
    "en_grandma_scam", "en_group_news",
    # 09.12
    "en_dad_library", "en_mom_lol",
    # 10.12
    "en_boss_beach", "en_cat_sitter",
    # 11.12
    "en_new_number", "en_group_lasagna",
    # 12.12
    "en_landlord", "en_wife_flowers",
    # 13.12
    "en_party", "en_grandpa_tiktok",
    # 14.12
    "en_meatloaf", "en_bff_crush",
    # 15.12
    "en_office_lunch", "en_wife_sofa",
    # 16.12
    "en_job_mom", "en_neighbor_book",
    # 17.12
    "en_sis_car", "en_group_dad_jokes",
    # 18.12
    "en_kid_gift", "en_screen_time",
    # 19.12
    "en_mom_visit", "en_uber",
    # 20.12
    "en_dad_signature", "en_grandma_wifi",
    # 21.12
    "en_bro_haircut", "en_gf_nothing",
]

# 08.12.2026: новые истории — через одну со старыми, по схеме «новая, старая, старая, новая…»: новая выходит
# то в 15:00, то в 23:00 МСК. Уже выложенные (первые 3) не трогаем.
NEW_0812 = ["en_dad_voice", "en_gf_deleted", "en_wife_card", "en_report_card", "en_mom_calls", "en_group_pizza",
            "en_grandma_snow", "en_ride_receipt", "en_gf_stickers", "en_wife_receipt", "en_mom_battery",
            "en_dad_steps", "en_payday"]


def _mix(order, new, done=3):
    out, old, new = list(order[:done]), list(order[done:]), list(new)
    i = 0
    while old or new:
        take_new = i % 4 in (0, 3)
        src = new if (take_new and new) or not old else old
        out.append(src.pop(0))
        i += 1
    return out


ORDER = _mix(ORDER, NEW_0812)

# 08.12.2026: праздничные истории — на свои даты. С 09.12 — 3 в день (ci_run.CHAT_HOURS): слот 1 — 04:30 МСК
# (20:30 Нью-Йорка НАКАНУНЕ), слот 2 — 14:00 МСК (06:00 Нью-Йорка), слот 3 — 00:30 МСК следующей ночи
# (16:30 Нью-Йорка того же дня). Место в очереди: 5 (уже выложены 06–08.12) + 3·(дней с 09.12) + (слот − 1).
SEASON_0912 = {"en_snow_day": ("2026-12-11", 3), "en_ugly_sweater": ("2026-12-13", 3),
               "en_elf_shelf": ("2026-12-15", 3), "en_secret_santa": ("2026-12-17", 3),
               "en_lights_neighbor": ("2026-12-19", 1), "en_xmas_santa": ("2026-12-20", 3),
               "en_family_photo": ("2026-12-21", 3), "en_dad_lights": ("2026-12-22", 3),
               "en_airport": ("2026-12-23", 3), "en_xmas_gift": ("2026-12-24", 2),
               "en_cookies_santa": ("2026-12-25", 2), "en_return_gift": ("2026-12-26", 3),
               "en_regift": ("2026-12-27", 3), "en_fruitcake": ("2026-12-28", 3),
               "en_nye": ("2027-01-01", 1), "en_resolution": ("2027-01-01", 3),
               "en_boss_ny": ("2027-01-02", 3), "en_wife_diet": ("2027-01-04", 3)}
NEW_0912 = ["en_mom_typo", "en_dad_venmo", "en_teacher_mom", "en_dog_love", "en_landlord_heat", "en_grandpa_emoji",
            "en_mom_print", "en_sis_wedding", "en_dad_wifi", "en_lost_dog", "en_grandma_cookies", "en_kid_spelling",
            "en_husband_dinner", "en_roommate", "en_interview", "en_dad_car", "en_wife_asleep"]
NEW_0912B = ["en_babysitter", "en_mom_story", "en_dad_review", "en_casserole", "en_wife_gym", "en_first_date",
             "en_teacher_homework", "en_grandma_caps", "en_dad_netflix", "en_snoring", "en_gf_dad", "en_raise",
             "en_screenshot_mom", "en_kid_calculator", "en_wifi_name", "en_doorbell", "en_job_ny", "en_landlord_max",
             "en_gym_6am", "en_sis_dress", "en_grandpa_car", "en_fries", "en_ex_netflix", "en_paint_color",
             "en_parking_ticket"]


def _place(order):
    """Вставить праздничные на их места: по возрастанию места, чтобы каждое встало на свой итоговый номер."""
    import datetime as _dt
    out = list(order)
    pos = sorted((5 + 3 * (_dt.date.fromisoformat(d) - _dt.date(2026, 12, 9)).days + s - 1, k)
                 for k, (d, s) in SEASON_0912.items())
    for p, k in pos:
        assert p <= len(out), (k, p, len(out))
        out.insert(p, k)
    return out


# после выложенных 5 — новые истории вперемешку со старыми (новая, старая, старая, новая…), праздничные — на даты
ORDER = _place(_mix(ORDER, NEW_0912B, done=5) + NEW_0912)
assert len(ORDER) == len(set(ORDER)) and all(k in CHATS for k in ORDER), "очередь"
assert set(CHATS) == set(ORDER), "история не в очереди: " + ", ".join(sorted(set(CHATS) - set(ORDER)))


# ---------------------------------------------------------------------------------------------------------------
# 18.12.2026 (Михаил: «да» на план). Канал упёрся в потолок: ролики не выходят за пробную группу. Лучше всего шли
# истории «родители ловят детей на вранье», хуже всего — вторая пачка (офис, праздники, свидания). Теперь только эта
# тема и семейный чат: офис, праздники, свидания, жёны/мужья, таксисты, соседи, арендодатели — убраны из очереди
# (тексты — в истории git). Новые истории короткие (4–6 сообщений, 12–16 с), в первую секунду — крючок крупно
# (hook, en_chats: fast + hook).
DONE_1812 = ["en_wrong_number", "en_mom_house", "en_grandma_scam", "en_dad_voice", "en_group_news", "en_babysitter",
             "en_dad_library", "en_gf_deleted", "en_mom_story", "en_dad_review", "en_wife_card", "en_mom_lol",
             "en_casserole", "en_snow_day", "en_wife_gym", "en_boss_beach", "en_report_card", "en_first_date",
             "en_teacher_homework", "en_ugly_sweater", "en_mom_calls", "en_cat_sitter", "en_grandma_caps",
             "en_dad_netflix", "en_new_number", "en_elf_shelf", "en_group_pizza", "en_snoring", "en_gf_dad",
             "en_grandma_snow", "en_group_lasagna", "en_secret_santa", "en_raise"]
DROP_1812 = ["en_landlord", "en_lights_neighbor", "en_ride_receipt", "en_wifi_name", "en_gf_stickers", "en_xmas_santa",
             "en_wife_flowers", "en_family_photo", "en_dad_lights", "en_wife_receipt", "en_landlord_max", "en_gym_6am",
             "en_xmas_gift", "en_cookies_santa", "en_sis_dress", "en_return_gift", "en_fries", "en_regift",
             "en_ex_netflix", "en_payday", "en_fruitcake", "en_bff_crush", "en_paint_color", "en_office_lunch",
             "en_wife_sofa", "en_neighbor_book", "en_sis_car", "en_nye", "en_resolution", "en_boss_ny", "en_uber",
             "en_bro_haircut", "en_gf_nothing", "en_wife_diet", "en_dog_love", "en_landlord_heat", "en_sis_wedding",
             "en_lost_dog", "en_husband_dinner", "en_roommate", "en_interview", "en_wife_asleep"]

chat("en_p_sleepover", "Dad", "D", "dad", "'I'm sleeping at Jake's' — Dad was with Jake's mom 😳", """
> Sleeping at Jake's tonight, ok?
< Sure. Say hi to his mom
> She says hi!
< Funny. She's at our house playing cards with me :smile:
""", hook="I told Dad I'm sleeping at Jake's…")

chat("en_p_finals", "Dad", "D", "dad", "'Studying for finals' — Dad checked my Xbox 💀", """
> Can't talk, studying for finals
< Proud of you!
< Quick question
< Why has your Xbox been online for 6 hours?
> …it's studying too
""", hook="I told Dad I'm studying for finals…")

chat("en_p_miles", "Dad", "D", "dad", "Borrowed Dad's car for '10 minutes'… 340 miles 💀", """
> Car's back, thanks Dad!
< Just the mall like you said?
> Yep, 10 minutes away
< Then why did you drive 340 miles?
> …the mall was closed
""", hook="I borrowed Dad's car for 10 minutes…")

chat("en_p_veggies", "Mom", "M", "mom", "'I ate all my veggies' — the dog snitched 😂", """
> Ate all my veggies Mom :smile:
< Wow, great job!
< Then why is the dog burping broccoli?
> …he's on a diet
""", hook="I told Mom I ate all my vegetables…")

chat("en_p_bedtime", "Mom", "M", "mom", "'Already sleeping' — Mom: sleeping people don't type 💀", """
< Lights off, it's 10 PM
> Already sleeping
< Sleeping people don't type
> …sleep texting
< Your tablet is mine till Friday :heart:
""", hook="Mom texted me at 10 PM…")

chat("en_p_bake_sale", "Family Group", "F", "group", "Who ate the bake sale cookies? Mom has footage 😂", """
<Mom> Who ate the cookies for the bake sale?
<Sis> Not me
> Not me either
<Dad> Not me
<Mom> The kitchen camera shows all THREE of you :angry:
""", hook="Someone ate the bake sale cookies…")

chat("en_p_math", "Mom", "M", "mom", "'I was in math all day' — math was cancelled 💀", """
< School called. You weren't there today
> What?? I was in math all day!
< Interesting. Math was cancelled
< Your teacher is sick
> …I sat there alone
""", hook="The school called my mom…")

chat("en_p_bowl_cut", "Mom", "M", "mom", "Mom found my sister's hair on the floor 😳", """
< Why is your sister's hair on the floor?
> Maybe it fell
< It fell into a perfect bowl cut?
> She asked for it :sweat:
< She's 4
""", hook="Mom came home early…")

chat("en_p_signature", "Mom", "M", "mom", "I signed my test for Mom… with 'Mom' 💀", """
< Your teacher says she never got my signature
> Weird, I gave it to her
< She says it's signed "Mom"
> That's your name to me :love:
""", hook="My teacher emailed Mom about my test…")

chat("en_p_curfew", "Mom", "M", "mom", "'I'm literally at the door' — Mom was AT the door 😳", """
> Home by 11, promise!
< It's 11:05
> I'm literally at the door
< Which door? I'm standing at it
""", hook="I promised Mom I'd be home by 11…")

chat("en_p_tracking", "Dad", "D", "dad", "'Stop tracking me, Dad' — I told him myself 💀", """
> Dad stop tracking my location
< I'm not tracking you
> Then how do you know I'm at the arcade?
< You just told me :smile:
""", hook="I caught Dad tracking my location…")

chat("en_p_book_money", "Mom", "M", "mom", "$20 'for a school book'… then the pizza guy arrived 😂", """
> Mom can I have $20 for a school book?
< Which book?
> Uh… Pizza for Beginners
< The pizza guy is at our door asking for you
""", hook="I asked Mom for $20 for a school book…")

chat("en_p_emma", "Mom", "M", "mom", "'Studying at Emma's' — Emma posted a photo 💀", """
> Mom I'm at Emma's, studying
< Nice! Emma just posted a photo
< You're at a concert
> It's a… study concert
""", hook="I told Mom I'm studying at Emma's…")

chat("en_p_dog_walk", "Mom", "M", "mom", "'I walked the dog 30 minutes' — the dog was at the groomer 😂", """
< Did you walk the dog?
> Yes! 30 minutes!
< He's been at the groomer all day
> …such a good boy, he waited
""", hook="Mom asked if I walked the dog…")

chat("en_p_grandma_ipad", "Family Group", "F", "group", "Grandma thanked me in the family chat… big mistake 💀", """
<Grandma> Thank you for the iPad lesson yesterday sweetie :heart:
<Mom> Yesterday? He said he was at practice
<Grandma> We practiced on the iPad :smile:
> Grandma please stop helping
""", hook="Grandma wrote in the family chat…")

chat("en_p_sneakers", "Mom", "M", "mom", "'A friend gave me these sneakers' — the friend is Visa 💀", """
< Where did you get $200 sneakers?
> A friend gave them to me
< Which friend?
> Uh… Visa
< That's MY Visa
""", hook="Mom saw my new sneakers…")

chat("en_p_test_95", "Mom", "M", "mom", "'I got 98 on my test!' — Mom turned the photo 💀", """
> Got 98 on my test!!
< Amazing! Send a photo
< Honey, it's upside down
< It's 86
""", hook="I got my test back…")

chat("en_p_sick_day", "Mom", "M", "mom", "'Too sick for school' — until Mom said THIS 😂", """
> Mom I'm too sick for school
< Ok rest. I'll cancel your game tonight
> Wait I feel a lot better
< Get dressed :smile:
""", hook="I told Mom I'm too sick for school…")

chat("en_p_birthday", "Mom", "M", "mom", "'Happy birthday Mom!' — it was yesterday 💀", """
> Happy birthday Mom!!! :heart:
< Thank you sweetie
< It was yesterday
> I'm early for next year
""", hook="I texted Mom happy birthday…")

chat("en_p_cake", "Family Group", "F", "group", "Who ate half the birthday cake? Grandma confessed 😂", """
<Dad> Who ate half of Grandma's birthday cake?
<Bro> Wasn't me
> Not me either
<Grandma> It was me. I'm 80, I eat what I want :laugh:
""", hook="Half of Grandma's birthday cake is gone…")

NEW_1812 = ["en_p_sleepover", "en_p_finals", "en_p_miles", "en_p_veggies", "en_p_bedtime", "en_p_bake_sale",
            "en_p_math", "en_p_bowl_cut", "en_p_signature", "en_p_curfew", "en_p_tracking", "en_p_book_money",
            "en_p_emma", "en_p_dog_walk", "en_p_grandma_ipad", "en_p_sneakers", "en_p_test_95", "en_p_sick_day",
            "en_p_birthday", "en_p_cake"]
for _k in DROP_1812:
    CHATS.pop(_k)
_old = [k for k in ORDER if k in CHATS and k not in DONE_1812]
_new = list(NEW_1812)
_rest = []
while _old or _new:                       # новая, старая семейная, новая, старая…
    if _new:
        _rest.append(_new.pop(0))
    if _old:
        _rest.append(_old.pop(0))
ORDER = DONE_1812 + _rest
assert len(ORDER) == len(set(ORDER)) and all(k in CHATS for k in ORDER), "очередь 18.12"
assert set(CHATS) == set(ORDER), "история не в очереди: " + ", ".join(sorted(set(CHATS) - set(ORDER)))

# ───────── 31.12.2026 (Михаил: «пополни на 30 дней»; разбор: лучше всех — «ребёнок врёт, родитель ловит одной
# деталью»: «Bro Got 95» 10K, «Studying at Emma's» 3,4K, «$50 for lunch» 2,7K, «Already sleeping» 2,6K).
# +90 таких историй, 4–6 сообщений, развязка — одна понятная деталь. Без брендов магазинов, банков и доставки.
chat("en_q_library", "Mom", "M", "mom", "'I'm at the library' — the library closed 2 hours ago 💀", """
> Mom I'm at the library, home by 9
< Which library?
> The big one downtown
< It closed at 6. I'm standing in front of it
""", hook="I told Mom I'm at the library…")

chat("en_q_homework_done", "Dad", "D", "dad", "'Homework's done' — Dad checked the school portal 😂", """
> Dad can I play now? Homework's done
< All of it?
> Every single page :sunglasses:
< The portal says you have 3 missing assignments
< Since Monday
""", hook="I told Dad my homework was done…")

chat("en_q_brushed", "Mom", "M", "mom", "'I brushed my teeth' — the toothbrush was dry 💀", """
< Did you brush your teeth?
> Yes, 2 whole minutes :smile:
< Your toothbrush is dry
> I brushed… very carefully
< Go. Now.
""", hook="Mom asked if I brushed my teeth…")

chat("en_q_bus", "Mom", "M", "mom", "'Missed the bus, can you drive me?' — Mom was ON the bus 😳", """
> Mom I missed the bus 😭 can you drive me?
< Which bus?
> The 7:15
< I'm on the 7:15. Going to the dentist
< You're not on it
""", hook="I told Mom I missed the bus…")

chat("en_q_cookie_jar", "Family Group", "F", "group", "Who ate the last cookies? The jar had a camera 😂", """
<Mom> Who ate the cookies I baked for the school sale?
<Bro> Not me
> I was asleep
<Mom> I put the baby monitor in the kitchen
<Mom> You both waved at it
""", hook="Mom's cookies disappeared overnight…")

chat("en_q_room_clean", "Mom", "M", "mom", "'My room is spotless' — Mom asked about the cups 💀", """
> Room is clean!! Can I go out?
< Great. Where did you put the 4 cups from your desk?
> In the dishwasher
< I'm standing at the dishwasher. It's empty
""", hook="I told Mom my room is clean…")

chat("en_q_practice", "Dad", "D", "dad", "'Piano practice: 1 hour' — the neighbors heard nothing 😂", """
> Practiced piano for 1 hour 🎹
< Really? Mrs. Parker next door says it was quiet all day
> I played very softly
< The piano is unplugged
""", hook="I told Dad I practiced piano for an hour…")

chat("en_q_grandma_money", "Grandma", "G", "grandma", "Grandma sent $20 for my birthday… Mom saw it first 💀", """
<Grandma> Did you get my card, sweetie? $20 inside :heart:
> Yes! Thank you Grandma!!
<Grandma> Spend it on books
> Of course :innocent:
<Grandma> Your mother says you bought a game. I'm in the family group, dear
""", hook="Grandma sent me $20 for books…")

chat("en_q_fever", "Mom", "M", "mom", "'I have a fever' — the thermometer was in my tea 😂", """
> Mom I have a fever. 104! Can I stay home?
< 104??
> Yeah it's really bad
< Why is the thermometer wet and smells like lemon tea?
""", hook="I told Mom I have a fever…")

chat("en_q_curfew_11", "Dad", "D", "dad", "'Home at 11 like you said' — the doorbell camera disagrees 💀", """
< What time did you get home last night?
> 11 like you said :innocent:
< The doorbell camera says 1:47
> The camera is in a different time zone
""", hook="Dad asked what time I got home…")

chat("en_q_phone_dead", "Mom", "M", "mom", "'My phone died, that's why I didn't answer' 💀", """
< Why didn't you answer my 6 calls?
> My phone died sorry!!
< You posted a video 5 minutes ago
> It died right after
""", hook="Mom called me 6 times…")

chat("en_q_dog_ate", "Dad", "D", "dad", "'The dog ate my homework' — we don't have a dog 😂", """
> Dad please tell my teacher the dog ate my homework
< What dog?
> …the neighbors' dog
< It's a cat. And it's 19 years old
""", hook="I asked Dad to back up my excuse…")

chat("en_q_sister_shirt", "Sister", "S", "sister", "'I didn't take your hoodie' — I was wearing it in my story 💀", """
<Sister> Did you take my grey hoodie?
> No why would I
<Sister> You're wearing it in your story
> That's a different grey hoodie
<Sister> It has my name on the sleeve
""", hook="My sister asked about her hoodie…")

chat("en_q_vegetables", "Mom", "M", "mom", "'I ate all my broccoli' — the plant disagreed 😂", """
> Ate all my broccoli!!
< Great! Then why is there broccoli in my plant pot?
> Plants need vegetables too
""", hook="I told Mom I ate all my broccoli…")

chat("en_q_test_signed", "Mom", "M", "mom", "Teacher texted Mom to thank her for signing my test 😳", """
<Mom> Your teacher thanked me for signing your test
> Oh yeah you signed it last night
<Mom> I was at work last night
<Mom> And I don't spell my name with a heart
""", hook="My teacher texted Mom…")

chat("en_q_sleepover_where", "Mom", "M", "mom", "'Sleeping over at Jake's' — Jake's mom texted MY mom 💀", """
> Mom I'm sleeping over at Jake's
< Ok have fun
< Jake's mom just asked if Jake can sleep over at OUR house
> …
< Where are you both?
""", hook="I told Mom I'm sleeping over at Jake's…")

chat("en_q_gaming", "Dad", "D", "dad", "'I only played 30 minutes' — the console has a timer 😂", """
< How long did you play today?
> Like 30 minutes max
< The console says 5 hours 12 minutes
> That's the console's opinion
""", hook="Dad asked how long I played…")

chat("en_q_snack_money", "Dad", "D", "dad", "Dad sent $10 for a healthy snack… then the receipt came 💀", """
> Dad can I have $10 for a healthy snack?
< Sure. Sent
> Thanks!!
< The bank says: candy store, 2 minutes ago
> Candy is made of sugar. Sugar is a plant
""", hook="Dad sent me $10 for a healthy snack…")

chat("en_q_haircut", "Mom", "M", "mom", "Little brother 'didn't touch the scissors' 😳", """
< Who cut your brother's hair?
> Not me
< He says you did
> He's 5, he lies
< He has half a haircut and you have the scissors in your pocket
""", hook="Someone cut my little brother's hair…")

chat("en_q_shower", "Mom", "M", "mom", "'I took a shower' — the towel was still folded 💀", """
< Did you shower?
> Yep, 15 minutes
< Your towel is still folded
> I air dried
< It's January
""", hook="Mom asked if I showered…")

chat("en_q_detention", "Dad", "D", "dad", "'Staying late for a school club' — the club was detention 😂", """
> Dad I'm staying late at school for a club
< Which club?
> Uh… the quiet club
< The school called. Detention ends at 4
""", hook="I told Dad I'm staying late for a club…")

chat("en_q_car_scratch", "Dad", "D", "dad", "Who scratched Dad's car? The answer was in the driveway 😳", """
<Dad> Who scratched my car?
> Not me, I was home all day
<Dad> Your bike is still stuck to the door
""", hook="Someone scratched Dad's car…")

chat("en_q_birthday_cake", "Mom", "M", "mom", "'I didn't touch the birthday cake' — the cake had a fingerprint 💀", """
< Someone ate a corner of the birthday cake
> Wasn't me
< It has a tiny hand print in the frosting
> Could be anyone with tiny hands
< You have chocolate on your sleeve
""", hook="A corner of the birthday cake was missing…")

chat("en_q_wifi_off", "Mom", "M", "mom", "Mom turned off the Wi-Fi… and caught me in 1 second 😂", """
< Are you sleeping?
> Yes goodnight Mom :sleeping:
< I just turned off the Wi-Fi
< And you texted me "MOM THE WIFI IS DOWN"
""", hook="Mom asked if I was sleeping…")

chat("en_q_grades_hidden", "Dad", "D", "dad", "'Report cards come next week' — Dad got the email today 💀", """
< When do report cards come out?
> Next week I think
< Funny. I got an email with yours today
> Is there a C in it
< There are 3
""", hook="Dad asked about report cards…")

chat("en_q_lunch_money", "Mom", "M", "mom", "'School lunch costs $15 now' — Mom works at the school 😂", """
> Mom lunch is $15 now
< Since when?
> Since today. Inflation
< I work in the cafeteria. It's $3
""", hook="I told Mom school lunch costs $15…")

chat("en_q_grandpa_selfie", "Grandpa", "G", "grandpa", "Grandpa tried to send a selfie… he sent 47 😂", """
<Grandpa> Sending you a photo of me
<Grandpa> [photo]
<Grandpa> [photo]
<Grandpa> [photo]
> Grandpa you sent 47 photos
<Grandpa> I was holding the button
""", hook="Grandpa learned how to take a selfie…")

chat("en_q_fake_sick_game", "Mom", "M", "mom", "Too sick for school… but not for the game 💀", """
> Mom can't go to school, stomach hurts
< Ok stay in bed
< Btw Dad got tickets for the game tonight
> I feel amazing
< Then get to school :smile:
""", hook="I told Mom my stomach hurts…")

chat("en_q_late_movie", "Dad", "D", "dad", "'The movie ended late' — Dad knows how long movies are 😂", """
> Sorry late! The movie was really long
< Which movie?
> The new superhero one
< It's 2 hours. You've been gone 6
""", hook="I came home late from the movies…")

chat("en_q_location_school", "Mom", "M", "mom", "'I'm in class' — location says the mall 💀", """
< Where are you?
> In math class
< Your location says the mall
> We're learning about money
""", hook="Mom asked where I was…")

chat("en_q_plant_water", "Mom", "M", "mom", "Mom asked me to water her plants for a week 😂", """
< Did you water my plants while I was away?
> Every day!
< They're plastic
> …they look very healthy
""", hook="Mom asked if I watered her plants…")

chat("en_q_new_shoes", "Mom", "M", "mom", "'These shoes were on sale' — the box had the price 💀", """
< How much were the new shoes?
> $20! Super sale
< The box says $180
> The box is lying
""", hook="Mom asked how much my new shoes were…")

chat("en_q_babysit_bro", "Mom", "M", "mom", "I was supposed to babysit my brother… he texted Mom 😂", """
< How's your brother?
> Great! We're reading books
<Bro> Mom he's on his phone and I'm eating cereal for dinner
""", hook="Mom left me to babysit my brother…")

chat("en_q_pool_party", "Dad", "D", "dad", "'Studying at Mia's' — then Mia's pool was in the background 💀", """
> Studying at Mia's, back at 8
< Video call me
> Why
< Just to say hi
< Why are you wearing goggles?
""", hook="I told Dad I'm studying at Mia's…")

chat("en_q_grandma_password", "Grandma", "G", "grandma", "Grandma asked for the Wi-Fi password… in the family group 😳", """
<Grandma> What is the WiFi password
<Mom> Check the fridge Mom
<Grandma> It says "Ilovepizza123"
<Dad> Don't post it in the group!!
<Grandma> Ok I deleted the fridge
""", hook="Grandma asked for the Wi-Fi password…")

chat("en_q_chores_money", "Dad", "D", "dad", "Dad paid me for chores… then checked the trash 😂", """
> Took out the trash, can I have my $5?
< Sure
< Wait. The trash is still in the kitchen
> I took it out… and brought it back
""", hook="I asked Dad for chore money…")

chat("en_q_teacher_email", "Mom", "M", "mom", "'My teacher loves me' — then Mom read the email 💀", """
> My teacher said I'm her favorite student
< Really? She just emailed me
< "Please talk to your son about talking in class"
> Favorites get emails
""", hook="I told Mom my teacher loves me…")

chat("en_q_bedtime_lights", "Mom", "M", "mom", "'Lights off, going to sleep' — the smart bulb app said no 😂", """
> Goodnight Mom, lights off
< Your light is on
> No it's not
< The app says "Bedroom: ON, 100%"
""", hook="I told Mom my lights were off…")

chat("en_q_dentist", "Mom", "M", "mom", "'I don't eat candy' — the dentist counted 4 cavities 💀", """
< Do you eat candy at school?
> Never
< The dentist found 4 cavities
> Maybe from vegetables
""", hook="Mom asked if I eat candy at school…")

chat("en_q_bro_snitch", "Family Group", "F", "group", "Little brother snitched in the family group 😂", """
<Mom> Who broke the lamp?
> The cat
<Bro> We don't have a cat
<Bro> He was playing basketball inside
> Traitor
""", hook="Someone broke Mom's lamp…")

chat("en_q_fridge_note", "Dad", "D", "dad", "'I didn't eat your leftovers' — Dad left a note inside 💀", """
< Did you eat my leftover pizza?
> No
< I put a note in the box that says "If you read this, you ate my pizza"
> I didn't read it, I just ate it
""", hook="Dad's leftover pizza disappeared…")

chat("en_q_skip_practice", "Mom", "M", "mom", "'Soccer practice was great' — the coach texted Mom 😂", """
> Practice was great!! Scored 2 goals
< Coach just texted me
< Practice was canceled because of rain
> I practiced in the rain alone
""", hook="I told Mom practice was great…")

chat("en_q_online_class", "Dad", "D", "dad", "'I'm in my online class' — the camera was on 💀", """
< Are you in your online class?
> Yes, very focused
< Your teacher just called me
< She can see you sleeping on camera
""", hook="Dad asked if I'm in my online class…")

chat("en_q_new_puppy", "Mom", "M", "mom", "'Can we keep it? It followed me home' 😳", """
> Mom a puppy followed me home. Can we keep him?
< Puppies don't follow people 5 miles
> He's very athletic
< The shelter just called to confirm your adoption form
""", hook="I told Mom a puppy followed me home…")

chat("en_q_gift_card", "Grandma", "G", "grandma", "Grandma got a gift card 'from the bank' 😂", """
<Grandma> The bank texted me. I won $1000!
> Grandma that's a scam
<Grandma> They need my card number
> DON'T send it
<Grandma> I sent them your father's
""", hook="Grandma got a text from 'the bank'…")

chat("en_q_mom_reads", "Mom", "M", "mom", "Complained about Mom to my friend… sent it to Mom 💀", """
> Bro my mom is SO annoying today
< Your mom is reading this
> Mom I meant "amazing"
< I'm still reading
""", hook="I complained about Mom to my friend…")

chat("en_q_grades_up", "Dad", "D", "dad", "'My grades went up' — Dad asked from what 😂", """
> Good news: my math grade went up!
< To what?
> To a D
< From?
> From an F 😎
""", hook="I told Dad my grade went up…")

chat("en_q_battery", "Mom", "M", "mom", "'I'm at Grandma's' — Grandma was at OUR house 💀", """
> I'm at Grandma's, back later
< Say hi to her
> She says hi :heart:
< That's weird. She's sitting next to me
""", hook="I told Mom I'm at Grandma's…")

chat("en_q_snow_day", "Mom", "M", "mom", "'School is closed because of snow' — it was sunny 😂", """
> School is closed today because of snow!
< It's 65 degrees and sunny
> Snow in the mountains
< We live in Florida
""", hook="I told Mom school was closed…")

chat("en_q_secret_party", "Dad", "D", "dad", "Parents left for the weekend… the neighbor had questions 💀", """
< How's the house? Quiet?
> Super quiet. Reading a book
< The neighbor sent me a video of 30 people in our yard
> It's a book club
""", hook="My parents left for the weekend…")

chat("en_q_cat_blamed", "Mom", "M", "mom", "Blamed the cat for the broken vase… the cat was at the vet 😂", """
< Who broke the vase?
> The cat knocked it over
< The cat has been at the vet since Friday
> She came back for a minute
""", hook="Mom's vase was broken…")

chat("en_q_gym", "Dad", "D", "dad", "'Went to the gym for 2 hours' — Dad works at the gym 💀", """
> Just did 2 hours at the gym 💪
< Which gym?
> The one on Main Street
< I work there. I didn't see you
""", hook="I told Dad I went to the gym…")

chat("en_q_math_tutor", "Mom", "M", "mom", "'The tutor said I'm a genius' — the tutor texted Mom 😂", """
> Tutor said I'm a genius
< He texted me too
< "Please make sure he brings a pencil next time"
> Genius doesn't need pencils
""", hook="I told Mom my tutor said I'm a genius…")

chat("en_q_uncle_joke", "Family Group", "F", "group", "Uncle replied 'LOL' to Grandma's news 😳", """
<Grandma> I fell down the stairs but I'm ok now
<Uncle Joe> LOL
<Mom> JOE
<Uncle Joe> I thought LOL means lots of love
""", hook="Grandma shared news in the family group…")

chat("en_q_dog_walked", "Dad", "D", "dad", "'Walked the dog for an hour' — the dog's tracker said 40 steps 💀", """
> Walked Max for an hour 🐶
< His collar tracker says 40 steps today
> He walks very efficiently
""", hook="I told Dad I walked the dog…")

chat("en_q_sugar_free", "Mom", "M", "mom", "'I'm eating healthy now' — the trash can told the truth 😂", """
> Mom I'm eating healthy now
< Then why are there 6 candy wrappers in your trash?
> Those are from before
< They're from today. I emptied it this morning
""", hook="I told Mom I'm eating healthy…")

chat("en_q_two_hours", "Mom", "M", "mom", "'I'll be home in 10 minutes' — 2 hours later 💀", """
> Home in 10 minutes!
< Ok
< It's been 2 hours
> Traffic
< You were walking
""", hook="I told Mom I'd be home in 10 minutes…")

chat("en_q_report_photo", "Dad", "D", "dad", "'I got an A!' — Dad asked which subject 😂", """
> Report card is great! I got an A!
< In what?
> Art
< And math?
> Art is the most important subject
""", hook="I told Dad I got an A…")

chat("en_q_parent_portal", "Mom", "M", "mom", "'I was in school all day' — the portal said absent 💀", """
< How was school?
> Long day, so tired
< The portal says absent
> The portal is broken
< It also says you were absent yesterday
""", hook="Mom asked how school was…")

chat("en_q_secret_tv", "Dad", "D", "dad", "'I didn't watch TV' — the TV was still warm 😂", """
< Did you watch TV after 10?
> No, went straight to bed
< The TV is still warm
> It's a warm TV
""", hook="Dad asked if I watched TV…")

chat("en_q_prom_money", "Mom", "M", "mom", "'Prom tickets are $200' — Mom called the school 💀", """
> Mom prom tickets are $200
< I'll pay the school directly
> No it's ok, you can send it to me
< The school says $40
""", hook="I told Mom prom tickets cost $200…")

chat("en_q_grandpa_voice", "Grandpa", "G", "grandpa", "Grandpa's voice message was 6 minutes of his pocket 😂", """
<Grandpa> [voice: 6:12]
> Grandpa I listened to all of it
> It was your pocket
<Grandpa> Did you hear me ask you to visit?
> I heard keys
""", hook="Grandpa sent me a voice message…")

chat("en_q_nap", "Mom", "M", "mom", "'I'm awake, cleaning my room' — Mom heard snoring through the door 💀", """
< Are you cleaning your room?
> Yes, almost done
< I'm outside your door
< I can hear you snoring
""", hook="Mom asked if I was cleaning my room…")

chat("en_q_missed_call", "Dad", "D", "dad", "'I called you back!' — Dad checked his phone 😂", """
< I called you 3 times
> I called you back!
< No missed calls from you
> I called you back… in my mind
""", hook="Dad called me 3 times…")

chat("en_q_science_project", "Mom", "M", "mom", "'I built my science project myself' — the teacher knew 💀", """
< The teacher loved your volcano!
> I built it myself :sunglasses:
< She asked why it has a "Made in China" sticker
""", hook="I told Mom I built my science project…")

chat("en_q_long_shower", "Dad", "D", "dad", "'5 minute shower' — the water bill came 😂", """
< How long are your showers?
> 5 minutes max
< The water bill doubled
> Maybe the neighbors use our water
< We live in a house
""", hook="Dad asked how long my showers are…")

chat("en_q_grandma_follows", "Grandma", "G", "grandma", "Grandma followed me on social media… and commented 😳", """
<Grandma> I see you were at a party last night
> No I was home
<Grandma> I commented on your photo
<Grandma> "Nice party sweetie, wear a jacket"
""", hook="Grandma followed me online…")

chat("en_q_left_on_read", "Mom", "M", "mom", "Left Mom on read… she sent this 💀", """
< Can you take the chicken out of the freezer?
< Hello?
< I can see you read it
> Sorry was busy
< You were busy for 3 hours and 12 TikToks?
""", hook="I left Mom on read…")

chat("en_q_new_phone", "Dad", "D", "dad", "'I didn't crack my phone' — Dad zoomed in 😂", """
< Why is your screen cracked?
> It's a screen protector design
< Then why did glass fall on the table?
""", hook="Dad noticed my phone screen…")

chat("en_q_permission_slip", "Mom", "M", "mom", "'You signed the trip slip!' — Mom never saw it 💀", """
> Thanks for signing my trip slip!
< What trip?
> The zoo trip. You signed yesterday
< I was in another city yesterday
""", hook="I thanked Mom for signing my trip slip…")

chat("en_q_burnt_pan", "Dad", "D", "dad", "'I made dinner!' — the smoke alarm had a different story 😂", """
> Made dinner for everyone! :chef:
< Is that why the neighbor called the fire department?
> It's a smoky recipe
""", hook="I made dinner while my parents were out…")

chat("en_q_bro_password", "Brother", "B", "bro", "Changed my brother's password… he called Mom 💀", """
<Bro> Did you change my game password?
> No
<Bro> The new password is "MyBrotherIsDumb123"
> Weird coincidence
""", hook="My brother's password was changed…")

chat("en_q_late_bus_stop", "Mom", "M", "mom", "'I'm at the bus stop' — Mom drove past it 😂", """
> I'm at the bus stop, waiting
< I just drove past the bus stop
> I'm hiding behind the sign
< You're in Jake's car
""", hook="I told Mom I'm at the bus stop…")

chat("en_q_mom_typing", "Mom", "M", "mom", "Mom asked one question… and found out everything 💀", """
< Who ate the cake I hid?
> What cake?
< I didn't say where I hid it
> …the one in the dryer?
""", hook="Mom asked who ate her hidden cake…")

chat("en_q_sneak_out", "Dad", "D", "dad", "'I'm in bed, goodnight' — Dad was in my room 😂", """
> Goodnight Dad, already in bed
< I'm sitting on your bed right now
< It's empty
> I'm in the other bed
< You have one bed
""", hook="I texted Dad goodnight…")

chat("en_q_grandma_dance", "Mom", "M", "mom", "Grandma posted a dance video… with my account 😳", """
< Why is Grandma dancing on your account?
> WHAT
< 50k views
> She knows my password??
< She says it was on a sticky note
""", hook="Grandma posted a video on my account…")

chat("en_q_cheap_gift", "Mom", "M", "mom", "'I made this gift myself' — the price tag was still on 💀", """
> Happy Mother's Day! I made this myself :heart:
< Thank you sweetie
< It still has a price tag
> I made the money myself
""", hook="I gave Mom a 'handmade' gift…")

chat("en_q_room_door", "Dad", "D", "dad", "'Studying, don't come in' — Dad heard the game 😂", """
> Studying, please don't come in
< Ok
< Why does your studying say "VICTORY ROYALE"?
""", hook="I told Dad I'm studying…")

chat("en_q_parking_mom", "Mom", "M", "mom", "Borrowed Mom's car… forgot it shares location 💀", """
> Mom can I take the car to the library?
< Sure
< Why is my car at the beach?
> The library has a beach section
""", hook="I borrowed Mom's car…")

chat("en_q_chips_bag", "Dad", "D", "dad", "'I didn't finish the chips' — the bag was full of air 😂", """
< Who finished my chips?
> There are still chips in the bag
< It's an empty bag you folded back
> Technically it's not empty. It has air
""", hook="Dad's chips were gone…")

chat("en_q_school_play", "Mom", "M", "mom", "'I have the main role!' — Mom came to the show 💀", """
> Mom I got the main role in the school play!
< So proud! I'm here, front row
< Which one are you?
> The tree on the left
""", hook="I told Mom I got the main role…")

chat("en_q_dad_pin", "Dad", "D", "dad", "Dad changed the TV PIN… I guessed it in 5 seconds 😂", """
< I changed the TV PIN
> Ok
< Why is the TV on?
> It's 1234 Dad
< …it was 1234 before too
""", hook="Dad changed the TV PIN…")

chat("en_q_group_wrong", "Family Group", "F", "group", "Sent my birthday wishlist to the family group… with prices 😳", """
> My wishlist: headphones $300, shoes $200, new phone $1000
<Grandma> Happy birthday sweetie :heart:
<Grandma> I got you socks
> Thank you Grandma :heart:
""", hook="I sent my birthday wishlist to the family group…")

chat("en_q_teacher_neighbor", "Mom", "M", "mom", "'My teacher gives too much homework' — the teacher lives next door 💀", """
> My teacher gave us 5 hours of homework 😭
< Mrs. Lee? She's having coffee with me now
< She says it was one page
""", hook="I complained about homework…")

chat("en_q_alarm_clock", "Mom", "M", "mom", "'My alarm didn't ring' — Mom heard it for 20 minutes 😂", """
> Sorry I'm late, my alarm didn't ring
< It rang for 20 minutes
< The whole house heard it
< Except you
""", hook="I was late because my alarm 'didn't ring'…")

chat("en_q_sister_diary", "Sister", "S", "sister", "'I didn't read your diary' — then I quoted it 💀", """
<Sister> Did you read my diary?
> No! Why would I care about you and "J"?
<Sister> I never wrote his name
<Sister> Only the letter J
> …lucky guess
""", hook="My sister asked if I read her diary…")

chat("en_q_dad_coupon", "Dad", "D", "dad", "Dad's 'free dinner' coupon… expired in 2019 😂", """
< I'm taking everyone to dinner. I have a coupon!
> Nice Dad
< The waiter says it expired in 2019
> Still a nice coupon
""", hook="Dad found a coupon for dinner…")

chat("en_q_four_am", "Mom", "M", "mom", "'I went to bed early' — I liked Mom's post at 4 AM 💀", """
< Did you go to bed early like you promised?
> Yes, at 10
< You liked my post at 4:12 AM
> I was sleepwalking
""", hook="Mom asked if I went to bed early…")

chat("en_q_math_answers", "Dad", "D", "dad", "'I solved them myself' — all answers had the same typo 😂", """
< Your teacher says you and Jake have the same mistakes
> Great minds think alike
< You both wrote "pie" instead of "pi"
""", hook="Dad got a call about my math homework…")

chat("en_q_key", "Mom", "M", "mom", "'Someone stole my house key' — it was in the door all day 😂", """
> Mom someone stole my house key!!
< It's been in the front door since this morning
> …so they returned it?
""", hook="I told Mom someone stole my key…")

NEW_3112 = [k for k in CHATS if k.startswith("en_q_")]
_fam = [k for k in ORDER if not (k.startswith("en_p_") or k in DONE_1812)]      # старые семейные — в конец
ORDER = [k for k in ORDER if k not in _fam] + NEW_3112 + _fam
assert len(ORDER) == len(set(ORDER)) and set(CHATS) == set(ORDER), "очередь 31.12"
