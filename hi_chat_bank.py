"""«Ghar Ki Chat» — семейные переписки на хинглише (хинди латиницей), 08.12.2026.
Михаил: «давай сделаем новый канал… семейные чаты… шуток месяца на 3». Ниша (выдача YouTube 8.12): переписки
про любовь и друзей — у многих (Typing Tales 129K подп., хиты до 3,4M), семейные переписки в виде чата — почти никто.
Темы — мама и «Шарма-джи ка бета», папа и счета, бабушка и пересылки, свекровь и невестка, жена и муж, семейный групп-чат.

Запись: chat(key, who, avatar, color, title, msgs)
  «< текст» — собеседник, «> текст» — «я», «<Имя> текст» — групповой чат.
  эмодзи — :smile: :eyes: :love: :sweat: :heart: :rofl: :angry: :think: :pray: :cake: :tree: :money: :ok: :laugh:
  особые — [voice 0:42] [call] [deleted] [sticker:laugh]
Очередь — ORDER (3 в день: 09:00, 14:00, 20:30 по Индии). Новые — в конец, партиями.
"""
import re

CHATS = {}
COL = {"mom": (214, 120, 120), "dad": (96, 140, 190), "wife": (196, 110, 160), "husb": (90, 120, 170),
       "gma": (200, 150, 90), "saas": (190, 110, 90), "aunt": (170, 120, 170), "group": (40, 140, 150),
       "sis": (210, 130, 150), "bro": (90, 130, 170), "frnd": (220, 100, 120), "kid": (110, 150, 110)}
NAMES = {"Mummy": (190, 80, 110), "Papa": (60, 110, 180), "Didi": (200, 120, 60), "Bhaiya": (70, 150, 80),
         "Chotu": (60, 140, 140), "Dadi": (160, 120, 60), "Bua": (170, 90, 170), "Chachu": (110, 130, 60),
         "Mamaji": (90, 90, 160), "Nani": (150, 110, 70)}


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


# ───────── партия 1 (08.12.2026): 45 переписок — 09–23.12 ─────────

chat("hi_mummy_maggi", "Mummy", "M", "mom", "Mummy: «Maggi khana nahi hai» 😂 | Family WhatsApp Chat", """
< Beta, khana khaya?
> Haan mummy
< Kya khaya?
> Maggi :smile:
< Ye khana nahi hai
< Sharma ji ke bete ki shaadi ho gayi
> Mummy, Maggi aur shaadi ka kya connection?
< Biwi hoti toh Maggi nahi khaata :eyes:
""")

chat("hi_saas_mehmaan", "Mummy ji", "M", "saas", "Saasu Maa: «Kal thode mehmaan aa rahe hain» 😳 | Family Chat", """
< Bahu, kal thode mehmaan aa rahe hain
> Ji mummy ji. Kitne log?
< Bas thode se :smile:
> Phir bhi, kitne?
< 40 :smile:
> 40?? :eyes:
< Baaki shaam ko aayenge :smile:
""")

chat("hi_group_ladoo", "Sharma Parivar", "S", "group", "12 ladoo the… ab 3 hain 😳 | Family Group Chat", """
<Mummy> Dabbe mein 12 ladoo the. Ab 3 hain :angry:
<Bhaiya> Maine 2 khaye
<Didi> Maine 1
<Chotu> Main toh school mein tha
<Mummy> Toh baaki 6 kisne khaye?
<Papa> [deleted]
<Didi> Papa ne "bahut tasty the" likh ke delete kiya :eyes:
<Papa> Sugar check karne ke liye khaye the :sweat:
""")

chat("hi_papa_ac", "Papa", "P", "dad", "Papa: «AC kisne chalaya?» 😂 | Family WhatsApp Chat", """
< AC kisne chalaya?
> Papa, main toh college mein hoon
< Bijli ka bill 8000 aaya hai :angry:
> Bhaiya se puchiye
< Bhaiya Pune mein hai
> Didi?
< Didi ki shaadi 2 saal pehle ho gayi
> Toh phir kaun?
< Tumhari mummy. AC 16 pe, kambal odh ke so rahi hai :eyes:
""")

chat("hi_mummy_marks", "Mummy", "M", "mom", "Sharma ji ke bete ke 95 aaye… 😂 | Family WhatsApp Chat", """
< Result aaya?
> Haan mummy, 92% :love:
< Sharma ji ke bete ke 95 aaye
> Mummy, uske 95 out of 200 hain
< …
< Achha. Mera beta topper hai :heart:
< Aaj aloo paratha banaungi :smile:
""")

chat("hi_dadi_forward", "Dadi", "D", "gma", "Dadi ka Good Morning forward 😂 | Family WhatsApp Chat", """
< Good morning beta :pray: :heart:
< Ye message 10 logon ko bhejo warna 7 saal buri kismat :eyes:
> Dadi, ye fake hai
< Maine 10 ko bhej diya
> Kisko?
< Tumhe. 10 baar :smile:
""")

chat("hi_biwi_sale", "Biwi", "B", "wife", "Biwi: «Sirf 2 kurtis li» 😳 | Husband Wife WhatsApp Chat", """
< Suno, sale lagi hai :love:
> Kitna kharcha hua?
< Sirf 2 kurtis li
> Bas 2? :smile:
< Aur 2 saree, 1 bag, 3 chappal
> Ye "sirf 2" kaise hua?
< Kurtis toh 2 hi li na :smile:
""")

chat("hi_papa_voice", "Papa", "P", "dad", "Papa ka 6 minute ka voice note 😂 | Family WhatsApp Chat", """
< [voice 6:12]
> Papa, 6 minute ka voice note?
> Text kar do na
< Ok
< Beta
< Main
< Station
< Pe
< Hoon
< Lene aa jao :smile:
> Papa… voice note hi theek tha :sweat:
""")

chat("hi_mummy_dost", "Mummy", "M", "mom", "Dost ke ghar rukne ka plan… 😂 | Family WhatsApp Chat", """
> Mummy, aaj Rahul ke ghar ruk jaun?
< Rahul ki mummy mere saath kitty party mein hai
< Wo bol rahi hai Rahul aaj humare ghar ruk raha hai :eyes:
> …
< Dono ghar aa jao. Chappal ready hai :angry:
""")

chat("hi_bhai_wifi", "Bhaiya", "B", "bro", "Wifi ka password badal gaya 😳 | Family WhatsApp Chat", """
> Bhaiya, wifi ka password?
< Mummy se pooch
> Mummy ne bola Papa se pooch
< Papa ne badal diya
> Kyun??
< Tune kal raat 3 baje tak reels dekhi
< Router Papa ke room mein hai :eyes:
""")

chat("hi_nani_halka", "Nani", "N", "gma", "Nani: «Halka sa khana banaungi» 😂 | Family WhatsApp Chat", """
< Beta, kab aa rahe ho?
> Nani, kal subah
< Kya khaoge?
> Kuch bhi, halka sa
< Theek hai. Halka sa :smile:
< Aloo paratha, chole bhature, kheer, gulab jamun aur biryani :love:
> Nani, ye halka hai?? :eyes:
< Halwai nahi bulaya, itna halka hai :smile:
""")

chat("hi_chachi_salary", "Chachi", "C", "aunt", "Chachi: «Salary kitni hai?» 😂 | Family WhatsApp Chat", """
< Beta, job lag gayi?
> Haan chachi :smile:
< Kitna milta hai?
> Theek-thaak
< Phir bhi?
> Utna jitna aapke Bunty ko milta hai :smile:
< …
< Achha beta, khush raho :pray:
""")

chat("hi_didi_lipstick", "Didi", "D", "sis", "Didi ki 3000 wali lipstick 😳 | Family WhatsApp Chat", """
> Didi, tumhari lipstick kahan hai?
< Kyun?
> Bas aise hi
< Chotu, sach bol :angry:
> Mummy ko video call pe "makeup tutorial" diya tha :sweat:
< Kiski lipstick se?
> Teri 3000 wali se :smile:
< [call]
""")

chat("hi_papa_upi", "Papa", "P", "dad", "Papa ne UPI se 5000 bhej diye 😳 | Family WhatsApp Chat", """
< Beta, galti se 5000 bhej diye
> Kisko papa??
< "Sabziwala Ramesh"
> Sabzi kitne ki thi?
< 50 rupaye :sweat:
> Papa! 5000 kaise?
< Do zero zyada daba diye
< Ramesh bol raha hai ab mahine bhar sabzi free :smile:
""")

chat("hi_mummy_safai", "Mummy", "M", "mom", "Mummy: «Kal se Diwali ki safai» 😂 | Family WhatsApp Chat", """
< Kal se ghar ki safai shuru :smile:
> Mummy, main exam mein busy hoon
< Exam kab hai?
> March mein
< Abhi December hai :angry:
> Padhai jaldi shuru karni chahiye :sweat:
< Pankha saaf karke padhna :smile:
""")

chat("hi_biwi_lastseen", "Biwi", "B", "wife", "Biwi: «Last seen raat 2 baje?» 😳 | Husband Wife Chat", """
< Last seen raat 2 baje?
> Kaam kar raha tha
< Raat ke 2 baje kaunsa kaam?
> Office ka
< Tumhara office reels pe chalta hai? :eyes:
> …
< Sab dikhta hai. Meri reel pe like kyun nahi kiya? :angry:
""")

chat("hi_saas_daal", "Mummy ji", "M", "saas", "Saasu Maa: «Daal mein namak zyada tha» 😂 | Family Chat", """
< Bahu, aaj daal mein namak zyada tha
> Sorry mummy ji, kal kam daalungi
< Haan, dhyaan rakhna :smile:
> Ji
> Waise aaj daal aapne banayi thi :smile:
< …
< Bahu, aaj dinner bahar karte hain :love:
""")

chat("hi_group_photo", "Sharma Parivar", "S", "group", "Bachpan ki photo… twist end mein 😂 | Family Group Chat", """
<Bua> Sab apni bachpan ki photo bhejo :love:
<Bhaiya> Ye rahi meri :smile:
<Didi> Ye toh main hoon :angry:
<Bhaiya> Nahi, ye main hoon
<Mummy> Dono galat ho. Ye Papa hain :smile:
<Papa> 1985, Shimla :love:
""")

chat("hi_dadi_haldi", "Dadi", "D", "gma", "Dadi vs Doctor 😂 | Family WhatsApp Chat", """
< Beta, khaansi hai?
> Haan dadi, thodi si
< Haldi wala doodh pi
> Doctor ne dawai di hai
< Doctor ko kya pata
> Dadi, doctor MBBS hai
< Maine 5 bachche bade kiye hain. Haldi doodh pi :angry:
> Ji dadi :sweat:
""")

chat("hi_papa_match", "Papa", "P", "dad", "Papa ko match nahi dekhne diya 😂 | Family WhatsApp Chat", """
< India jeet raha hai?
> Haan papa, 2 ball pe 4 run chahiye
< Score batate rehna
> Aap TV pe dekh lo na
< Tumhari mummy ne serial laga diya hai :sweat:
> Remote le lo
< Remote unke paas hai. Aur himmat mere paas nahi :sweat:
""")

chat("hi_mummy_hostel", "Mummy", "M", "mom", "Mummy: «Hostel ka khana kaisa hai?» ❤️ | Family WhatsApp Chat", """
< Hostel ka khana kaisa hai?
> Bahut accha mummy :smile:
< Sach bol
> Daal mein daal nahi, paani hai :sweat:
< Main 20 ladoo bhej rahi hoon
> Mummy, dost sab kha jayenge
< 40 bhej rahi hoon. 20 unke, 20 tere :heart:
""")

chat("hi_biwi_aajkyahai", "Biwi", "B", "wife", "Biwi: «Aaj kya hai?» 😳 | Husband Wife WhatsApp Chat", """
< Aaj kya hai?
> Mangalvaar
< Aur?
> Ghar mein sabzi khatam hai?
< Aur?
> Ohh… happy anniversary jaan :love:
< Wo kal thi :angry:
> Isliye aaj surprise dinner hai :sweat:
""")

chat("hi_mummy_storage", "Mummy", "M", "mom", "Mummy ka phone full 😂 | Family WhatsApp Chat", """
< Beta, phone pe "storage full" aa raha hai
> Mummy, faltu photos delete karo
< Kaunsi faltu?
> Kitni photos hain?
< 18,000 :smile:
> Mummy!!
< Sab Good Morning wali hain
< Delete kaise karun, bhagwan ki photo hai :pray:
""")

chat("hi_didi_rakhi", "Didi", "D", "sis", "Didi: «Rakhi pe iPhone chahiye» 😳 | Family WhatsApp Chat", """
> Didi, Rakhi pe kya chahiye?
< iPhone :love:
> Kuch aur?
< 5000 cash bhi chalega
> Didi, meri pocket money 2000 hai
< Toh Papa se le
> Papa bol rahe hain unhone Bua ko kabhi kuch nahi diya :sweat:
< Bua ko abhi bata rahi hoon :smile:
""")

chat("hi_saas_remote", "Mummy ji", "M", "saas", "Saas: «Remote kahan hai?» 😂 | Family WhatsApp Chat", """
< Bahu, remote kahan hai?
> Mummy ji, Papa ji ke paas
< Unse le lo
> Wo match dekh rahe hain
< Mera serial shuru ho gaya :angry:
> Mummy ji, phone pe dekh lo
< Bahu tum bahut smart ho :love:
< Ab Papa ji ka phone charging se nikaal do :smile:
""")

chat("hi_papa_gym", "Papa", "P", "dad", "Papa ne gym join kiya 😂 | Family WhatsApp Chat", """
< Beta, gym join kar liya. 12000 fees :smile:
> Wah papa! Kab se ja rahe ho?
< Kal se
> Pakka?
< Pakka :ok:
< …
< Gym wale ka call aaya
< Bol raha hai 3 mahine ho gaye, ek baar aa jao, darwaza dikha dete hain :sweat:
""")

chat("hi_mummy_reel", "Mummy", "M", "mom", "Mummy aapko Instagram pe follow karti hai 😳 | Family Chat", """
< Padhai ho rahi hai?
> Haan mummy, poori raat padhunga
< Achha
< Tumhari reel 2 minute pehle upload hui hai :eyes:
> Wo schedule ki thi :sweat:
< Bewakoof samjha hai? Main tumhe follow karti hoon :angry:
""")

chat("hi_group_shaadi", "Sharma Parivar", "S", "group", "Family group mein shaadi ka card 😂 | Family Group Chat", """
<Mamaji> Pinky ki shaadi 12 Feb ko :love:
<Mummy> Badhai ho :pray:
<Papa> Badhai :pray:
<Chotu> Mamaji, DJ hoga?
<Mamaji> Haan beta
<Chotu> Aur biryani?
<Mamaji> Haan
<Chotu> Toh mera naam 3 baar likh lo :smile:
""")

chat("hi_dadi_videocall", "Dadi", "D", "gma", "Dadi ki video call 😂 | Family WhatsApp Chat", """
< Beta, video call karo
> Dadi, kiya tha. Aapka camera ulta hai
< Mujhe toh tum dikh rahe ho
> Aapko main dikh raha hoon, mujhe sirf pankha :sweat:
< Pankha saaf hai na? :smile:
""")

chat("hi_mummy_chawal", "Mummy", "M", "mom", "Beta pehli baar chawal bana raha hai 😂 | Family WhatsApp Chat", """
> Mummy, chawal mein kitna paani daalte hain?
< Kitne log ho?
> Main akela
< Chawal kitna liya?
> 2 kilo :smile:
< …
< Beta, tum akele ho ya poora hostel? :eyes:
""")

chat("hi_biwi_diet", "Biwi", "B", "wife", "Biwi: «Kal se diet shuru» 😂 | Husband Wife WhatsApp Chat", """
< Kal se diet shuru :smile:
> Bahut badhiya
< Aaj last day hai. Pizza mangwa lo
> Ok
< Aur ice cream
> Ok
< Aur samose bhi
> Ye diet ka last day hai ya Diwali? :eyes:
""")

chat("hi_papa_selfie", "Papa", "P", "dad", "Papa ne galti se selfie bhej di 😳 | Family WhatsApp Chat", """
< [deleted]
> Papa, kya delete kiya?
< Kuch nahi
> Bataiye na :smile:
< Galti se selfie chali gayi
< Family group mein bhi :sweat:
> Papa, wahan 50 log hain :eyes:
< Bua ne "nice pic" likha hai :smile:
""")

chat("hi_saas_bluetick", "Mummy ji", "M", "saas", "Saas ne seekha «blue tick» 😂 | Family WhatsApp Chat", """
< Bahu, ye "blue tick" kya hota hai?
> Mummy ji, matlab message padh liya
< Achha
< Tumne mera message 2 ghante pehle padha tha
< Jawab nahi diya :angry:
> Mummy ji, main aapke saamne baithi hoon :sweat:
""")

chat("hi_mummy_google", "Mummy", "M", "mom", "Sharma ji ka beta Google mein hai 😂 | Family WhatsApp Chat", """
< Beta, Sharma ji ka beta engineer ban gaya
> Mummy, main bhi engineer hoon
< Wo Google mein hai
> Main bhi Google pe hi hoon
> Roz job search karta hoon :sweat:
""")

chat("hi_papa_bill", "Papa", "P", "dad", "Papa ka restaurant bill 😳 | Family WhatsApp Chat", """
< Beta, restaurant ka bill 4000 aaya
> Itna? Kya khaya?
< 2 thali aur 2 chai
> Thali 1500 ki?
< Nahi. GST, service charge aur "candle light" :angry:
> Candle light?
< Bijli gayi thi. Candle jalayi aur bill mein jod di :sweat:
""")

chat("hi_didi_photographer", "Didi", "D", "sis", "Didi ki shaadi ka photographer 😂 | Family WhatsApp Chat", """
< Chotu, meri shaadi mein photo tu khinchega
> Kitne milenge?
< Bhai hai tu mera :angry:
> Photographer 50000 leta hai :smile:
< Theek hai, 500 dungi
> Didi, 500 mein sirf blur photo aayegi :smile:
""")

chat("hi_mummy_5min", "Mummy", "M", "mom", "«5 minute mein aa raha hoon» 😂 | Family WhatsApp Chat", """
< Kahan ho?
> Raste mein hoon mummy, 5 minute
< Location bhejo
> Network nahi hai
< Tumhari location gali ki dukaan dikha rahi hai :eyes:
> Wahi se aa raha hoon :sweat:
< Samose le aana, 6 :smile:
""")

chat("hi_dadi_youtube", "Dadi", "D", "gma", "Dadi ka YouTube channel 😂 | Family WhatsApp Chat", """
< Beta, mera bhajan YouTube pe daal do :pray:
> Theek hai dadi
< Kitne views aaye?
> 3
< Kaun kaun?
> Main, mummy aur papa :smile:
< Kal se poora mohalla dekhega. Sabko bol diya :smile:
""")

chat("hi_pati_dinner", "Pati", "P", "husb", "Pati: «Aaj dinner main banaunga» 😂 | Husband Wife Chat", """
< Aaj dinner main banaunga :love:
> Sach? :love:
< Haan. Kya banaun?
> Paneer butter masala
< Ok
< [voice 0:45]
> Ye awaaz kaisi thi??
< Aag nahi lagi, bas dhuan hai. Zomato khol do :sweat:
""")

chat("hi_mummy_sheru", "Mummy", "M", "mom", "Mummy: «Ghar pe kutta nahi aayega» 😂 | Family WhatsApp Chat", """
> Mummy please, ek puppy le aayein? :love:
< Bilkul nahi
> Main sab kaam karunga
< Nahi
< …
< Sheru ko doodh pila diya?
> Mummy, aapne toh mana kiya tha
< Wo meri sunta hai, tumhari nahi :smile:
""")

chat("hi_group_diwali", "Sharma Parivar", "S", "group", "«Beta Diwali pe aa rahe ho?» 😂 | Family Group Chat", """
<Mummy> Beta, Diwali pe aa rahe ho? :love:
<Papa> Ticket jaldi book karo
<Dadi> Main ladoo bana rahi hoon
<Bua> Mere liye perfume laana
<Chachu> Mere liye iPhone :smile:
> Main Delhi mein hi hoon. 20 minute door :sweat:
""")

chat("hi_saas_kangan", "Mummy ji", "M", "saas", "Saasu Maa ka kangan kho gaya 😂 | Family WhatsApp Chat", """
< Bahu, mera sone ka kangan nahi mil raha :think:
> Almari mein dekha mummy ji?
< Haan
> Mandir mein?
< Haan
> Aapke haath mein? :smile:
< …
< Bahu, tum hi meri asli beti ho :love:
""")

chat("hi_papa_status", "Papa", "P", "dad", "Papa ka pehla WhatsApp status 😳 | Family WhatsApp Chat", """
< Beta, status kaise lagate hain?
> Kya lagana hai papa?
< Apni photo
> Gallery se chuno aur upload
< Lag gaya :smile:
> Papa, aapne bank ka balance laga diya :eyes:
< [deleted]
""")

chat("hi_mummy_kurkure", "Mummy", "M", "mom", "Mummy ke chhupe hue kurkure 😂 | Family WhatsApp Chat", """
< Mere kurkure kisne khaye? :angry:
> Aap kurkure khaati ho?
< Haan, chhupa ke rakhe the
> Kahan?
< Daal ke dabbe mein
> Isliye kal daal crunchy thi :sweat:
""")

ORDER = list(CHATS)
assert len(ORDER) == len(set(ORDER))
