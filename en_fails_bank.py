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

fail("f_wrong_car", "Driver", "D", "driver", """  # 23.12.2026: без бренда (было «Uber»)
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

# 22.12.2026: подборки на месяц вперёд (запас кончался — 6 подборок)
fail("g_bank_balance", "Dad", "D", "dad", """
< Why did you spend $40 on coffee this week?
> How do you know that??
< We share a bank account since you were 12
< Your balance is my business :smile:
""", quote="Your balance is my business")

fail("g_plant_name", "Mom", "M", "mom", """
< I named the plant after you
> Aww that's sweet
< It also needs constant attention and never calls :angry:
""")

fail("g_gym_selfie", "Bro", "B", "bro", """
< Bro you went to the gym?
> Yeah, 2 hours
< Your selfie has the parking lot behind you
> The gym was closed. Spiritually I was there :sweat:
""")

fail("g_auto_love", "Boss", "B", "boss", """
> Ok see you tomorrow love you
> I mean BYE
> I meant bye
< See you tomorrow, sweetheart :smile:
""")

fail("g_pizza_split", "Roommate", "R", "friend", """
< Who ate my pizza?
> The dog
< We don't have a dog
> Then we have a very serious problem :eyes:
""", quote="Who ate my pizza?")

fail("g_grandma_hashtag", "Grandma", "G", "grandma", """
< #goodmorning #coffee #love
> Grandma you don't have to hashtag texts
< #sorry
< #stilllearning :smile:
""")

fail("g_dad_phone_case", "Dad", "D", "dad", """
< Did you see my new phone case?
> It's a wallet
< It's a case that holds money
> Dad that's a wallet :sweat:
""")

fail("g_mom_ok", "Mom", "M", "mom", """
> Can I go to Josh's party?
< Ok
> Ok yes or ok no?
< Ok means figure it out yourself :angry:
""")

fail("g_cooking_smoke", "Sister", "S", "sis", """
< Why is the smoke alarm going off?
> I'm cooking
< Cooking what, the kitchen?
> It's called seasoning :sweat:
""", quote="It's called seasoning")

fail("g_password_hint", "Dad", "D", "dad", """
< What's the wifi password?
> It's on the fridge
< The fridge says "buy milk"
> Yes. That's also a hint :smile:
""")

fail("g_late_again", "Friend", "F", "friend", """
< Where are you?
> 5 minutes away
< You said that 40 minutes ago
> I'm consistent :smile:
""")

fail("g_new_glasses", "Grandpa", "G", "grandpa", """
< Got new glasses!
> Nice! See better now?
< Yes. Your grandma is older than I thought :eyes:
""")

fail("g_meeting_mute", "Boss", "B", "boss", """
< You were not on mute
> Oh no. Which part did you hear?
< All of it. The song was nice
< Please don't sing in the meeting again :sweat:
""", quote="You were not on mute")

fail("g_mom_typing", "Mom", "M", "mom", """
< Typing...
< Typing...
< Typing...
< Ok
""")

fail("g_doctor_google", "Sister", "S", "sis", """
< Why are you awake at 3am?
> Googled why I can't sleep
< And?
> Apparently it's because I'm googling :sweat:
""")

fail("g_couch_steal", "Bro", "B", "bro", """
> Who took my spot on the couch?
< Finders keepers
> I was in the bathroom for 2 minutes
< And I was ready :smile:
""")

fail("g_mom_screenshot", "Mom", "M", "mom", """
< You said you'd clean your room "tomorrow"
> When did I say that?
< March 3rd
< I screenshot everything :eyes:
""", quote="I screenshot everything")

fail("g_dad_joke_check", "Dad", "D", "dad", """
< Want to hear a joke about paper?
> No
< Good. It's tearable :smile:
""")

fail("g_group_bday", "Family", "F", "group", """
<Mom> Happy birthday sweetie!
<Dad> Happy birthday!
<Grandma> Happy birthday Tom!
> My name is Ben :sweat:
""")

fail("g_neighbor_drums", "Neighbor", "N", "neighbor", """
< Are you learning drums?
> Yes! How did you know?
< The whole street knows
< Lessons are going well, the windows are shaking :angry:
""")

fail("g_two_dinners", "Babe", "B", "gf", """
< I made dinner :love:
> I already ate :sweat:
< You already ate?
> I can eat again. I'm very hungry suddenly
""", quote="You already ate?")

fail("g_cat_owner", "Mom", "M", "mom", """
< The cat misses you
> Really?
< No. But I do :love:
""")

fail("g_tidy_room", "Dad", "D", "dad", """
> I cleaned my room!
< Send a photo
> :photo:
< That's the hallway :eyes:
""")

fail("g_quiet_kids", "Mom", "M", "mom", """
< The kids are very quiet
> That's nice
< That's never nice :eyes:
""")

fail("g_road_trip", "Friend", "F", "friend", """
< How far are we?
> 2 more hours
< We've been driving for 3 hours to a place 1 hour away
> Turn around :sweat:
""", quote="Turn around")

fail("g_grandma_voice", "Grandma", "G", "grandma", """
< I sent you a voice message
> I got 14 of them
< The first 13 were me finding the button :smile:
""")

fail("g_dad_seat", "Dad", "D", "dad", """
< Who moved my car seat?
> Not me
< I can't reach the pedals
> Then it was the shortest person in the house :eyes:
""")

fail("g_test_grade", "Mom", "M", "mom", """
> I got a B on the test!
< What about the A?
> There was no A
< There's always an A :angry:
""")

fail("g_coworker_lunch", "Kevin (work)", "K", "boss", """
< Is that my lunch you're eating?
> It had no name on it
< It had KEVIN on the lid
> I thought it was a brand :sweat:
""", quote="Is that my lunch?")

fail("g_gift_receipt", "Sister", "S", "sis", """
< Did you keep the receipt for my gift?
> Why?
< No reason. Just asking :smile:
""")

fail("g_dad_typo", "Dad", "D", "dad", """
< I'm at the mall, do you need anything?
< Shoes?
< Shots?
< SHIRTS. Do you need shirts :sweat:
""")

fail("g_babysit", "Bro", "B", "bro", """
< Can you watch the kids for an hour?
> Sure
< Great, they're at your door
> You were already outside? :eyes:
""")

fail("g_mom_spy", "Mom", "M", "mom", """
> Studying at the library :smile:
< Your location says the mall
> The library is inside the mall
< Name one book :angry:
""", quote="Your location says the mall")

fail("g_math_help", "Little Bro", "L", "bro", """
< What's 7 x 8?
> 56
< Thanks. And the other 29 questions?
> That's called homework :angry:
""")

fail("g_grandpa_tech", "Grandpa", "G", "grandpa", """
< How do I turn off the phone?
> Hold the button on the side
< Which side
> The side with the button :sweat:
""")

fail("g_ex_playlist", "Friend", "F", "friend", """
< Why is your playlist so sad?
> It's not sad
< The first song is called "Crying in the Rain"
> It's about the weather :sweat:
""")

fail("g_toast_burn", "Mom", "M", "mom", """
< Did you burn the toast again?
> It's crispy
< It's black
> Extra crispy :smile:
""", quote="It's crispy")

fail("g_dad_lawn", "Dad", "D", "dad", """
< I need help with the lawn
> I'm busy
< The lawn will still be there tomorrow
< And so will I. Waiting :angry:
""")

fail("g_cousin_name", "Mom", "M", "mom", """
< Your cousin is coming over
> Which one?
< The one you don't like
> That doesn't narrow it down :eyes:
""")

fail("g_shoes_borrow", "Sister", "S", "sis", """
> Did you take my white shoes?
< No
> Then why are they muddy and next to your bed?
< They walked there :smile:
""")

fail("g_boss_weekend", "Boss", "B", "boss", """
< Can you work Saturday?
> I have plans
< What plans?
> Not working on Saturday :smile:
""", quote="Can you work Saturday?")

fail("g_grandma_emoji", "Grandma", "G", "grandma", """
< :rofl: :rofl: :rofl:
> What's funny?
< Nothing. I just like this face :smile:
""")

fail("g_movie_spoiler", "Friend", "F", "friend", """
< Did you watch the movie yet?
> Not yet, no spoilers!
< Ok I won't say he was the dad
> WHAT :angry:
""")

fail("g_dad_waiting", "Dad", "D", "dad", """
< I'm outside
> Coming in 1 minute
< You said 1 minute 1 minute ago
> Time is relative :sweat:
""")

fail("g_fridge_note", "Roommate", "R", "friend", """
< Who keeps leaving empty milk cartons?
> Not me
< Your name is written on it
> I write my name on everything I finish :smile:
""", quote="Love, the fridge")

fail("g_mom_selfie", "Mom", "M", "mom", """
< :photo:
> Mom you sent a photo of your ear
< I was trying to call you :sweat:
""")

fail("g_bro_new_haircut", "Bro", "B", "bro", """
< Rate my new haircut
> 7
< Out of 10?
> Out of 100 :smile:
""")

fail("g_chores_list", "Mom", "M", "mom", """
< Here is your list for today
< 1. Clean your room 2. Walk the dog 3. Stop reading this and start
> How did you know :eyes:
""")

fail("g_last_slice", "Babe", "B", "bf", """
< Who ate the last slice?
> You said you didn't want it
< I said I didn't want it NOW
> I'm not a time traveler :sweat:
""", quote="Who ate the last slice?")

fail("g_grandpa_sms", "Grandpa", "G", "grandpa", """
< HELLO THIS IS GRANDPA
> Hi grandpa, why all caps?
< SO YOU CAN HEAR ME :smile:
""")

fail("g_dad_dinner_vote", "Family", "F", "group", """
<Mom> What do we want for dinner?
<Sis> Pizza
> Pizza
<Dad> I already started cooking fish :fish:
""")

fail("g_birthday_forgot", "Friend", "F", "friend", """
> Happy birthday!!
< It was yesterday
> I was early for next year :smile:
""")

fail("g_pet_rename", "Mom", "M", "mom", """
< We renamed the dog
> What?? Why?
< He never came when we called him anyway
> So what's his name now?
< Dog :smile:
""", quote="We renamed the dog")

fail("g_bro_borrowed", "Bro", "B", "bro", """
< Can I borrow $20?
> You still owe me $50
< Ok so I'll owe you $70 :smile:
""")

fail("g_mom_thumbs", "Mom", "M", "mom", """
> I got the job!!
< :ok:
> That's it?
< I'm still typing the rest. Give me 10 minutes :love:
""")

fail("g_neighbor_wifi", "Neighbor", "N", "neighbor", """
< Did you change your wifi password?
> Why do you ask?
< No reason :sweat:
""")

fail("g_teacher_mom", "Mom", "M", "mom", """
> Ugh today was so boring
< I know
> How?
< Your teacher posted in the parents group :eyes:
""", quote="I'm also in that group")

fail("g_diet_fail", "Sister", "S", "sis", """
< How's the diet going?
> Great! Only salad today
< And the pizza box in your car?
> The salad came with it :sweat:
""")

fail("g_dad_restart", "Dad", "D", "dad", """
< My computer isn't working
> Did you restart it?
< No
< It's working now. Don't tell anyone :sweat:
""")

fail("g_sleep_text", "Friend", "F", "friend", """
< You up?
> No
< Then who's typing :eyes:
""")

fail("g_car_wash", "Dad", "D", "dad", """
< Who used the car?
> Not me
< There's a parking ticket with your name on it
> Someone stole my name :sweat:
""", quote="Who used the car?")

fail("g_mom_shopping", "Mom", "M", "mom", """
< Buy bread on the way home
> What kind?
< The kind you always forget :smile:
""")

fail("g_kid_wifi", "Little Sis", "L", "sis", """
< Wifi is down
> Restart the router
< Where is it
> In the box that blinks
< Everything here blinks :sweat:
""")

fail("g_boss_reply_all", "Boss", "B", "boss", """
< Please stop replying all
> Ok sorry everyone
< You just did it again :angry:
""")

fail("g_grandma_recipe", "Grandma", "G", "grandma", """
> What's the secret of your cookies?
< The secret is love
> And?
< And a lot of butter :love:
""", quote="The secret is love")

fail("g_gym_buddy", "Friend", "F", "friend", """
< Gym at 6am tomorrow?
> Yes! Let's go!
< ...
< It's 6:15. Where are you?
> Spiritually at the gym :sweat:
""")

fail("g_dad_garage", "Dad", "D", "dad", """
< Have you seen my hammer?
> It's in the garage
< I'm in the garage
> Then look harder :smile:
""")

fail("g_new_phone_mom", "Mom", "M", "mom", """
< I got a new phone!
> Nice! What model?
< The pink one :smile:
""")

fail("g_roomie_dishes", "Roommate", "R", "friend", """
< Whose turn is it to do the dishes?
> I did them last week
< That was a month ago
> Time flies when you're not washing dishes :sweat:
""", quote="The dishes have a smell now")

fail("g_grandpa_weather", "Grandpa", "G", "grandpa", """
< It's raining here. Take an umbrella
> I live 300 miles away
< Take it anyway :angry:
""")

fail("g_sister_hoodie", "Sister", "S", "sis", """
> Is that my hoodie in your photo?
< It's similar
> It has my name on it
< Similar name :smile:
""")

fail("g_dad_followed", "Dad", "D", "dad", """
< I followed you on Instagram
> Please don't comment
< Too late. "Nice pic son, love Dad" :love:
""")

fail("h_mom_vacation", "Mom", "M", "mom", """
< We're in Spain :smile:
> Who is "we"?
< Me and your dad
> You said you were going to the store
< We did. The store is in Spain
""", quote="We're in Spain")

fail("h_dad_charger", "Dad", "D", "dad", """
< Have you seen my charger?
> Which one?
< The one you're using right now :eyes:
""")

fail("h_bro_game_save", "Little Bro", "L", "bro", """
< I accidentally deleted your game save
> WHAT
< Just kidding
< I deleted mine. Can I use yours? :sweat:
""")

fail("h_grandma_online", "Grandma", "G", "grandma", """
< I'm on the internet!
> Welcome grandma!
< Where is everyone?
> Everywhere grandma :smile:
""")

fail("h_wedding_rsvp", "Cousin", "C", "friend", """
< You RSVP'd with a plus one
> Yes
< Who is it?
> I'll let you know when I find someone :sweat:
""", quote="Who is \"plus one\"?")

fail("h_mom_fake_cry", "Mom", "M", "mom", """
< I raised you for 18 years
> Mom, I just asked if you can pick me up
< And I'm still raising you :love:
""")

fail("h_dad_text_speed", "Dad", "D", "dad", """
< Where
< Are
< You
> Dad, use one message
< Ok :angry:
""")

fail("h_sis_mirror", "Sister", "S", "sis", """
< How do I look?
> You look fine
< FINE??
> Amazing. Gorgeous. Please let me sleep :sweat:
""")

fail("h_boss_coffee", "Boss", "B", "boss", """
< Bring two coffees to the meeting
> For who?
< Both for me
< It's a long meeting :sweat:
""", quote="Bring two coffees")

fail("h_roomie_noise", "Roommate", "R", "friend", """
< What was that noise at 3am?
> Me making a sandwich
< It sounded like a fight
> It was. The sandwich won :smile:
""")

fail("h_grandpa_email", "Grandpa", "G", "grandpa", """
< Did you get my email?
> No
< I sent it to the printer :sweat:
""")

fail("h_mom_bill", "Mom", "M", "mom", """
< Your phone bill came
> How much?
< Enough for me to read your texts now :eyes:
""")

fail("h_friend_diet_pic", "Friend", "F", "friend", """
< Day 1 of my diet :photo:
> That's 3 desserts
< One for each meal :smile:
""", quote="That's 3 desserts")

fail("h_dad_compliment", "Dad", "D", "dad", """
< You look nice in that photo
> Thanks dad!
< Who took it? They're very talented :smile:
""")

fail("h_little_sis_bet", "Little Sis", "L", "sis", """
< I bet you can't stay off your phone for an hour
> Easy
< It's been 2 minutes
> I'm replying to you, it doesn't count :sweat:
""")

fail("h_mom_parked", "Mom", "M", "mom", """
< Where did I park?
> How would I know?
< You're my child, you should know these things :angry:
""")

fail("h_job_interview", "Friend", "F", "friend", """
< How was the interview?
> They asked my biggest weakness
< What did you say?
> Interviews :sweat:
""", quote="What's your biggest weakness?")

fail("h_dad_alarm", "Dad", "D", "dad", """
< Why is your alarm ringing for 20 minutes?
> I'm not home
< Then come home and turn it off :angry:
""")

fail("h_grandma_spell", "Grandma", "G", "grandma", """
< I love you sweet potato
> Grandma, I think autocorrect got you
< No. You are my sweet potato :love:
""")

fail("h_bro_room_lock", "Bro", "B", "bro", """
> Why is my door locked from the inside?
< No idea
> You're the only one inside
< Then I have no idea from the inside :sweat:
""")

fail("h_cat_sitter", "Neighbor", "N", "neighbor", """
< Your cat walked on my laptop
> I'm so sorry
< He ordered a pizza :sweat:
""", quote="Your cat ordered pizza")

fail("h_mom_groceries", "Mom", "M", "mom", """
< I need you to carry the groceries
> How many bags?
< Just one :smile:
< And 11 more
""")

fail("h_dad_movie", "Dad", "D", "dad", """
< Let's watch a movie tonight
> Which one?
< The one where I fall asleep in 10 minutes :smile:
""")

fail("h_sis_secret", "Sister", "S", "sis", """
< Can you keep a secret?
> Yes
< Me too. Bye :smile:
""")

fail("h_coworker_name", "Coworker", "C", "boss", """
< Hi Mark! Quick question
> Hi! Sure
< Also my name is Sarah
> I know, I'm Mark :sweat:
""", quote="My name is Sarah")

fail("h_mom_tiktok", "Mom", "M", "mom", """
< I made a TikTok
> Please delete it
< It has 2 million views
> Please send it to me :eyes:
""")

fail("h_grandpa_lost", "Grandpa", "G", "grandpa", """
< I'm lost
> Where are you?
< At home. I don't know where the remote is :sweat:
""")

fail("h_friend_borrow_car", "Friend", "F", "friend", """
< Can I borrow your car?
> Sure, bring it back with gas
< Define gas :sweat:
""")

fail("h_dad_onions", "Dad", "D", "dad", """
> Dad, are you crying at the movie?
< I'm cutting onions
> We're in the cinema
< Very strong onions :sweat:
""", quote="It's not crying, it's onions")

fail("h_bro_pizza_order", "Bro", "B", "bro", """
< I ordered pizza
> For both of us?
< I said I ordered pizza :smile:
""")

fail("h_mom_password", "Mom", "M", "mom", """
< What's my email password?
> Why would I know?
< You set it up 5 years ago
> And you still haven't changed it? :eyes:
""")

fail("h_gf_choice", "Babe", "B", "gf", """
< Which dress should I wear?
> The blue one
< I'm wearing the red one :smile:
""")

fail("h_grandma_skype", "Grandma", "G", "grandma", """
< I can see your ceiling
> Turn the camera grandma
< Now I see my ceiling :sweat:
""", quote="I can see your ceiling")

fail("h_dad_gift", "Dad", "D", "dad", """
< What do you want for your birthday?
> Surprise me
< Ok. You're getting socks :smile:
""")

fail("h_sis_food_order", "Sister", "S", "sis", """
< Do you want anything from the restaurant?
> No thanks
< Ok
< I got you fries because I know you :love:
""")

fail("h_friend_plan", "Friend", "F", "friend", """
< Big plans tonight?
> Yes
< What?
> Not making plans :smile:
""")

fail("h_mom_chores_pay", "Mom", "M", "mom", """
> If I clean the garage, will you pay me?
< Yes
> How much?
< In love :love:
""", quote="I'll pay you in love")

fail("h_roomie_shampoo", "Roommate", "R", "friend", """
< Have you been using my shampoo?
> No
< Your hair smells like coconut
> I eat a lot of coconuts :sweat:
""")

fail("h_dad_fixed", "Dad", "D", "dad", """
< I fixed the sink
> Great!
< The bathroom is now a pool :sweat:
""")

fail("h_bro_selfie", "Bro", "B", "bro", """
< Take a pic of me for my profile
> :photo:
< That's your thumb
> It's artistic :smile:
""")

fail("h_boss_raise", "Boss", "B", "boss", """
> Can we talk about my raise?
< Sure. Next year
> You said that last year
< And I meant it :smile:
""", quote="We'll talk about the raise")

fail("h_grandma_tv", "Grandma", "G", "grandma", """
< Your show is on TV!
> Which one?
< The one with the people :smile:
""")

fail("h_mom_hungry_kid", "Mom", "M", "mom", """
> What's for dinner?
< Food
> What food?
< Food you'll eat without complaining :angry:
""")

fail("h_friend_running", "Friend", "F", "friend", """
< I ran 5 kilometers today!
> Wow! Where?
< To the bus. Twice :sweat:
""")

fail("h_dad_texting_mom", "Dad", "D", "dad", """
< Honey, can you buy milk? :love:
> Dad this is your son
< Fine. Can YOU buy milk?
""", quote="Wrong chat, Dad")

fail("h_sis_sweater", "Sister", "S", "sis", """
> Can I borrow your sweater?
< Which one?
> The one I'm already wearing :smile:
""")

fail("h_grandpa_photo", "Grandpa", "G", "grandpa", """
< Look at this photo of you as a baby :photo:
> Grandpa that's a potato
< Oh. Same thing :smile:
""")

fail("h_mom_late_text", "Mom", "M", "mom", """
< Good night!
< 3:14 AM
> Mom why are you awake?
< I sent it at 10, my phone is just slow :sweat:
""")

fail("h_bro_honest", "Bro", "B", "bro", """
< Be honest, is my singing good?
> Honestly?
< No, lie to me :sweat:
""", quote="Be honest")

fail("h_neighbor_bbq", "Neighbor", "N", "neighbor", """
< Are you having a barbecue?
> Yes, want to come?
< I'm already coming. Smelled it from my house :smile:
""")

fail("h_dad_slang", "Dad", "D", "dad", """
< That movie was lit fam
> Dad please stop
< No cap :smile:
""")

fail("h_friend_apology", "Friend", "F", "friend", """
< Sorry I didn't reply for 3 days
> It's ok
< I was thinking about what to reply :sweat:
""")

fail("h_mom_hairdresser", "Mom", "M", "mom", """
< I got a haircut :photo:
> Mom... it's very short
< It will grow back
> In two years :sweat:
""", quote="It will grow back")

fail("h_teen_grounded", "Little Bro", "L", "bro", """
< Mom grounded me
> What did you do?
< Nothing. That's the problem. I didn't do homework :sweat:
""")

fail("h_grandma_gift_card", "Grandma", "G", "grandma", """
< I sent you a gift card!
> Thank you!! Where is it?
< In the mail. In 1998 :smile:
""")

fail("h_boss_typo", "Boss", "B", "boss", """
< Great job on the report, you're a genuine
< genius*
> I'll take both :smile:
""")

fail("h_dad_cold", "Dad", "D", "dad", """
< Close the door, we're not heating the street
> I'm not even home
< Then who opened it? :eyes:
""", quote="Close the door")

fail("h_sis_tv_remote", "Sister", "S", "sis", """
< Where's the remote?
> In your hand
< Oh :sweat:
""")

fail("h_mom_speaker", "Mom", "M", "mom", """
< Why is my phone talking?
> You're on speaker
< Everyone in the store heard about your date last night
> Mom! :angry:
""")

fail("h_friend_cooking", "Friend", "F", "friend", """
< Come over, I cooked!
> What did you make?
< Reservations. Meet me at the restaurant :smile:
""")

fail("h_kid_allowance", "Little Sis", "L", "sis", """
< Can I have $5?
> For what?
< I'm opening a business
> What business?
< Selling your toys back to you :smile:
""", quote="I'm a businesswoman")

fail("h_dad_parking", "Dad", "D", "dad", """
< Can you help me park?
> You've been driving for 30 years
< And parking for 2 :sweat:
""")

fail("h_gf_snack", "Babe", "B", "gf", """
< Are you eating my chips?
> No
< I can hear you through the phone :angry:
""")

fail("h_grandpa_videocall", "Grandpa", "G", "grandpa", """
< I can't see you
> Turn on your camera
< I'm wearing my glasses, it's on :sweat:
""")

fail("h_mom_wake_up", "Mom", "M", "mom", """
< Good morning sunshine
> It's 7am, why are you texting
< Check again. It's noon :angry:
""", quote="It's noon")

fail("h_bro_mirror_dance", "Bro", "B", "bro", """
< I saw you dancing through the window
> It was a workout
< The whole neighborhood saw your workout :smile:
""")

fail("h_friend_lost_keys", "Friend", "F", "friend", """
< I lost my keys
> Where did you last see them?
< If I knew, they wouldn't be lost :angry:
""")

fail("h_dad_grill", "Dad", "D", "dad", """
< Who wants burgers?
> Me!
< Great. Bring them. And the grill :smile:
""")

fail("h_sis_exam", "Sister", "S", "sis", """
< How was the exam?
> I studied for the wrong subject
< How?
> I'm very good at chemistry now :sweat:
""", quote="I studied")

fail("h_mom_dog_photo", "Mom", "M", "mom", """
< Look how cute! :photo:
> Mom, that's a wolf
< He looks friendly :love:
""")

fail("h_grandma_crossword", "Grandma", "G", "grandma", """
< 7 letters, "a young person who never calls"
> Grandma...
< Fits perfectly :smile:
""")

fail("h_boss_vacation", "Boss", "B", "boss", """
< Enjoy your vacation!
< Quick question
< Another quick question :sweat:
""")

fail("i_mom_new_word", "Mom", "M", "mom", """
< This pasta is bussin
> Mom where did you learn that
< From you. I read your texts :eyes:
""", quote="Mom learned a new word")

fail("i_dad_sale", "Dad", "D", "dad", """
< I saved $200 today!
> How?
< I bought a $400 grill on sale :smile:
""")

fail("i_sis_borrowed_charger", "Sister", "S", "sis", """
> Give my charger back
< I don't have it
> Your phone is at 100% and mine is dead :angry:
""")

fail("i_friend_moving", "Friend", "F", "friend", """
< Can you help me move on Saturday?
> I'm busy
< I didn't say which Saturday
> I'm busy every Saturday :sweat:
""")

fail("i_grandpa_password", "Grandpa", "G", "grandpa", """
< The computer wants a password
> What did you set?
< "password"
> And?
< It says wrong. I'm trying "Password" now :sweat:
""", quote="Password is password")

fail("i_mom_laundry", "Mom", "M", "mom", """
< Why are all your socks single?
> They're independent :smile:
""")

fail("i_bro_dinner_steal", "Bro", "B", "bro", """
< I'm eating your leftovers
> Those were for tomorrow!
< It is tomorrow somewhere :smile:
""")

fail("i_boss_early", "Boss", "B", "boss", """
< You're early today!
> I'm late for yesterday :sweat:
""")

fail("i_gf_anniversary", "Babe", "B", "gf", """
< Do you know what day it is?
> Tuesday?
< Try again :angry:
> Our anniversary! Of course! Happy Tuesday :love:
""", quote="Do you know what day it is?")

fail("i_dad_wifi_name", "Dad", "D", "dad", """
< I changed the wifi name
> To what?
< "Do your homework" :smile:
""")

fail("i_grandma_sticker", "Grandma", "G", "grandma", """
< :heart: :heart: :heart: :heart: :heart:
> I love you too grandma
< That was an accident but ok :love:
""")

fail("i_roomie_alarm", "Roommate", "R", "friend", """
< Your alarm went off 9 times
> I didn't hear it
< The neighbors did :angry:
""")

fail("i_mom_new_car", "Mom", "M", "mom", """
< I got a new car!
> Show me!
< :photo:
> Why is there a tree in the photo?
< It's a long story :sweat:
""", quote="I scratched it a little")

fail("i_friend_selfie_filter", "Friend", "F", "friend", """
< Is that you in your profile pic?
> Yes
< You look like a cartoon fox
> It's my natural beauty :smile:
""")

fail("i_dad_restaurant", "Dad", "D", "dad", """
< I'm at the restaurant you recommended
> And?
< They gave me a menu with QR code. Send help :sweat:
""")

fail("i_sis_babysit_pay", "Sister", "S", "sis", """
< Thanks for babysitting! Here's $10
> For 6 hours?
< And my eternal gratitude :love:
""")

fail("i_boss_password", "IT Support", "I", "boss", """
< Please change your password
> Why?
< It's on a sticky note on your monitor
< And on your mug :eyes:
""", quote="Your password is visible")

fail("i_mom_new_phone_fail", "Mom", "M", "mom", """
< How do I answer a call on this new phone?
> Slide the green button
< I slid it into the drawer :sweat:
""")

fail("i_grandpa_hi", "Grandpa", "G", "grandpa", """
< hi
> Hi grandpa!
< ok bye :smile:
""")

fail("i_bro_shower", "Bro", "B", "bro", """
< You've been in the shower for an hour
> I'm thinking
< Think faster, the water is cold for everyone :angry:
""")

fail("i_friend_secret_santa", "Friend", "F", "friend", """
< Who is my secret santa?
> It's a secret
< It's you. You're the only one who gives socks :eyes:
""", quote="Who got me socks?")

fail("i_dad_volume", "Dad", "D", "dad", """
< Turn down the music
> I'm wearing headphones
< Then turn down the headphones :angry:
""")

fail("i_mom_receipt", "Mom", "M", "mom", """
< What did you buy for $89 at 2am?
> A lamp
< A lamp
> It was a very good lamp :sweat:
""")

fail("i_grandma_hacker", "Grandma", "G", "grandma", """
< Someone hacked my Facebook
> What happened?
< It posted a cat picture
> Grandma, you have a cat
< Oh. That was me :smile:
""")

fail("i_babe_hoodie", "Babe", "B", "bf", """
< Have you seen my grey hoodie?
> No
< You're wearing it in your story
> We share it now. Love means sharing :love:
""", quote="My hoodie disappeared")

fail("i_dad_road_sign", "Dad", "D", "dad", """
< I'm lost
> Turn on the GPS
< The GPS is also lost :sweat:
""")

fail("i_sis_netflix_profile", "Sister", "S", "sis", """
< Why is my Netflix full of documentaries?
> I watched one
< You watched 40 :eyes:
""")

fail("i_neighbor_lawn", "Neighbor", "N", "neighbor", """
< Your grass is very tall
> I'm growing a forest
< The deer agree :smile:
""")

fail("i_mom_good_news", "Mom", "M", "mom", """
< I have news
> Good or bad?
< Depends. Your aunt is staying for a month :sweat:
""", quote="I have news")

fail("i_friend_cinema", "Friend", "F", "friend", """
< Movie at 8?
> Yes!
< It's 8:30 and you're not here
> I'm watching from the parking lot. Saving money :smile:
""")

fail("i_dad_cake", "Dad", "D", "dad", """
< Is there cake left?
> No
< Then why is there a cake in the fridge?
> It's my cake. There's no cake left for you :smile:
""")

fail("i_bro_test_mom", "Little Bro", "L", "bro", """
< Did mom say I can go out?
> She said ask your dad
< Dad said ask mom
> So the answer is no :sweat:
""")

fail("i_boss_monday", "Boss", "B", "boss", """
< Happy Monday!
> It's Tuesday
< I took Monday off. Happy Monday :smile:
""", quote="It's not Monday")

fail("i_grandma_typing", "Grandma", "G", "grandma", """
< I
< love
< you
> Grandma use one message
< I love you very much :love:
""")

fail("i_mom_gym_check", "Mom", "M", "mom", """
< How's the gym?
> Great!
< Your gym bag is still in the hallway :eyes:
""")

fail("i_sis_concert", "Sister", "S", "sis", """
< I got concert tickets!
> For who?
< For me and my friend
> I'm your friend
< My other friend :smile:
""")

fail("i_dad_tech_help", "Dad", "D", "dad", """
< Is the internet broken?
> No, why?
< I typed "internet" and nothing happened :sweat:
""", quote="Is the internet broken?")

fail("i_friend_recipe", "Friend", "F", "friend", """
< I followed the recipe exactly
> And?
< The recipe was for 12 people. I live alone :sweat:
""")

fail("i_mom_bday_sing", "Mom", "M", "mom", """
< Happy birthday to you! Happy birthday to you!
> Mom, I'm at work
< Happy birthday dear sweetie! :cake:
""")

fail("i_bro_math", "Little Bro", "L", "bro", """
< If I have 10 candies and you take 3
> You have 7
< No. I'll have 10. You're not taking my candy :angry:
""")

fail("i_babe_cooking", "Babe", "B", "gf", """
< I made you dinner :love:
> Wow! You cooked?
< I ordered it. But I opened the boxes myself :smile:
""", quote="I made it myself")

fail("i_grandpa_selfie", "Grandpa", "G", "grandpa", """
< I took a selfie :photo:
> Grandpa you can only see your forehead
< It's my best side :smile:
""")

fail("i_dad_lost_glasses", "Dad", "D", "dad", """
< Where are my glasses?
> On your head
< Thank you. I'm reading your text without them :sweat:
""")

fail("i_roomie_guest", "Roommate", "R", "friend", """
< Who is sleeping on our couch?
> I thought it was your friend
< I thought it was YOUR friend :eyes:
""")

fail("i_mom_fortune", "Mom", "M", "mom", """
< I went to a fortune teller
> What did she say?
< That you'll clean your room this year
> Mom, that's not a fortune teller
< It's a wish :love:
""", quote="Your future is clean")

fail("i_sis_driving", "Sister", "S", "sis", """
< I passed my driving test!
> Congratulations!
< Stay off the roads this week :smile:
""")

fail("i_friend_typo_mom", "Friend", "F", "friend", """
< Your mom is so nice
> Thanks!
< I meant you. Your mom is ok too :smile:
""")

fail("i_dad_bbq_smoke", "Neighbor", "N", "neighbor", """
< Should I call the fire department?
> No, my dad is grilling
< Ok. I'll call them anyway, just in case :sweat:
""")

fail("i_boss_new_guy", "Boss", "B", "boss", """
< Welcome to the team, new guy!
> I've been here 3 years
< And we're very happy you're new :smile:
""", quote="You're the new guy")

fail("i_mom_message_draft", "Mom", "M", "mom", """
< Draft: "Don't forget your keys"
< Sent it to myself by accident
> Did you take your keys?
< No :sweat:
""")

fail("i_grandma_like", "Grandma", "G", "grandma", """
< I liked your photo from 2014
> Grandma, that's 10 years ago
< I'm catching up :smile:
""")

fail("i_bro_borrow_shirt", "Bro", "B", "bro", """
< Can I borrow your shirt?
> Which one?
< The one you're saving for a special day :smile:
""")

fail("i_friend_dance_class", "Friend", "F", "friend", """
< That dance class was fun!
> Everyone was staring at us
< Because we were the best
> Because it was a yoga class :sweat:
""", quote="We were the only ones dancing")

fail("i_dad_new_hobby", "Dad", "D", "dad", """
< I started a new hobby
> What?
< Waiting for you to call :angry:
""")

fail("i_sis_pizza_toppings", "Sister", "S", "sis", """
< Pineapple on pizza?
> No
< I already ordered it :smile:
""")

fail("i_mom_plant_dead", "Mom", "M", "mom", """
< How's the plant I gave you?
> Great!
< Send a photo
> It's... resting :sweat:
""")

fail("i_grandpa_ringtone", "Grandpa", "G", "grandpa", """
< My phone is singing
> Someone is calling you!
< Oh. I've been listening to it for 5 minutes :smile:
""", quote="My phone is singing")

fail("i_babe_snoring", "Babe", "B", "bf", """
< You snore
> I don't snore
< I recorded it
> That's the fridge :sweat:
""")

fail("i_boss_casual_friday", "Boss", "B", "boss", """
< It's casual Friday
> So I can wear pajamas?
< Casual. Not "I gave up" :angry:
""")

fail("i_mom_selfie_stick", "Mom", "M", "mom", """
< I bought a selfie stick!
> Show me a photo
< :photo:
> That's the ceiling again :sweat:
""")

fail("i_friend_spa", "Friend", "F", "friend", """
< Where are you?
> Spa day
< You're in your bathtub
> With cucumbers. It counts :smile:
""", quote="I'm relaxing")

fail("i_dad_grammar", "Dad", "D", "dad", """
< Your welcome
> *You're
< Your correct :smile:
""")

fail("i_bro_halloween", "Bro", "B", "bro", """
< What are you for Halloween?
> No costume
< Ok so a regular scary person :smile:
""")

fail("i_grandma_youtube", "Grandma", "G", "grandma", """
< I have a YouTube channel now
> What do you post?
< Videos of my cat
< 3 subscribers. You, me and the cat :love:
""")

fail("i_mom_sign_off", "Mom", "M", "mom", """
< Dinner at 7. Love, Mom
> Mom, I know it's you
< Just making sure. Love, Mom :love:
""", quote="Love, Mom")

fail("i_friend_hiking", "Friend", "F", "friend", """
< How was the hike?
> We made it to the top!
< The top of what?
> The parking lot hill. Great view :smile:
""")

fail("i_dad_fish_photo", "Dad", "D", "dad", """
< Look at my catch! :fish:
> Dad that's from the supermarket
< I caught it on sale :smile:
""")

fail("i_sis_hair_dryer", "Sister", "S", "sis", """
< Did you take my hair dryer?
> No
< Your hair is very dry and fluffy :eyes:
""")

fail("i_boss_reply_late", "Boss", "B", "boss", """
< Sorry for the late reply
> It's ok
< I was replying to your message from March :sweat:
""", quote="Sorry for the late reply")

fail("i_mom_math", "Mom", "M", "mom", """
< I'll be home in 10 minutes
> Mom time or real time?
< Mom time
> See you in an hour :smile:
""")

fail("i_grandpa_wifi", "Grandpa", "G", "grandpa", """
< What's the wifi?
> Grandpa, it's the internet
< No, what IS it :think:
""")

fail("i_bro_sleepover", "Little Bro", "L", "bro", """
< Can my friends sleep over?
> How many?
< Only the whole class :smile:
""")

ORDER += [
    "g_bank_balance",
    "g_plant_name",
    "g_gym_selfie",
    "g_auto_love",
    "g_pizza_split",
    "g_grandma_hashtag",
    "g_dad_phone_case",
    "g_mom_ok",
    "g_cooking_smoke",
    "g_password_hint",
    "g_late_again",
    "g_new_glasses",
    "g_meeting_mute",
    "g_mom_typing",
    "g_doctor_google",
    "g_couch_steal",
    "g_mom_screenshot",
    "g_dad_joke_check",
    "g_group_bday",
    "g_neighbor_drums",
    "g_two_dinners",
    "g_cat_owner",
    "g_tidy_room",
    "g_quiet_kids",
    "g_road_trip",
    "g_grandma_voice",
    "g_dad_seat",
    "g_test_grade",
    "g_coworker_lunch",
    "g_gift_receipt",
    "g_dad_typo",
    "g_babysit",
    "g_mom_spy",
    "g_math_help",
    "g_grandpa_tech",
    "g_ex_playlist",
    "g_toast_burn",
    "g_dad_lawn",
    "g_cousin_name",
    "g_shoes_borrow",
    "g_boss_weekend",
    "g_grandma_emoji",
    "g_movie_spoiler",
    "g_dad_waiting",
    "g_fridge_note",
    "g_mom_selfie",
    "g_bro_new_haircut",
    "g_chores_list",
    "g_last_slice",
    "g_grandpa_sms",
    "g_dad_dinner_vote",
    "g_birthday_forgot",
    "g_pet_rename",
    "g_bro_borrowed",
    "g_mom_thumbs",
    "g_neighbor_wifi",
    "g_teacher_mom",
    "g_diet_fail",
    "g_dad_restart",
    "g_sleep_text",
    "g_car_wash",
    "g_mom_shopping",
    "g_kid_wifi",
    "g_boss_reply_all",
    "g_grandma_recipe",
    "g_gym_buddy",
    "g_dad_garage",
    "g_new_phone_mom",
    "g_roomie_dishes",
    "g_grandpa_weather",
    "g_sister_hoodie",
    "g_dad_followed",
    "h_mom_vacation",
    "h_dad_charger",
    "h_bro_game_save",
    "h_grandma_online",
    "h_wedding_rsvp",
    "h_mom_fake_cry",
    "h_dad_text_speed",
    "h_sis_mirror",
    "h_boss_coffee",
    "h_roomie_noise",
    "h_grandpa_email",
    "h_mom_bill",
    "h_friend_diet_pic",
    "h_dad_compliment",
    "h_little_sis_bet",
    "h_mom_parked",
    "h_job_interview",
    "h_dad_alarm",
    "h_grandma_spell",
    "h_bro_room_lock",
    "h_cat_sitter",
    "h_mom_groceries",
    "h_dad_movie",
    "h_sis_secret",
    "h_coworker_name",
    "h_mom_tiktok",
    "h_grandpa_lost",
    "h_friend_borrow_car",
    "h_dad_onions",
    "h_bro_pizza_order",
    "h_mom_password",
    "h_gf_choice",
    "h_grandma_skype",
    "h_dad_gift",
    "h_sis_food_order",
    "h_friend_plan",
    "h_mom_chores_pay",
    "h_roomie_shampoo",
    "h_dad_fixed",
    "h_bro_selfie",
    "h_boss_raise",
    "h_grandma_tv",
    "h_mom_hungry_kid",
    "h_friend_running",
    "h_dad_texting_mom",
    "h_sis_sweater",
    "h_grandpa_photo",
    "h_mom_late_text",
    "h_bro_honest",
    "h_neighbor_bbq",
    "h_dad_slang",
    "h_friend_apology",
    "h_mom_hairdresser",
    "h_teen_grounded",
    "h_grandma_gift_card",
    "h_boss_typo",
    "h_dad_cold",
    "h_sis_tv_remote",
    "h_mom_speaker",
    "h_friend_cooking",
    "h_kid_allowance",
    "h_dad_parking",
    "h_gf_snack",
    "h_grandpa_videocall",
    "h_mom_wake_up",
    "h_bro_mirror_dance",
    "h_friend_lost_keys",
    "h_dad_grill",
    "h_sis_exam",
    "h_mom_dog_photo",
    "h_grandma_crossword",
    "h_boss_vacation",
    "i_mom_new_word",
    "i_dad_sale",
    "i_sis_borrowed_charger",
    "i_friend_moving",
    "i_grandpa_password",
    "i_mom_laundry",
    "i_bro_dinner_steal",
    "i_boss_early",
    "i_gf_anniversary",
    "i_dad_wifi_name",
    "i_grandma_sticker",
    "i_roomie_alarm",
    "i_mom_new_car",
    "i_friend_selfie_filter",
    "i_dad_restaurant",
    "i_sis_babysit_pay",
    "i_boss_password",
    "i_mom_new_phone_fail",
    "i_grandpa_hi",
    "i_bro_shower",
    "i_friend_secret_santa",
    "i_dad_volume",
    "i_mom_receipt",
    "i_grandma_hacker",
    "i_babe_hoodie",
    "i_dad_road_sign",
    "i_sis_netflix_profile",
    "i_neighbor_lawn",
    "i_mom_good_news",
    "i_friend_cinema",
    "i_dad_cake",
    "i_bro_test_mom",
    "i_boss_monday",
    "i_grandma_typing",
    "i_mom_gym_check",
    "i_sis_concert",
    "i_dad_tech_help",
    "i_friend_recipe",
    "i_mom_bday_sing",
    "i_bro_math",
    "i_babe_cooking",
    "i_grandpa_selfie",
    "i_dad_lost_glasses",
    "i_roomie_guest",
    "i_mom_fortune",
    "i_sis_driving",
    "i_friend_typo_mom",
    "i_dad_bbq_smoke",
    "i_boss_new_guy",
    "i_mom_message_draft",
    "i_grandma_like",
    "i_bro_borrow_shirt",
    "i_friend_dance_class",
    "i_dad_new_hobby",
    "i_sis_pizza_toppings",
    "i_mom_plant_dead",
    "i_grandpa_ringtone",
    "i_babe_snoring",
    "i_boss_casual_friday",
    "i_mom_selfie_stick",
    "i_friend_spa",
    "i_dad_grammar",
    "i_bro_halloween",
    "i_grandma_youtube",
    "i_mom_sign_off",
    "i_friend_hiking",
    "i_dad_fish_photo",
    "i_sis_hair_dryer",
    "i_boss_reply_late",
    "i_mom_math",
    "i_grandpa_wifi",
    "i_bro_sleepover",
]
