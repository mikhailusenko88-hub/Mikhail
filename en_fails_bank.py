"""Plot Twist Texts → подборки “Funniest Texting Fails” (20.12.2026, выбор Михаила).
Почему: одна история на ролик у нас и у соседа TextMishaps упирается в 1–8 тыс.; подборки коротких смешных
переписок взлетают (Harry @Harrytxt — 4 млн на 2-м ролике канала, BaitzLore — подборки шуток 1,5–5 млн).
Ролик = 4 мини-переписки подряд (каждая 2–6 сообщений, шутка в последней строке), каждая — своё оформление.
Шутки свои (не пересказ известных скриншотов), без смерти, болезней и религии; мат и пошлость — нет.

Запись: fail(key, who, avatar, color, msgs, quote=None)
  “< текст” — собеседник, “> текст” — я, “<Имя> текст” — групповой чат; эмодзи как в en_chat_bank.
  quote — короткая цитата для названия ролика (если клип стоит первым в подборке).
Подборки собираются по порядку ORDER по 4 (en_fails.COMPS); первый клип — самый сильный.
"""
import re

FAILS = {}
COL = {"mom": (214, 120, 120), "dad": (96, 140, 190), "gf": (196, 110, 160), "bf": (90, 120, 170),
       "grandma": (200, 150, 90), "grandpa": (150, 120, 80), "sis": (210, 130, 150), "bro": (110, 150, 110),
       "boss": (120, 120, 140), "friend": (220, 100, 120), "neighbor": (170, 120, 170), "driver": (230, 170, 40),
       "group": (40, 140, 150)}


def fail(key, who, avatar, color, msgs, quote=None, **kw):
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
    assert 2 <= len(out) <= 7, (key, len(out))
    assert key not in FAILS, key
    d = dict(who=who, avatar=avatar, color=COL.get(color, color), msgs=out, quote=quote, **kw)
    names = sorted({m[2] for m in out if len(m) > 2})
    if names:
        d["names"] = {n: (60, 120, 170) for n in names}
        d.setdefault("status", f"{len(names) + 1} members")
    FAILS[key] = d


fail("f_wrong_son", "Dad", "D", "dad", """
< I'm proud of you son
> Thanks dad :love:
< Sorry, wrong son
""", quote="Sorry, wrong son")

fail("f_lol_cat", "Mom", "M", "mom", """
< What does LOL mean?
> Laugh out loud
< Oh no
< I've been sending it to Aunt Linda every time her cat gets sick :sweat:
""", quote="I've been sending it to Aunt Linda")

fail("f_wifi_slow", "Dad", "D", "dad", """
< Why is the wifi so slow?
> Someone's downloading something
< Who?
> You. “How to fix slow wifi”. For 3 hours
""")

fail("f_snacks", "Jake", "J", "friend", """
< Bro I'm outside
> Outside where?
< Your house
> I moved 2 years ago
< Then who's been giving me snacks? :eyes:
""", quote="Then who's been giving me snacks?")

fail("f_jacket", "Mom", "M", "mom", """
< Bring a jacket, it's cold
> Mom, I'm 32
< And you're still not wearing a jacket :angry:
""")

fail("f_sick_beach", "Boss", "B", "boss", """
< Are you coming in today?
> I'm sick :sweat:
< Then why is your Instagram at the beach?
> Sea air. Doctor's orders
""", quote="Sea air. Doctor's orders")

fail("f_cereal", "Mom", "M", "mom", """
< Did you eat?
> Yes
< What?
> Cereal
< That's not food, that's a cry for help :angry:
""")

fail("f_wave", "Dad", "D", "dad", """
< Saw a guy at the store who looked exactly like you
> That was me dad. You waved at me
< Why didn't you wave back?
> I did
< Not like you meant it :angry:
""")

fail("f_room_gym", "Mom", "M", "mom", """
> Can I come home for Christmas?
< Of course! Your room is ready :love:
> Really?
< It's a gym now. Bring a mat :smile:
""", quote="It's a gym now. Bring a mat")

fail("f_netflix_rude", "Mom", "M", "mom", """
< Who is Netflix and why is he charging my card?
> Mom, Netflix is a website
< Well, he's very rude :angry:
""")

fail("f_wrong_car", "Uber", "U", "driver", """
< I'm here
> I don't see you
< I see you
< You're waving at the wrong car :smile:
""")

fail("f_5_minutes", "Mom", "M", "mom", """
> Home in 5
< Your 5 or real 5?
> Real 5
< Starting the 40 minute timer :smile:
""")

fail("f_yogurt", "Sister", "S", "sis", """
< Did you eat my yogurt?
> No
< It had your name on it
> You wrote MY name on YOUR yogurt?
< It was a test. You failed :angry:
""", quote="It was a test. You failed")

fail("f_400_likes", "Grandma", "G", "grandma", """
< I liked your post!
> Which one?
< All 400 :love:
< Took me all night
""", quote="All 400. Took me all night")

fail("f_lasagna", "Mom", "M", "mom", """
< Call me
> Is everything okay??
< Yes. Call me
< [call]
< Do you want lasagna?
""")

fail("f_red_door", "Ryan", "R", "bf", """
< I'm at your door
> Which door?
< The blue one
> My door is red
< Then why did your mom just open it? :eyes:
""", quote="Then why did your mom just open it?")

fail("f_stubborn", "Dad", "D", "dad", """
< Your mother says I'm stubborn
> Are you?
< No
< I refuse to be
""")

fail("f_hi_hungry", "Dad", "D", "dad", """
> I'm hungry
< Hi Hungry, I'm Dad
> I'm leaving
< Hi Leaving, I'm still Dad :smile:
""")

fail("f_cancun", "Mom", "M", "mom", """
< Why is your location in Cancun?
> My phone is broken
< Your phone is in Cancun
> Wow, it's having a better week than me :sweat:
""", quote="It's having a better week than me")

fail("f_birthday_practice", "Mom", "M", "mom", """
< Happy birthday sweetie!! :cake:
> Mom, my birthday is next week
< I know. I'm practicing :smile:
""")

fail("f_tattoo", "Dad", "D", "dad", """
< Should I get a tattoo?
> Of what?
< Your mother's name
> That's sweet
< On my wallet. She's always in there anyway :sweat:
""", quote="On my wallet. She's always in there")

fail("f_emma", "Sister", "S", "sis", """
< Cover for me tonight?
> What do I say?
< That I'm studying at Emma's
> Mom is AT Emma's :eyes:
""", quote="Mom is AT Emma's")

fail("f_ceiling", "Mom", "M", "mom", """
< Text me when you get there
> I'm there
< Send a photo
> [photo]
< That's the ceiling
> It's a very nice ceiling :smile:
""")

fail("f_cookie", "Babe", "B", "gf", """
< We need to talk
> Okay...
< Who ate the last cookie?
> Phew :sweat:
< That wasn't a no :angry:
""", quote="That wasn't a no")

fail("f_creative", "Mom", "M", "mom", """
< Your teacher called
> What did she say?
< You're very creative
> Nice!
< With excuses :angry:
""")

fail("f_internet_hi", "Grandpa", "G", "grandpa", """
< Is this the internet?
> It's me, grandpa
< Good. Tell the internet I said hi :smile:
""")

fail("f_wfh_traffic", "Boss", "B", "boss", """
> Running late, traffic :sweat:
< You work from home
> My cat is blocking the hallway
""", quote="My cat is blocking the hallway")

fail("f_fishing", "Dad", "D", "dad", """
< Did you take my charger?
> No
< Then why is my phone at 2%?
> You watched 6 hours of fishing videos
< Research :smile:
""")

fail("f_broccoli", "Mom", "M", "mom", """
< Made your favorite!
> Pizza?
< Broccoli
> Since when is that my favorite?
< Since today :smile:
""")

fail("f_better_place", "Dad", "D", "dad", """
> Dad, I scratched the car
< Are you okay?
> Yes
< Is the car okay?
> It has a new design now :sweat:
""")

fail("f_turn_it_up", "Neighbor", "N", "neighbor", """
< Is that your music?
> Sorry, turning it down!
< No! Turn it UP
< What's the song?
""")

fail("f_water", "Mom", "M", "mom", """
< Don't forget to drink water
> Mom, I'm 30
< Water doesn't care :angry:
""")

fail("f_unfriend", "Dad", "D", "dad", """
< I'm on Facebook now
> Cool
< How do I unfriend your mother?
> WHY
< She likes all my posts. It's embarrassing :sweat:
""", quote="How do I unfriend your mother?")

fail("f_controller", "Little Bro", "L", "bro", """
< Did you break the TV?
> No
< Then why is your controller stuck in it? :eyes:
""")

fail("f_baby_photos", "Mom", "M", "mom", """
< Oops, sent your baby photos to the family group
> Which ones?
< Bath time
> MOM
< Aunt Carol says you haven't changed :smile:
""", quote="Aunt Carol says you haven't changed")

fail("f_parents_door", "Babe", "B", "gf", """
< My parents want to meet you
> Great! When?
< Now. They're at your door
> I'm in pajamas :sweat:
< They know. Your mom let them in
""")

fail("f_book_title", "Mom", "M", "mom", """
> Can you send me $50?
< For what?
> A book
< Title?
> “How to Ask Mom for $50”
< Sent. Good title :smile:
""", quote="Sent. Good title")

fail("f_tuna", "Mike (work)", "M", "boss", """
< Did you eat my lunch?
> What did it look like?
< Tuna sandwich
> It was delicious, but no
""", quote="It was delicious, but no")

fail("f_font", "Dad", "D", "dad", """
< How do I make the font bigger
> Settings, Display, Text size
< HOW DO I MAKE IT SMALLER
""")

fail("f_wifi_clean", "Mom", "M", "mom", """
> What's the wifi password?
< Clean your room
> Is that the password?
< It's the only way you'll get it :smile:
""")

fail("f_whos_watching", "Dad", "D", "dad", """
< Netflix asks “Who's watching?”
< I said me
< It said wrong :angry:
""", quote="I said me. It said wrong")

fail("f_peace", "Dad", "D", "dad", """
> What do you want for your birthday?
< Peace and quiet
> So nothing?
< Exactly. Stop texting :smile:
""")

fail("f_grandma_photo", "Mom", "M", "mom", """
< Delete that photo of me
> Which one?
< The one where I look like your grandma
> That's grandma :sweat:
""", quote="That's grandma")

fail("f_dog_ask", "Family", "F", "group", """
> Can we get a dog?
<Dad> Ask your mother
<Mom> Ask your father
> Dad said yes
<Dad> I DID NOT
<Mom> Then it's a yes :smile:
""", quote="Then it's a yes")

fail("f_boil_egg", "Mom", "M", "mom", """
> Mom, how do I boil an egg?
< Step 1: call your mother more often :angry:
""")

fail("f_grandpa_ok", "Grandpa", "G", "grandpa", """
> Grandpa, did you get my text?
< YES. TYPING. WAIT.
< OK
""", jumps={2: 120})

fail("f_mom_texted_dad", "Dad", "D", "dad", """
< Hi son, it's Dad
> I know dad, it says Dad
< Love, Dad :love:
""")

fail("f_dinner_anything", "Babe", "B", "gf", """
> What do you want for dinner?
< Anything
> Pizza?
< Not pizza
> Tacos?
< Anything but tacos
> So... not anything? :sweat:
""")

# порядок клипов; подборки — по 4 подряд, первый клип подборки даёт название (quote)
ORDER = [
    "f_wrong_son", "f_lol_cat", "f_wifi_slow", "f_jacket",
    "f_snacks", "f_cereal", "f_wave", "f_hi_hungry",
    "f_sick_beach", "f_netflix_rude", "f_5_minutes", "f_stubborn",
    "f_room_gym", "f_wrong_car", "f_lasagna", "f_water",
    "f_yogurt", "f_birthday_practice", "f_internet_hi", "f_broccoli",
    "f_red_door", "f_fishing", "f_turn_it_up", "f_controller",
    "f_400_likes", "f_better_place", "f_creative", "f_font",
    "f_cancun", "f_ceiling", "f_mom_texted_dad", "f_peace",
    "f_tattoo", "f_wifi_clean", "f_boil_egg", "f_grandpa_ok",
    "f_emma", "f_dinner_anything", "f_parents_door", "f_whos_watching",
    "f_cookie", "f_book_title", "f_tuna", "f_grandma_photo",
    "f_unfriend", "f_baby_photos", "f_dog_ask", "f_wfh_traffic",
]
assert sorted(ORDER) == sorted(FAILS), set(FAILS) ^ set(ORDER)
assert len(ORDER) % 4 == 0
