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

# ───────── партия 2 (08.12.2026): 46 переписок — 24.12–08.01 ─────────

chat("hi_mummy_raat1", "Mummy", "M", "mom", "Mummy raat 1 baje online 😂 | Family WhatsApp Chat", """
< Beta, 1 baj gaya. So jao
> Mummy, aap bhi toh online ho :eyes:
< Main… tumhe check kar rahi thi
> 1 ghante se?
< Serial ka agla episode bhi check kar rahi thi :sweat:
""")

chat("hi_papa_petrol", "Papa", "P", "dad", "Papa: «Petrol kisne daala?» 😂 | Family WhatsApp Chat", """
< Bike mein petrol kisne daala?
> Maine papa :smile:
< Kitne ka?
> 100 ka
< Tank khaali hai
> 100 ka hi daala tha… phir Rahul ke ghar, phir mall, phir…
< Bas. Kal se cycle :angry:
""")

chat("hi_saas_biryani", "Mummy ji", "M", "saas", "Saas ne bahu ki biryani apni bata di 😂 | Family Chat", """
< Bahu, tumhari biryani ki photo kitty group mein daali :love:
> Achha mummy ji :love:
< Sab recipe pooch rahe hain
> Main bhej deti hoon
< Mat bhejna
< Maine bola hai maine banayi :smile:
""")

chat("hi_biwi_dhanteras", "Biwi", "B", "wife", "Biwi: «Kal Dhanteras hai» 😂 | Husband Wife WhatsApp Chat", """
< Suno, kal Dhanteras hai :love:
> Haan
< Sona lena shubh hota hai
> Haan
< Toh?
> 1 gram ka sikka book kar diya :smile:
< …
> Aur 2 gram ka bhi
< Ab baat hui :love:
""")

chat("hi_group_chai", "Sharma Parivar", "S", "group", "Family group: «Chai kaun banayega?» 😂 | Family Group Chat", """
<Papa> Chai kaun banayega?
<Didi> Bhaiya
<Bhaiya> Chotu
<Chotu> Main toh chhota hoon
<Mummy> Main bana rahi hoon
<Papa> Waah :love:
<Mummy> Sirf apne liye :smile:
""")

chat("hi_dadi_tv", "Dadi", "D", "gma", "Dadi aur Smart TV 😂 | Family WhatsApp Chat", """
< Beta, TV angrezi mein bol raha hai
> Dadi, galat app khul gaya
< Mera serial kahan gaya?
> Remote pe "Home" dabao
< Dabaya. Ab pooch raha hai "Are you still watching?"
> Haan dabao
< Main dekh rahi hoon. Ye kaun hota hai poochne wala? :angry:
""")

chat("hi_mummy_sheesha", "Mummy", "M", "mom", "Sheesha kisne toda? 😂 | Family WhatsApp Chat", """
< Khidki ka sheesha kisne toda?
> Mummy, gend ne
< Gend kisne maari?
> Bat ne
< Bat kiska tha?
> …Papa ka :smile:
< Papa bol rahe hain chhakka tumne maara tha :angry:
""")

chat("hi_biwi_5min", "Biwi", "B", "wife", "Biwi: «Bas 5 minute» 😂 | Husband Wife WhatsApp Chat", """
> Kitni der?
< Bas 5 minute
> 1 ghanta ho gaya
< Trial room mein hoon
> 3 ghante ho gaye :sweat:
< Aa gayi :love:
> Kya liya?
< Kuch pasand nahi aaya :smile:
""")

chat("hi_mummy_contact", "Mummy", "M", "mom", "Mummy ne Papa ka number kya save kiya 😂 | Family Chat", """
> Mummy, mera number kis naam se save hai?
< "Beta"
> Aur Didi ka?
< "Beti"
> Aur Papa ka?
< "Cylinder wala" :smile:
> Kyun??
< Dono hamesha late aate hain :angry:
""")

chat("hi_saas_tiffin", "Mummy ji", "M", "saas", "Saas: «Tiffin mein kya tha?» 😂 | Family WhatsApp Chat", """
< Bahu, aaj Raju ka tiffin kisne pack kiya?
> Maine mummy ji
< Usme kya tha?
> Salad
< Salad?? Mera beta ghaas khayega? :angry:
> Mummy ji, unhone hi bola tha. Diet pe hain
< Kal se do tiffin. Ek salad, ek mere parathe :smile:
""")

chat("hi_didi_result", "Didi", "D", "sis", "Didi ko result chhupane ki deal 😂 | Family WhatsApp Chat", """
> Didi, mera result Papa ko mat dikhana
< Kitne aaye?
> Maths mein 35
< Kya milega?
> 1 mahine tumhare bartan
< 2 mahine
> Deal :sweat:
< Waise Papa ne school app pe pehle hi dekh liya :smile:
""")

chat("hi_papa_exit", "Papa", "P", "dad", "Papa ne khud ko group se nikal diya 😂 | Family WhatsApp Chat", """
< Beta, mujhe group se kisne nikala?
> Kaunsa group papa?
< "Sharma Parivar"
> Admin toh aap the
< Haan
> Aapne khud ko nikala? :eyes:
< Galti se "Exit" dab gaya
< Tumhari mummy admin hai, wapas nahi daal rahi :sweat:
""")

chat("hi_nani_patle", "Nani", "N", "gma", "Nani: «Kitne patle ho gaye ho» 😂 | Family WhatsApp Chat", """
< Beta, kitne patle ho gaye ho
> Nani, main 85 kilo ka hoon
< Photo mein toh patle lag rahe the
> Wo filter tha :sweat:
< Phir bhi. Aaj gajar ka halwa :love:
""")

chat("hi_mummy_monday", "Mummy", "M", "mom", "Mummy: «Aaj Monday hai» 😳 | Family WhatsApp Chat", """
< Uth ja, college nahi jaana?
> Mummy, aaj Sunday hai
< Aaj Monday hai
> …
> Monday kaise?
< Tum kal poora din soye the :eyes:
""")

chat("hi_group_bua", "Sharma Parivar", "S", "group", "Bua 1 hafte ke liye aa rahi hai 😂 | Family Group Chat", """
<Bua> Main kal aa rahi hoon, 1 hafte ke liye :love:
<Papa> Swagat hai :pray:
<Mummy> [sticker:think]
<Mummy> Bahut accha
<Chotu> Bua, kaunsi mithai la rahi ho?
<Bua> Tumhare liye kaju katli :heart:
<Chotu> Toh 2 hafte ruko :smile:
""")

chat("hi_biwi_password", "Biwi", "B", "wife", "Biwi ne phone ka password daala… 😳 | Husband Wife Chat", """
< Tumhare phone ka password kya hai?
> Kyun?
< Bas aise hi
> Tumhara birthday :love:
< Galat hai
> …
< Ab batao, kiska birthday hai? :angry:
> Meri mummy ka :sweat:
""")

chat("hi_papa_khichdi", "Papa", "P", "dad", "Mummy maayke gayi, Papa ne khana banaya 😂 | Family Chat", """
< Tumhari mummy maayke gayi hai
> Toh khana?
< Maine khichdi banayi
> Kaisi bani?
< Kutta bhi nahi kha raha :sweat:
> Papa, humare paas kutta nahi hai
< Padosi ka hai. Usne bhi mana kar diya :sweat:
""")

chat("hi_mummy_bharta", "Mummy", "M", "mom", "Mummy: «Ye baingan nahi, bharta hai» 😂 | Family Chat", """
< Aaj kya banaun?
> Kuch bhi, bas baingan nahi
< Theek hai
< [voice 0:12]
> Mummy, kya bola?
< Baingan ka bharta. Ye baingan nahi, bharta hai :smile:
""")

chat("hi_saas_gift", "Mummy ji", "M", "saas", "Saas ko birthday gift 😂 | Family WhatsApp Chat", """
< Bahu, mere birthday pe kya de rahi ho? :love:
> Surprise hai mummy ji
< Hint do
> Aapki pasand ki cheez
< Saree? :love:
> Nahi
< Sona? :love:
> Aapke bete ko 1 din ke liye kitchen mein :smile:
< Ye sabse accha gift hai :rofl:
""")

chat("hi_didi_rishta", "Didi", "D", "sis", "Didi ke liye rishta aaya 😳 | Family WhatsApp Chat", """
> Didi, ladke wale aa rahe hain
< Kaun sa ladka?
> Engineer, Bangalore
< Photo bhej
> [sticker:laugh]
< Ye toh mera classmate hai :eyes:
< Exam mein meri copy dekh ke pass hua tha :angry:
""")

chat("hi_papa_pocket", "Papa", "P", "dad", "Papa se pocket money badhwane ki koshish 😂 | Family Chat", """
> Papa, pocket money badha do
< Kitni?
> 2000 se 3000
< Kyun?
> Mehngai badh gayi hai
< Tumhare marks bhi badhe?
> …
< Jab 90% aayenge, 3000 milenge :smile:
> Papa, mehngai ka marks se kya lena? :sweat:
""")

chat("hi_dadi_game", "Dadi", "D", "gma", "Dadi level 2150 pe 😂 | Family WhatsApp Chat", """
< Beta, mera candy wala game band ho gaya
> Dadi, lives khatam ho gayi
< Kaise milegi?
> 30 minute ruko ya paise do
< Kitne?
> 99 rupaye
< Tumhare Papa ka card daal diya :smile:
> Dadi!!
< Level 2150 ho gaya :love:
""")

chat("hi_pati_mummyjaisa", "Biwi", "B", "wife", "Pati: «Mummy jaisa khana banao» 😳 | Husband Wife Chat", """
> Mummy jaisa khana kab banaogi? :love:
< Mummy se seekh lo. Tum hi bana lo
> Mazaak kar raha tha
< Main bhi nahi kar rahi :smile:
< Kal se tum aur mummy dono kitchen mein :rofl:
""")

chat("hi_group_wifi", "Sharma Parivar", "S", "group", "Wifi ka bill kisne bhara? 😂 | Family Group Chat", """
<Papa> Wifi ka bill kisi ne bhara?
<Bhaiya> Nahi
<Didi> Nahi
<Chotu> Nahi
<Papa> Toh sab Netflix kaise dekh rahe ho?
<Chotu> Padosi ka wifi :smile:
<Papa> Password?
<Chotu> "Sharma123". Unhone humare naam pe rakha hai :eyes:
""")

chat("hi_mummy_dp", "Mummy", "M", "mom", "Mummy ki selfie bete ki DP pe 😂 | Family WhatsApp Chat", """
< Meri selfie kaisi hai?
> Acchi hai mummy
< Bas acchi?
> Bahut sundar :love:
< Toh DP pe kyun nahi lagayi?
> Mummy, wo MERI DP hai :sweat:
< Bete ki DP pe maa ki photo ho toh kya bura hai? :heart:
""")

chat("hi_saas_patla", "Mummy ji", "M", "saas", "Saas: «Mera beta patla ho gaya» 😂 | Family WhatsApp Chat", """
< Bahu, main kal aa rahi hoon
> Swagat hai mummy ji :pray:
< Khana mat banana
> Kyun?
< Mera beta 2 saal mein patla ho gaya hai :sweat:
> Mummy ji, unka 10 kilo badha hai :eyes:
< Wo sujan hai, bahu :sweat:
""")

chat("hi_papa_car", "Papa", "P", "dad", "Papa: «Pehle cycle theek se chala» 😂 | Family WhatsApp Chat", """
> Papa, mujhe car chalana sikhao
< Pehle cycle theek se chala
> Papa, main 22 ka hoon
< Pichli baar doodh wale ko cycle se gira diya tha :eyes:
> Wo 10 saal pehle tha
< Doodh wala aaj bhi humare ghar doodh nahi deta :angry:
""")

chat("hi_mummy_kitty", "Mummy", "M", "mom", "Mummy ko sab pata hai 😳 | Family WhatsApp Chat", """
< Beta, padosan ne nayi car li
> Achha
< Laal rang ki
> Achha
< Uski beti ka rishta bhi pakka
> Mummy, aapko itna sab kaise pata?
< Kitty party mein sab pata chalta hai :smile:
< Tumhari girlfriend ka naam bhi :eyes:
""")

chat("hi_bhai_chocolate", "Bhaiya", "B", "bro", "Bhaiya ne chocolate kha li 😂 | Family WhatsApp Chat", """
> Bhaiya, fridge mein chocolate thi
< Thi
> Kahan gayi?
< Pet mein :smile:
> Wo mujhe meri dost ne di thi :angry:
< Isliye itni meethi thi :love:
""")

chat("hi_group_dadi_bday", "Sharma Parivar", "S", "group", "Dadi ka birthday: «18 candles lagao» 😂 | Family Group Chat", """
<Mummy> Kal Dadi ka birthday hai :cake:
<Bua> Kitni candles lagayein?
<Dadi> 18 :love:
<Papa> Mummy, main 50 ka hoon
<Dadi> Main dil se 18 ki hoon :heart:
<Chotu> Toh cake bhi 18 wala. Chhota sa :smile:
""")

chat("hi_biwi_saas_call", "Biwi", "B", "wife", "Biwi ne saas ko kya bola 😂 | Husband Wife WhatsApp Chat", """
< Tumhari mummy ka call aaya tha
> Kya bola?
< Pooch rahi thi main khana banati hoon ya nahi
> Tumne kya bola?
< Maine bola aapka beta banata hai :smile:
> …
< Ab wo kal aa rahi hain tumhe sikhane :rofl:
""")

chat("hi_papa_font", "Papa", "P", "dad", "Papa ka phone aur font size 😂 | Family WhatsApp Chat", """
< Beta, phone mein sab bada bada aa raha hai
> Papa, font badh gaya hai
< Chhota kaise karun?
> Settings mein, "Display"
< Ho gaya
< Ab itna chhota hai ki tumhari mummy ke message nahi dikh rahe :smile:
< Aise hi rehne do :smile:
""")

chat("hi_mummy_ghee", "Mummy", "M", "mom", "Mummy ne hostel mein 5 kilo ghee bheja 😂 | Family Chat", """
< Beta, ghee bhej rahi hoon
> Mummy, hostel mein jagah nahi hai
< 5 kilo hai
> Mummy!!
< Aur achaar 3 kilo
> Courier wala 800 extra maang raha hai
< De dena. Ghee 2000 ka hai, faayda hi hai :smile:
""")

chat("hi_saas_yoga", "Mummy ji", "M", "saas", "Saas: «Kal se subah 6 baje yoga» 😂 | Family WhatsApp Chat", """
< Bahu, kal se subah 6 baje yoga
> Ji mummy ji
< …
< Bahu, tum aa gayi?
> Haan mummy ji, 6 baje se yahan hoon
< Main… kal se pakka :sweat:
""")

chat("hi_group_trip", "Sharma Parivar", "S", "group", "Family trip: Goa ya Haridwar? 😂 | Family Group Chat", """
<Bhaiya> Goa chalein? :love:
<Didi> Haan!
<Chotu> Haan!!
<Papa> Budget?
<Bhaiya> 50,000
<Papa> Haridwar chalte hain :pray:
""")

chat("hi_mummy_party", "Mummy", "M", "mom", "Mummy: «20 dost? Theek hai» 😳 | Family WhatsApp Chat", """
> Mummy, birthday pe 20 dost bulaun?
< 20?? :eyes:
> Pizza party :love:
< Theek hai
> Sach??
< Haan. Pizza tum apni gullak se mangwaoge :smile:
""")

chat("hi_papa_chashma", "Papa", "P", "dad", "Papa ka chashma kho gaya 😂 | Family WhatsApp Chat", """
< Beta, mera chashma nahi mil raha
> Bed pe dekha?
< Nahi
> Bathroom mein?
< Nahi
> Papa, phir mera message kaise padh rahe ho? :eyes:
< …
< Mil gaya. Aankh pe tha :sweat:
""")

chat("hi_didi_kurti", "Didi", "D", "sis", "Didi ki kurti behen ki story mein 😳 | Family WhatsApp Chat", """
< Meri nayi kurti kahan hai?
> Pata nahi didi
< Tumhari Instagram story mein hai :eyes:
> Wo… usi jaisi thi
< Price tag pe mera naam likha hai :angry:
> Didi, size ekdum sahi tha :smile:
""")

chat("hi_biwi_maayka", "Biwi", "B", "wife", "Biwi maayke ja rahi hai 😂 | Husband Wife WhatsApp Chat", """
< Main 1 hafte ke liye maayke ja rahi hoon
> Theek hai :love:
< Itne khush?
> Nahi nahi, dukhi hoon :sweat:
< Khana kaise banaoge?
> Zomato
< Tumhari mummy ko bol diya. Roz subah 7 baje tiffin aayega :rofl:
""")

chat("hi_mummy_jeans", "Mummy", "M", "mom", "Mummy ne jeans dho di… jeb mein 500 the 😭 | Family Chat", """
< Beta, tumhari jeans dho di
> Mummy!! Jeb mein 500 the
< Ab 500 ke 50 tukde hain :sweat:
> …
< Par saaf hain :smile:
""")

chat("hi_saas_ludo", "Mummy ji", "M", "saas", "Saas aur Ludo 😂 | Family WhatsApp Chat", """
< Bahu, Ludo khelogi?
> Mummy ji, khana bana rahi hoon
< Bas 1 game
> Theek hai :smile:
< …
< Bahu tum jeet gayi. Dobara :angry:
> Mummy ji, 11 baj gaye. Khana?
< Pehle mujhe jeetne do :angry:
""")

chat("hi_papa_chai", "Papa", "P", "dad", "Doctor ne Papa ki chai band ki 😂 | Family WhatsApp Chat", """
< Doctor ne bola chai band
> Achha hai papa
< 1 cup chalega?
> Doctor ne band bola hai
< Doctor ne cup band bola. Glass mein pee sakta hoon :smile:
""")

chat("hi_group_naam", "Sharma Parivar", "S", "group", "Family group mein baby ka naam 😂 | Family Group Chat", """
<Bhaiya> Hum baby ka naam soch rahe hain :love:
<Dadi> Ramesh
<Bua> Aarav
<Chotu> Thanos :smile:
<Bhaiya> Beti hai :sweat:
<Dadi> Tab bhi Ramesh accha hai :love:
""")

chat("hi_mummy_educational", "Mummy", "M", "mom", "«Mummy, ye educational hai» 😂 | Family WhatsApp Chat", """
< TV band kar, padhai kar
> Mummy, ye educational hai
< Kya dekh raha hai?
> Discovery
< Ye cartoon hai :angry:
> Cartoon bhi educational hota hai :smile:
< Chappal bhi :angry:
""")

chat("hi_papa_anniversary", "Papa", "P", "dad", "Papa ne anniversary gift poocha 😂 | Family WhatsApp Chat", """
< Beta, anniversary pe mummy ko kya doon?
> Saree?
< Pichli baar di thi
> Phone?
< Usse unhone kitty group bana liya :sweat:
> Ek din aap khana bana do :smile:
< Nahi beta, saree hi theek hai :sweat:
""")


ORDER = list(CHATS)
assert len(ORDER) == len(set(ORDER))
