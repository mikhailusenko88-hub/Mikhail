"""Flagball Arena → English text stories (H62, 06.12.2026, Михаил: «попробуй туда какие-нибудь сюжетные интересные
заложить, которые их цепляют»). Гонки упёрлись в ~1K; зрители — США, Индонезия, Вьетнам, Филиппины (английский).
В нише английских переписок тесно, выстреливают истории с поворотом в конце — так и пишем.

Запись: chat(key, who, avatar, color, title, msgs)
  msgs — «< текст» — собеседник, «> текст» — «я», «<Имя> текст» — групповой чат.
  эмодзи — :smile: :eyes: :love: :sweat: :heart: :rofl: :photo: :angry: :think: :pray: :cake: :tree: :money: :ok: :laugh:
Очередь — ORDER (2 в день с 07.12.2026: слоты 15:00 и 23:00 МСК). Новые — в конец.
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
