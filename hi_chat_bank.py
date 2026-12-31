"""«Ghar Ki Chat» — семейные переписки на хинглише (хинди латиницей), 08.12.2026.
Михаил: «давай сделаем новый канал… семейные чаты… шуток месяца на 3». Ниша (выдача YouTube 8.12): переписки
про любовь и друзей — у многих (Typing Tales 129K подп., хиты до 3,4M), семейные переписки в виде чата — почти никто.
Темы — мама и «Шарма-джи ка бета», папа и счета, бабушка и пересылки, свекровь и невестка, жена и муж, семейный групп-чат.

Запись: chat(key, who, avatar, color, title, msgs)
  «< текст» — собеседник, «> текст» — «я», «<Имя> текст» — групповой чат.
  эмодзи — :smile: :eyes: :love: :sweat: :heart: :rofl: :angry: :think: :pray: :cake: :tree: :money: :ok: :laugh:
  особые — [voice 0:42] [call] [deleted] [sticker:laugh]
Очередь — ORDER (3 в день: 09:00, 14:00, 20:30 по Индии). Новые — в конец, партиями.
Бренды еды, доставки и такси не называем (Михаил 23.12.2026): Maggi → noodles, Zomato → online order, Uber → cab.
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
< Aag nahi lagi, bas dhuan hai. Online order kar do :sweat:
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
> Online order kar lunga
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


# ───────── партия 3 (08.12.2026): 40 обычных + 7 к праздникам ─────────

chat("hi_mummy_dabba", "Mummy", "M", "mom", "Mummy ka dabba wapas kab aayega? 😂 | Family WhatsApp Chat", """
< Mera dabba wapas kab aayega?
> Kaunsa dabba mummy?
< Jisme Sharma aunty ko halwa bheja tha
> Wo 2 saal pehle tha??
< Haan. Wo dabba nahi, izzat thi :angry:
""")

chat("hi_papa_emi", "Papa", "P", "dad", "Papa: «Phone EMI pe liya?» 😂 | Family WhatsApp Chat", """
< Beta, naya phone kitne ka hai?
> 80,000 papa. EMI pe liya :smile:
< Kitni EMI?
> 24 mahine
< Phone 24 mahine chalega?
> …
< Pichla 8 mahine mein toda tha :eyes:
""")

chat("hi_saas_reels", "Mummy ji", "M", "saas", "Saas ki reel viral ho gayi 😂 | Family WhatsApp Chat", """
< Bahu, meri reel pe 1000 like aaye :love:
> Wah mummy ji! Kaunsi?
< Jisme main tumhe daant rahi hoon :rofl:
> Mummy ji!! :sweat:
< Comment mein sab likh rahe hain "saas ho toh aisi" :love:
""")

chat("hi_mummy_bai", "Mummy", "M", "mom", "Mummy: «Aaj bai nahi aayegi» 😳 | Family WhatsApp Chat", """
< Aaj bai nahi aayegi
> Toh?
< Toh bartan tum dhoge
> Mummy, main office mein hoon
< Work from home hai na? :eyes:
> …Haan
< Camera band karke dho lena :smile:
""")

chat("hi_papa_inverter", "Papa", "P", "dad", "Bijli gayi, inverter bhi gaya 😂 | Family WhatsApp Chat", """
< Bijli chali gayi
> Inverter chalu karo papa
< Kiya. Nahi chal raha
> Battery?
< Tumne raat bhar laptop charge kiya tha :angry:
> Sirf laptop?
< Aur AC bhi tumne hi chalaya tha :angry:
""")

chat("hi_didi_pulao", "Didi", "D", "sis", "Didi ne pehli baar khana banaya 😂 | Family WhatsApp Chat", """
< Aaj maine pehli baar khana banaya :love:
> Kya banaya didi?
< Pulao
> Kaisa bana?
< Papa ne do baar khaya :love:
> Wah!
< Pehli baar mein samjhe nahi ki kya hai :sweat:
""")

chat("hi_group_tanki", "Sharma Parivar", "S", "group", "Paani ki tanki overflow 😂 | Family Group Chat", """
<Papa> Tanki overflow ho rahi hai :angry:
<Mummy> Motor kisne chalaya?
<Bhaiya> Maine nahi
<Didi> Maine nahi
<Chotu> Maine… 2 ghante pehle :sweat:
<Papa> Chotu, neeche aao. Pocha lekar :angry:
""")

chat("hi_dadi_mic", "Dadi", "D", "gma", "Dadi ne phone se bolkar search kiya 😂 | Family WhatsApp Chat", """
< Beta, phone se bolkar kaise dhoondte hain?
> Mic dabao aur bolo
< Dabaya. Bola "Ramesh ko phone lagao"
> Phir?
< Ab gaana chal raha hai :sweat:
> Dadi, band kar do
< Nahi, accha hai :love:
""")

chat("hi_mummy_coupon", "Mummy", "M", "mom", "Mummy ne 100 bachane ke liye 900 kharch kiye 😂 | Family Chat", """
< Beta, app pe 100 rupaye off mil raha tha
> Achha
< Maine 900 ka saaman le liya
> Kya liya?
< Pata nahi. 100 bachane the :smile:
""")

chat("hi_biwi_gym", "Biwi", "B", "wife", "Pati: «Kal se gym jaunga» 😂 | Husband Wife WhatsApp Chat", """
> Kal se gym jaunga :love:
< Tumhari 3 gym ki membership already hain
> Wo purani hain
< Teeno is mahine ki hain :eyes:
""")

chat("hi_papa_share", "Papa", "P", "dad", "Papa ne share kharide 😳 | Family WhatsApp Chat", """
< Beta, maine share kharide
> Kaunse?
< Jo TV pe ek uncle ne bataye
> Kitna faayda hua?
< 10%
> Wah papa! :love:
< Neeche gaye :sweat:
""")

chat("hi_saas_saree", "Mummy ji", "M", "saas", "Saas: «Shaadi mein kaunsi saree?» 😂 | Family WhatsApp Chat", """
< Bahu, shaadi mein kaunsi saree pehnogi?
> Laal wali, mummy ji
< Laal main pehnungi
> Toh main hari pehen leti hoon
< Hari tumhari nanad pehnegi
> Toh main?
< Tum photo kheenchna :smile:
""")

chat("hi_mummy_settle", "Mummy", "M", "mom", "Mummy: «Beta, kab settle hoge?» 😳 | Family WhatsApp Chat", """
< Beta, kab settle hoge?
> Mummy, job hai, flat hai, car hai
< Shaadi?
> …
< Toh settle kahan hue? :eyes:
""")

chat("hi_chachu_party", "Chachu", "C", "dad", "Chachu: «Party kab de raha hai?» 😂 | Family WhatsApp Chat", """
< Beta, party kab de raha hai?
> Kis baat ki chachu?
< Job lagi hai na
> 3 mahine pehle lagi thi
< Tab bhi nahi di :angry:
> Chachu, ab job chali gayi :sweat:
< Toh ab do party. Ek lagne ki, ek jaane ki :smile:
""")

chat("hi_mummy_class", "Mummy", "M", "mom", "Online class mein beta so gaya 😂 | Family WhatsApp Chat", """
< Beta, class chal rahi hai?
> Haan mummy
< Camera band kyun hai?
> Network weak hai
< Teacher ka call aaya tha
< Bol rahi thi tum chat mein "present" likh ke so gaye :eyes:
""")

chat("hi_biwi_kuchnahi", "Biwi", "B", "wife", "Biwi: «Birthday pe kuch nahi chahiye» 😳 | Husband Wife Chat", """
> Birthday pe kya chahiye? :love:
< Kuch nahi
> Pakka?
< Haan
> Theek hai :smile:
< "Kuch nahi" ka matlab KUCH NAHI nahi hota :angry:
""")

chat("hi_papa_netflix", "Papa", "P", "dad", "Papa: «Continue watching mein kya hai?» 😳 | Family Chat", """
< Beta, Netflix pe movie dekhni hai
> Kaunsi papa?
< Jo tumne kal raat dekhi. "Continue watching" mein hai
> Papa, wo mat dekhna :sweat:
< Kyun?
> Bahut darawni hai
< Tum raat 3 baje tak darr ke dekh rahe the? :eyes:
""")

chat("hi_dadi_send", "Dadi", "D", "gma", "Dadi har shabd alag bhejti hai 😂 | Family WhatsApp Chat", """
< Beta
< Kya
< Haal
< Hai
> Dadi, ek line mein likho na :smile:
< Likhna aata hai
< Har shabd ke baad "send" dab jaata hai :sweat:
""")

chat("hi_group_dadi_selfie", "Sharma Parivar", "S", "group", "Dadi ne filter wali selfie bheji 😂 | Family Group Chat", """
<Dadi> [deleted]
<Bua> Mummy ne kya delete kiya?
<Dadi> Kuch nahi
<Chotu> Dadi ne filter wali selfie bheji thi :smile:
<Dadi> Chotu!! :angry:
<Papa> Mummy, bahut sundar lag rahi thi :love:
<Dadi> Sach? Phir bhejti hoon :love:
""")

chat("hi_mummy_iphone", "Mummy", "M", "mom", "Mummy ne «iPhone jeeta» 😳 | Family WhatsApp Chat", """
< Beta, laptop pe likha aaya "Aapne iPhone jeeta"
> Mummy, kuch click mat karna!
< Maine address bhi daal diya :smile:
> Mummy!!
< Card number nahi daala. Wo tumhare Papa ke paas hai :smile:
> Shukr hai :sweat:
""")

chat("hi_biwi_maayka_aaye", "Biwi", "B", "wife", "Biwi: «Mummy bas 2 din ke liye aa rahi hain» 😂 | Family Chat", """
< Mummy kal aa rahi hain :love:
> Kitne din ke liye?
< Bas 2 din
> Achha :smile:
< Saath mein papa, bhai, bhabhi aur unke bacche bhi
> 2 din?
< Haan. Har ek ke 2 din :smile:
""")

chat("hi_papa_cylinder", "Papa", "P", "dad", "Cylinder khatam, khana beta banayega 😂 | Family WhatsApp Chat", """
< Gas cylinder khatam
> Book kar do
< Kiya. 3 din lagenge
> Toh khana?
< Tumhari mummy ne bola aaj tum banaoge :smile:
> Papa, mujhe sirf noodles banane aate hain
< Wahi chalenge :sweat:
""")

chat("hi_saas_nail", "Mummy ji", "M", "saas", "Saas aur nail art 😂 | Family WhatsApp Chat", """
< Bahu, ye nail art kya hota hai?
> Naakhun pe design, mummy ji
< Mere bhi karo
> Kaunsa design?
< Jisme mere bete ka naam ho :love:
> Mummy ji, wo mere naakhun pe pehle se hai :smile:
""")

chat("hi_bhai_dance", "Bhaiya", "B", "bro", "Bhaiya ki shaadi mein dance 😂 | Family WhatsApp Chat", """
> Bhaiya, teri shaadi mein main dance karunga
< Kis ke saath?
> Surprise hai :smile:
< Bata de
> Dadi ke saath :love:
< Dadi maan gayi?
> Idea Dadi ka hi hai :smile:
""")

chat("hi_papa_doodh", "Papa", "P", "dad", "Doodh wala nahi aaya 😳 | Family WhatsApp Chat", """
< Doodh wala aaj nahi aaya
> Toh?
< Tumhari mummy bol rahi hai chai ke bina subah nahi hogi
> Main le aata hoon
< Dukaan 7 baje khulti hai
> Toh?
< Sharma ji se maang lo. Unke ghar doodh wala aaya hai :smile:
""")

chat("hi_nani_fridge", "Nani", "N", "gma", "Nani ka phone fridge mein mila 😂 | Family WhatsApp Chat", """
< Beta, phone baj raha hai par dikhta nahi
> Nani, mera message kaise padh rahi ho?
< Tablet pe :smile:
> Main phone pe call karta hoon
< Mil gaya! Fridge mein tha :love:
> Fridge mein??
< Paneer ke saath rakh diya tha :sweat:
""")

chat("hi_mummy_haircut", "Mummy", "M", "mom", "Naya haircut dekh ke Mummy ka reaction 😂 | Family WhatsApp Chat", """
> Mummy, haircut karwaya :love:
< Photo bhejo
> [sticker:laugh]
< Kitne diye?
> 500
< Paise wapas lo :angry:
""")

chat("hi_group_shaadikab", "Sharma Parivar", "S", "group", "Poora family group: «Shaadi kab?» 😳 | Family Group Chat", """
<Bua> Beta, shaadi kab?
<Mamaji> Haan, kab?
<Dadi> Main dekhna chahti hoon :pray:
> Pehle job pakki ho jaaye
<Papa> Job pakki hai
> Pehle ghar le lun
<Mummy> Ghar hai
> …Pehle Didi ki karo
<Didi> Meri 3 saal pehle ho gayi :angry:
""")

chat("hi_papa_nimbu", "Papa", "P", "dad", "Papa aur WhatsApp ka gyaan 😂 | Family WhatsApp Chat", """
< Beta, ye sach hai? "Nimbu paani se phone charge hota hai"
> Nahi papa
< Maine try kiya
> Papa!!
< Phone band ho gaya :sweat:
> Nimbu se?
< Nahi, paani se :sweat:
""")

chat("hi_saas_serial", "Mummy ji", "M", "saas", "Saas ne serial dekh ke bahu se poocha 😳 | Family WhatsApp Chat", """
< Bahu, serial mein bahu ne saas ko ghar se nikaal diya :angry:
> Serial hai mummy ji :smile:
< Tum aisa nahi karogi na?
> Nahi mummy ji :love:
< Pakka?
> Pakka. Main serial hi band kar deti hoon :smile:
""")

chat("hi_mummy_paper", "Mummy", "M", "mom", "«Mummy, exam bahut accha gaya» 😂 | Family WhatsApp Chat", """
> Mummy, exam accha gaya :love:
< Kitne sawaal kiye?
> Saare
< Sach?
> Haan. Saare padhe :smile:
< Aur likhe?
> Kuch :sweat:
""")

chat("hi_biwi_meeting", "Biwi", "B", "wife", "«Office mein meeting hai» 😳 | Husband Wife WhatsApp Chat", """
< Kahan ho?
> Office mein meeting
< Peeche "bhaiya ek cutting aur" kaun bol raha hai? :eyes:
> Meeting chai pe hai :sweat:
< Meri bhi le aana :smile:
""")

chat("hi_didi_photo", "Didi", "D", "sis", "Behen ne soti hui photo post kar di 😂 | Family WhatsApp Chat", """
< Meri photo kyun post ki?
> Cute thi :smile:
< Main so rahi thi!!
> Isliye cute thi :rofl:
< Delete kar
> 500 likes aa gaye didi :love:
< …Rehne de :smile:
""")

chat("hi_papa_youtube", "Papa", "P", "dad", "Papa ne YouTube se paneer banaya 😂 | Family WhatsApp Chat", """
< Beta, YouTube se khana bana raha hoon
> Kya?
< "5 minute mein paneer"
> Kitna time hua?
< 2 ghante :sweat:
> Kyun?
< Paneer ghar pe nahi tha. Doodh se bana raha hoon :sweat:
""")

chat("hi_mummy_goa", "Mummy", "M", "mom", "Goa ki 50 photo… beta ek mein bhi nahi 😂 | Family WhatsApp Chat", """
< Beta, Goa ki photo bhejo
> 50 bhej di :love:
< Tum kisi mein nahi ho
> Selfie stick nahi tha
< Toh Goa gaye kyun the? :angry:
""")

chat("hi_group_aloo", "Sharma Parivar", "S", "group", "Bua ka WhatsApp video «sach hai» 😂 | Family Group Chat", """
<Bua> Ye video dekho. Sach hai :eyes:
<Papa> Kya hai?
<Bua> Chaand pe aaloo uga
<Chotu> Bua, ye AI hai :smile:
<Bua> AI kaun hai? Uska number do :angry:
""")

chat("hi_saas_parlour", "Mummy ji", "M", "saas", "Saas aur bahu parlour chale 😂 | Family WhatsApp Chat", """
< Bahu, parlour chalogi?
> Haan mummy ji :love:
< Mere bete ko mat batana
> Kyun?
< Uske card se chal rahe hain :smile:
""")

chat("hi_mummy_chitthi", "Mummy", "M", "mom", "Mummy ne tiffin mein chitthi rakhi ❤️ | Family WhatsApp Chat", """
> Mummy, tiffin mein chitthi thi
< Haan :heart:
> "Achhe se padhna, I love you"
< Haan :heart:
> Dost padh ke hans rahe the :sweat:
< Kal unke liye bhi likh dungi :smile:
""")

chat("hi_papa_kabadi", "Papa", "P", "dad", "Purana phone kabadi wale ko 200 mein 😳 | Family WhatsApp Chat", """
< Beta, naye phone mein WhatsApp kaise aayega?
> Purane phone se backup lo
< Purana phone tumhari mummy ne bech diya
> Kab?
< Aaj. Kabadi wale ko. 200 mein :sweat:
""")

chat("hi_dadi_match", "Dadi", "D", "gma", "Dadi ki pooja aur India ka match 😂 | Family WhatsApp Chat", """
< Beta, India ka score?
> 250 dadi
< Kitne out?
> 3
< Main pooja karti hoon, ab koi out nahi hoga :pray:
> Dadi, pooja shuru hote hi 2 out :sweat:
< Phir main TV ke saamne baithti hoon :angry:
""")

# к праздникам — ставятся в очередь на свой день (см. SEASON внизу)
chat("hi_xmas_dadi", "Dadi", "D", "gma", "Dadi: «Santa mujhe gift kyun nahi deta?» 🎄 | Family WhatsApp Chat", """
< Beta, ye Santa kaun hai?
> Christmas pe gift deta hai dadi :tree:
< Mujhe kyun nahi diya?
> …
< Main 75 saal se acchi hoon :angry:
> Kal subah takiye ke neeche dekhna :love:
""")

chat("hi_ny_resolution", "Sharma Parivar", "S", "group", "Naye saal ka resolution 😂 | Family Group Chat", """
<Papa> Naye saal ka resolution?
<Bhaiya> Gym
<Didi> Diet
<Chotu> Kam phone
<Mummy> Sab likh ke rakhna :smile:
<Papa> Aur tumhara?
<Mummy> 15 January ko sabko yaad dilana :rofl:
""")

chat("hi_ny_mummy", "Mummy", "M", "mom", "Mummy: «12 baje video call karna» 😂 | Family WhatsApp Chat", """
< Beta, 12 baje kahan ho?
> Dost ke ghar party
< Video call karo. 12 baje
> Mummy, sab dekhenge
< Maa ko Happy New Year bolne mein sharam? :angry:
> Theek hai :love:
< Aur dost ko bolna, uski mummy bhi line pe hain :smile:
""")

chat("hi_ny_papa", "Papa", "P", "dad", "Papa: «Naya saal hai, naya bill nahi» 😂 | Family WhatsApp Chat", """
< Happy New Year beta :pray:
> Happy New Year papa :love:
< Naye saal mein kya naya?
> Naya phone? :smile:
< Naya saal hai, naya bill nahi :sweat:
""")

chat("hi_lohri", "Sharma Parivar", "S", "group", "Lohri pe Chotu ka plan 😂 | Family Group Chat", """
<Bua> Lohri pe sab aa rahe ho? :love:
<Papa> Haan
<Chotu> Rewri aur moongfali hogi?
<Bua> Haan
<Chotu> Main sabse pehle :smile:
<Mummy> Chotu, aag se door rehna :angry:
<Chotu> Moongfali aag ke paas hi rehti hai :sweat:
""")

chat("hi_patang", "Papa", "P", "dad", "Papa ka patang plan 😂 | Family WhatsApp Chat", """
< Kal patang udayenge :love:
> Haan papa!
< Manjha le aana
> Kitna?
< 5 reel
> Itna kyun?
< Sharma ji ki patang kaatni hai. Pichle saal unhone meri 12 kaati thi :angry:
""")

chat("hi_republic_speech", "Papa", "P", "dad", "26 January ki speech 😂 | Family WhatsApp Chat", """
< Beta, school mein 26 January ki speech yaad ki?
> Aadhi papa
< Baaki?
> Wahan dekh ke bol dunga :smile:
< Phone le jaoge? :eyes:
> Nahi. Aapki likhi parchi :love:
""")


# ───────── партия 4 (08.12.2026): 45 обычных + 2 к праздникам ─────────

chat("hi_mummy_biscuit", "Mummy", "M", "mom", "Mehmaan aaye… biscuit gaayab 😂 | Family WhatsApp Chat", """
< Mehmaan aa rahe hain. Plate wale biscuit mat khana
> Kaunse?
< Jo plate mein rakhe hain
< Plate khaali kyun hai? :angry:
> Mehmaan ne kha liye :sweat:
< Mehmaan abhi gate pe hain :eyes:
""")

chat("hi_papa_parking", "Papa", "P", "dad", "Papa ko car nahi mil rahi 😂 | Family WhatsApp Chat", """
< Beta, car kahan park ki thi?
> Mall ke basement mein
< Kaunsa floor?
> Yaad nahi
< 1 ghante se dhoondh raha hoon :angry:
> Papa, aap kaunse mall mein ho?
< …Dusre wale mein :sweat:
""")

chat("hi_saas_list", "Mummy ji", "M", "saas", "Saas: «Bazaar se bas 2 cheez laana» 😂 | Family WhatsApp Chat", """
< Bahu, bazaar ja rahi ho?
> Haan mummy ji
< Bas 2 cheez laana
> Batayiye
< [voice 3:40]
> Mummy ji, 2 cheez ke liye 3 minute? :sweat:
< Ek cheez ki 30 baatein hain :smile:
""")

chat("hi_mummy_pattern", "Mummy", "M", "mom", "Mummy phone ka pattern bhool gayi 😂 | Family WhatsApp Chat", """
< Beta, phone ka pattern bhool gayi
> Kya pattern tha mummy?
< "M" banaya tha. Mummy ka M
> Toh?
< Ulta pakad ke "W" bana rahi thi :sweat:
""")

chat("hi_group_bathroom", "Sharma Parivar", "S", "group", "Bathroom mein 45 minute ka concert 😂 | Family Group Chat", """
<Didi> Bathroom mein kaun hai? :angry:
<Bhaiya> Main
<Didi> 45 minute se?
<Bhaiya> Gaana ga raha tha :smile:
<Mummy> Geyser ka bill tum bharoge :angry:
<Papa> Aur concert ka ticket bhi :smile:
""")

chat("hi_papa_bday", "Papa", "P", "dad", "Papa ko beta ka birthday yaad hai? 😳 | Family WhatsApp Chat", """
< Beta, aaj kya hai?
> Mera birthday papa :love:
< Pata hai. Check kar raha tha tumhe yaad hai ya nahi :smile:
< Happy birthday beta :cake:
> Papa, mummy ne yaad dilaya na? :eyes:
< Haan :sweat:
""")

chat("hi_dadi_album", "Dadi", "D", "gma", "Dadi ki shaadi ki photo… Dada ji kahan? 😂 | Family Chat", """
< Beta, ye meri shaadi ki photo hai :love:
> Wah dadi! Dada ji kahan hain?
< Wo photo kheench rahe the :smile:
> Ek bhi photo mein nahi?
< Camera unhe chalana aata tha, mujhe nahi :sweat:
""")

chat("hi_mummy_licence", "Mummy", "M", "mom", "Driving test pass… kitni baar mein? 😂 | Family WhatsApp Chat", """
> Mummy, driving test pass ho gaya :love:
< Sach?? :love:
> Haan
< Kitni baar mein?
> Teesri baar :sweat:
< Papa 5 baar mein hue the. Tum unse acche ho :smile:
""")

chat("hi_biwi_ac", "Biwi", "B", "wife", "AC 18 pe… biwi kambal mein 🥶 | Husband Wife WhatsApp Chat", """
< AC ka remote kahan hai?
> Mere paas
< 18 pe kyun kiya?
> Garmi hai
< Main kambal mein bhi kaanp rahi hoon :angry:
> Theek hai, 19 kar deta hoon :smile:
""")

chat("hi_papa_dp", "Papa", "P", "dad", "Papa ne meme ko DP bana diya 😂 | Family WhatsApp Chat", """
< Beta, meri DP pe sab hans kyun rahe hain?
> Papa, kaunsi lagayi?
< Jo tumne bheji thi, "cool" wali
> Papa, wo meme tha :sweat:
< Bua ne likha "Bhaiya bahut cute" :love:
> Rehne do papa :smile:
""")

chat("hi_mummy_remote", "Mummy", "M", "mom", "TV ka remote kahan gaya? 😂 | Family WhatsApp Chat", """
< Remote kahan hai?
> Sofa pe dekho
< Nahi hai
> Takiye ke neeche?
< Nahi
< …Mil gaya. Tumhare papa jeb mein leke office chale gaye :angry:
""")

chat("hi_didi_lehenga", "Didi", "D", "sis", "Didi ka 1.5 lakh ka lehenga 😳 | Family WhatsApp Chat", """
< Lehenga ka price dekh :love:
> Kitna?
< 1.5 lakh
> Didi!!
< Ek hi baar pehnungi :love:
> 1.5 lakh mein ek baar?
< Haan. Par photo mein hamesha :smile:
""")

chat("hi_chachi_pinky", "Chachi", "C", "aunt", "Chachi: «Pinky ke 98% aaye» 😂 | Family WhatsApp Chat", """
< Beta, Pinky ke 98% aaye :smile:
> Badhai chachi
< Tumhare?
> 82
< Koi baat nahi beta
< Pinky tuition leti hai, tum bhi le lo :smile:
> Chachi, Pinky ko tuition main hi padhata hoon :smile:
""")

chat("hi_papa_iloveyou", "Papa", "P", "dad", "Papa ne Mummy ko «I love you» bheja 😂 | Family WhatsApp Chat", """
< Beta, angrezi mein "I love you" kaise likhte hain?
> Papa, aise hi: I love you
< Bhej diya tumhari mummy ko :love:
> Kya jawab aaya?
< "Kitne paise chahiye?" :sweat:
""")

chat("hi_mummy_wifiname", "Mummy", "M", "mom", "Padosi ke wifi ka naam «Sharma ji ka beta» 😂 | Family Chat", """
< Beta, padosi ke wifi ka naam "Sharma ji ka beta" hai
> Achha
< Humara bhi kuch rakho
> Kya rakhun?
< "Sharma ji ke bete se behtar" :smile:
""")

chat("hi_biwi_biryani", "Biwi", "B", "wife", "Biwi ne YouTube se biryani banayi 😂 | Husband Wife WhatsApp Chat", """
< Aaj YouTube se biryani banayi :love:
> Wah! Kaisi bani?
< Video wale ki acchi bani thi
> Aur tumhari?
< Order kar do :sweat:
""")

chat("hi_group_maths", "Sharma Parivar", "S", "group", "2+2×2 kitna hota hai? Poora ghar confuse 😂 | Family Group Chat", """
<Chotu> 2+2×2 kitna hota hai?
<Papa> 8
<Mummy> 6
<Dadi> 4
<Bhaiya> 6
<Chotu> Teacher ne bola tha ghar walon se poochna. Ab kya likhun? :sweat:
<Didi> Kal school mat jaana :smile:
""")

chat("hi_mummy_lastseen", "Mummy", "M", "mom", "Mummy: «Raat ko kitne baje soye?» 😳 | Family WhatsApp Chat", """
< Beta, raat ko kitne baje soye?
> 11 baje mummy
< Last seen 3:40 tha
> Wo phone khud jaag raha tha :sweat:
< Kal se phone mere kamre mein soyega :angry:
""")

chat("hi_saas_golgappe", "Mummy ji", "M", "saas", "Saas: «Diet ghar pe, golgappe bahar» 😂 | Family WhatsApp Chat", """
< Bahu, golgappe khaane chalein?
> Mummy ji, aapki diet?
< Diet ghar pe hai, golgappe bahar :smile:
> Papa ji ko batayein?
< Unhe bhi le chalte hain. Wo bhi diet pe hain :rofl:
""")

chat("hi_papa_newcar", "Papa", "P", "dad", "Papa ne Sharma ji jaisi car le li 😂 | Family WhatsApp Chat", """
< Beta, nayi car le li :love:
> Wah papa! Kaunsi?
< Wahi jo Sharma ji ki hai
> Wahi kyun?
< Ab wo "meri car" bol ke dikhawa nahi kar payega :smile:
""")

chat("hi_nani_kheer", "Nani", "N", "gma", "Nani ki kheer ki recipe 😂 | Family WhatsApp Chat", """
> Nani, kheer ki recipe batao
< Doodh, chawal, cheeni
> Kitna kitna?
< Andaaze se :smile:
> Andaaza kitna?
< Jitna pyaar ho, utna :heart:
> Nani, gram mein batao na :sweat:
""")

chat("hi_bhai_scratch", "Bhaiya", "B", "bro", "Bhaiya ki bike pe scratch 😳 | Family WhatsApp Chat", """
< Meri bike pe scratch kisne kiya?
> Pata nahi bhaiya
< CCTV mein tu dikh raha hai :eyes:
> Wo… bike ne mujhe giraya :sweat:
< Bike ne?? :angry:
""")

chat("hi_mummy_kittyphoto", "Mummy", "M", "mom", "Mummy ki kitty party aur ghar ki photo 😂 | Family WhatsApp Chat", """
< Aaj ghar pe kitty party hai
> Toh?
< Ghar saaf rakhna. Photo khichegi
> Kiski?
< Ghar ki. Tum frame se bahar rehna :smile:
""")

chat("hi_biwi_cart", "Biwi", "B", "wife", "Biwi: «Cart mein bas 2 cheez hain» 😳 | Husband Wife WhatsApp Chat", """
< Cart mein bas 2 cheez daali hain
> Theek hai, order kar do
< Total dekho
> 48,000??
< Do hi cheez hain. Fridge aur washing machine :smile:
""")

chat("hi_papa_retire", "Papa", "P", "dad", "Papa retire hue… 47 kaam mile 😂 | Family WhatsApp Chat", """
< Beta, retire hone ke baad kya karun?
> Aaram papa :love:
< 3 din se aaram kar raha hoon
> Toh?
< Tumhari mummy ne kaam ki list di. 47 kaam :sweat:
""")

chat("hi_dadi_insta", "Dadi", "D", "gma", "Dadi ko Instagram pe aana hai 😂 | Family WhatsApp Chat", """
< Beta, Instagram pe meri ID banao
> Kyun dadi?
< Pinky ki dadi ki ID hai. 5000 followers
> Wo kya post karti hain?
< Achaar banana
> Aur aap?
< Main unse accha achaar banati hoon :angry:
""")

chat("hi_mummy_bhabhi", "Mummy", "M", "mom", "Mummy ka message galat group mein ❤️ | Family WhatsApp Chat", """
< [deleted]
> Mummy, kya delete kiya?
< Galti se kitty wala message chala gaya
> Kya likha tha?
< "Meri bahu bahut acchi hai" :smile:
> Mummy, ye family group tha. Bhabhi ne padh liya :love:
< Accha hua :smile:
""")

chat("hi_papa_atm", "Papa", "P", "dad", "ATM ne Papa ka card kha liya 😳 | Family WhatsApp Chat", """
< Beta, ATM ne card kha liya
> PIN galat daala?
< Teen baar
> Kaunsa daala?
< Tumhari mummy ka birthday
> PIN toh aapka birthday hai :sweat:
< Unhe mat batana :sweat:
""")

chat("hi_saas_rajma", "Mummy ji", "M", "saas", "Saas vs Bahu: rajma competition 😂 | Family WhatsApp Chat", """
< Bahu, aaj tum aur main dono rajma banayenge
> Kyun mummy ji?
< Dekhte hain beta kiska pasand karta hai :smile:
< …
< Beta ne bola dono "theek" hain :angry:
> Mummy ji, ab hum dono usse ek hafte khichdi khilayenge :rofl:
""")

chat("hi_group_chhutti", "Sharma Parivar", "S", "group", "Chhuttiyon mein kahan chalein? 😂 | Family Group Chat", """
<Papa> Is baar chhuttiyon mein kahan chalein?
<Mummy> Nani ke ghar
<Didi> Manali
<Bhaiya> Goa
<Chotu> Ghar pe. Wifi ke saath :smile:
<Papa> Chotu ka plan sabse sasta hai :love:
""")

chat("hi_mummy_cooker", "Mummy", "M", "mom", "Cooker ki siti gin lena… 😂 | Family WhatsApp Chat", """
< Beta, cooker ki siti gin lena
> Kitni?
< 3
> Ok
< Kitni hui?
> Pata nahi, headphone laga tha :sweat:
< Daal ab chhat pe hai :angry:
""")

chat("hi_bhai_kdrama", "Bhaiya", "B", "bro", "Papa ne Bhaiya ka Netflix dekh liya 😂 | Family WhatsApp Chat", """
< Netflix ka password kisne badla?
> Maine. Papa tumhara account use kar rahe the
> Unhone "Continue watching" dekh liya :eyes:
< Kya dekha?
> Tumhara K-drama :smile:
< Papa ko mat batana. Ab wo mere saath dekhte hain :love:
""")

chat("hi_papa_sale", "Papa", "P", "dad", "Mall mein Mummy kho gayi 😂 | Family WhatsApp Chat", """
< Beta, mall mein tumhari mummy kho gayi
> Phone karo
< Kiya. Busy hai
> Last kahan dekha?
< "Sale 70% off" ke paas :sweat:
> Wahi milengi :smile:
""")

chat("hi_mummy_sweater", "Mummy", "M", "mom", "Mummy: «Sweater pehna?» 😂 | Family WhatsApp Chat", """
< Beta, sweater pehna?
> Mummy, Mumbai mein 30 degree hai
< Phir bhi
> Mummy!!
< Hawa lag jaayegi :angry:
""")

chat("hi_biwi_photo", "Biwi", "B", "wife", "Biwi: «Meri photo kheencho» 😂 | Husband Wife WhatsApp Chat", """
< Meri photo kheencho
> Kheench di
< Ye kaisi hai?
> Sundar :love:
< 50 aur kheencho. Ek bhi acchi nahi :angry:
""")

chat("hi_papa_tamatar", "Papa", "P", "dad", "Papa ka 2000 ka tamatar 😂 | Family WhatsApp Chat", """
< Beta, tamatar ka paudha lagaya tha :love:
> Wah papa!
< 3 mahine mein 2 tamatar aaye
> Kitna kharcha hua?
< 4000 :sweat:
> 2000 ka ek tamatar?
< Ghar ka hai. Sabse mehenga, sabse meetha :love:
""")

chat("hi_mummy_mol", "Mummy", "M", "mom", "Mummy ne sabziwale se 10 rupaye bachaye 😂 | Family WhatsApp Chat", """
< Sabziwale se 10 rupaye kam karwaye :love:
> Wah mummy
< Auto se gayi thi
> Auto kitne ka?
< 100 :smile:
""")

chat("hi_saas_awaaz", "Mummy ji", "M", "saas", "Saas bagal ke kamre se call karti hai 😂 | Family WhatsApp Chat", """
< [call]
< Bahu, phone uthao
> Mummy ji, main kitchen mein hoon. Aap bagal ke kamre mein
< Pata hai
< Awaaz dene se gala dukhta hai :smile:
""")

chat("hi_group_surprise", "Sharma Parivar", "S", "group", "Papa ka surprise birthday plan 😂 | Family Group Chat", """
<Mummy> Kal Papa ka birthday. Surprise :cake:
<Didi> Main cake laungi
<Bhaiya> Main balloon
<Chotu> Main papa ko bata dunga :smile:
<Mummy> Chotu!! :angry:
<Papa> Main bhi isi group mein hoon :rofl:
""")

chat("hi_mummy_icecream", "Mummy", "M", "mom", "«Mummy, ice cream kha lun?» 😂 | Family WhatsApp Chat", """
> Mummy, ice cream kha lun?
< Thand hai
> Kamre mein heater hai :smile:
< Toh heater ke saamne kha lo :smile:
""")

chat("hi_bhabhi_maggi", "Bhabhi", "B", "wife", "Bhabhi: «Aaj khana devar ji banayenge» 😂 | Family WhatsApp Chat", """
< Devar ji, aaj khana aap banaoge :smile:
> Kyun bhabhi?
< Aapke bhaiya bol rahe the aap bahut accha banate ho
> Maine kab banaya?
< Pichle saal noodles. Wo ab tak tareef karte hain :rofl:
""")

chat("hi_mummy_coaching", "Mummy", "M", "mom", "Coaching ki fees aur Physics ke 3 number 😂 | Family Chat", """
> Mummy, coaching ki fees chahiye
< Kitni?
> 15,000
< Pichle mahine kya padha?
> Physics
< Physics mein 3 number aaye :eyes:
> Isliye aur coaching chahiye :sweat:
""")

chat("hi_biwi_movie", "Biwi", "B", "wife", "Biwi: «Tum hi movie chuno» 😂 | Husband Wife WhatsApp Chat", """
< Movie chalein? :love:
> Haan! Action?
< Romantic
> Comedy?
< Romantic
> Tum hi chun lo :smile:
< Maine pehle hi book kar di. Romantic :smile:
""")

chat("hi_nani_khurrate", "Nani", "N", "gma", "Nani: «TV ki awaaz kam karo» 😂 | Family WhatsApp Chat", """
< Beta, TV ki awaaz kam karo
> Nani, TV toh band hai
< Toh ye awaaz kiski hai?
> Nana ji khurrate le rahe hain :smile:
""")

chat("hi_papa_dietcoke", "Papa", "P", "dad", "Papa ka diet coke aur 2 samose 😂 | Family WhatsApp Chat", """
< Doctor ne meetha band kiya
> Achha hai papa
< Isliye diet coke li
> Achha
< Aur saath mein 2 samose :smile:
> Papa!!
< Diet coke se balance ho gaya :smile:
""")

chat("hi_valentine_papa", "Papa", "P", "dad", "Papa ka Valentine's Day gift 😂 | Family WhatsApp Chat", """
< Beta, aaj Valentine's Day hai?
> Haan papa
< Tumhari mummy ko kya doon?
> Phool :love:
< Pichli baar diye the. Boli "itne mein sabzi aa jaati" :sweat:
> Toh sabzi de do :smile:
< Gobhi le jaata hoon. Phool jaisi hai :love:
""")

chat("hi_womensday", "Sharma Parivar", "S", "group", "Women's Day pe Mummy ko shak ho gaya 😂 | Family Group Chat", """
<Papa> Aaj Women's Day hai. Aaj Mummy aaram karengi :love:
<Bhaiya> Haan!
<Didi> Khana main banaungi
<Chotu> Bartan main
<Mummy> Itna pyaar? Kya toda hai? :eyes:
<Chotu> Kuch nahi… bas TV ka remote :sweat:
""")


# ───────── партия 5 (08.12.2026): 45 переписок (февраль–март — в т. ч. бордовые экзамены) ─────────

chat("hi_board_badaam", "Mummy", "M", "mom", "Board exam aur Mummy ke badaam 😂 | Family WhatsApp Chat", """
< Beta, badaam kha liye?
> Haan mummy, 10
< 10 aur kha lo. Board exam hai
> Mummy, badaam se marks nahi aate
< Sharma ji ke bete ne roz 30 khaye. 95 aaye :smile:
> Mummy, wo 3 tuition bhi jaata tha :sweat:
""")

chat("hi_board_phone", "Papa", "P", "dad", "Papa: «Board tak phone mere paas» 😳 | Family WhatsApp Chat", """
< Board exam tak phone mere paas rahega
> Papa, notes phone mein hain
< Kaunse notes?
> PDF
< Print kara deta hoon :smile:
> 400 page hain
< …Phone mere paas hi rahega :smile:
""")

chat("hi_board_dahi", "Dadi", "D", "gma", "Dadi ka exam wala dahi-cheeni 😂 | Family WhatsApp Chat", """
< Beta, exam se pehle dahi-cheeni khana :pray:
> Haan dadi
< Aur nimbu-mirchi bag mein
> Dadi, bag check hota hai
< Toh jeb mein :smile:
""")

chat("hi_board_result", "Mummy", "M", "mom", "Result se pehle Nani ke ghar bhaagne ka plan 😂 | Family Chat", """
> Mummy, result kal aayega :sweat:
< Toh?
> Kal main Nani ke ghar ja raha hoon
< Nani ne bola hai result ke baad hi aana :smile:
""")

chat("hi_group_allthebest", "Sharma Parivar", "S", "group", "Board exam se pehle family group ki duayein 😂 | Family Group Chat", """
<Bua> Chotu ko board ke liye all the best :pray:
<Mamaji> All the best
<Dadi> Dahi-cheeni kha ke jaana
<Papa> Phone band karke padho
<Chotu> Sabko thank you! Ab phone band :smile:
<Mummy> Ye message padhai ke time pe likha? :angry:
""")

chat("hi_saas_bandar", "Mummy ji", "M", "saas", "Achaar dhoop mein… aur bandar aa gaya 😂 | Family WhatsApp Chat", """
< Bahu, achaar dhoop mein rakha?
> Haan mummy ji
< Barni ka dhakkan?
> Khula hai, dhoop lagne ke liye
< Bandar le gaya :angry:
> Poori barni?
< Haan. Chhat pe baith ke kha raha hai :sweat:
""")

chat("hi_papa_data", "Papa", "P", "dad", "Papa ka 2GB data subah 10 baje khatam 😂 | Family WhatsApp Chat", """
< Beta, data khatam ho gaya
> Papa, roz 2GB milta hai
< Subah 10 baje khatam
> Kya dekha?
< Bas Good Morning wale videos :sweat:
""")

chat("hi_mummy_canteen", "Mummy", "M", "mom", "Mummy canteen pahunch gayi 😳 | Family WhatsApp Chat", """
> Mummy, kal tiffin mat bhejna. Canteen mein kha lunga
< Kyun?
> Bas aise hi
< Canteen wala tumhari photo dikha ke "regular customer" bol raha tha :eyes:
> Mummy, aap canteen gayi?? :sweat:
""")

chat("hi_biwi_sunday", "Biwi", "B", "wife", "Biwi: «Aaj safai tum karoge» 😂 | Husband Wife WhatsApp Chat", """
< Aaj ghar ki safai tum karoge :smile:
> Kyun?
< Aaj Sunday hai
> Toh?
< Tumne bola tha "Sunday ko sab main karunga" :smile:
> Kab bola?
< Shaadi se pehle :rofl:
""")

chat("hi_dadi_suno", "Dadi", "D", "gma", "Dadi ko sunai nahi deta… ya deta hai? 😂 | Family WhatsApp Chat", """
< Beta, kya bola?
> Dadi, khana khaya?
< Kaun aaya?
> KHANA KHAYA?
< Haan haan, kal aana :smile:
> …
< Mazaak kar rahi thi. Kha liya :rofl:
""")

chat("hi_papa_scooty", "Papa", "P", "dad", "Beta scooty le gaya, Mummy paidal 😳 | Family WhatsApp Chat", """
< Beta, scooty ki chaabi?
> Mere paas papa
< Scooty bhi?
> Haan, college mein hoon
< Tumhari mummy sabzi lene paidal gayi :angry:
> Sorry papa :sweat:
< Aate hue sabzi tum laoge. 5 kilo :smile:
""")

chat("hi_mummy_gamer", "Mummy", "M", "mom", "Padosi ki beti doctor, beta… gamer 😂 | Family WhatsApp Chat", """
< Padosi ki beti doctor ban gayi
> Achha mummy
< Tum kya ban rahe ho?
> Gamer :smile:
< Ye kya hota hai?
> Game khel ke paise kamata hoon
< Kitne kamaye?
> Abhi tak 0 :sweat:
""")

chat("hi_group_cake", "Sharma Parivar", "S", "group", "Fridge ka cake kisne khaya? 😂 | Family Group Chat", """
<Mummy> Fridge mein jo cake tha wo kahan hai? :angry:
<Didi> Wo cake tha?
<Bhaiya> Wo cake tha??
<Mummy> Haan. Kal Dadi ke liye
<Chotu> Humne socha bacha hua hai :sweat:
<Dadi> Koi baat nahi. Mujhe sugar hai :love:
""")

chat("hi_saas_ghadi", "Mummy ji", "M", "saas", "Saas ki smartwatch: «Aaj chalo» 😂 | Family WhatsApp Chat", """
< Bahu, meri ghadi bol rahi hai "aaj chalo"
> Mummy ji, wo kadam ginti hai
< Kitne chahiye?
> 10,000
< Maine kitne kiye?
> 312 :smile:
< Ghadi ko bolo main kal chalungi :angry:
""")

chat("hi_papa_baal", "Papa", "P", "dad", "Papa ka naya shampoo 😂 | Family WhatsApp Chat", """
< Beta, naye shampoo se baal aayenge?
> Papa, kitne bache hain?
< Gin ke bataun?
> Haan
< 7 :sweat:
""")

chat("hi_mummy_saree", "Mummy", "M", "mom", "Mummy ko saree return karni hai 😳 | Family WhatsApp Chat", """
< Beta, saree return kaise karte hain?
> Kyun mummy?
< Padosan ne wahi le li :angry:
> Toh kya hua?
< Usne mujhse pehle pehen li :angry:
""")

chat("hi_biwi_coffee", "Biwi", "B", "wife", "Biwi: «Mute pe ho, mujhe dikh raha hai» 😂 | Husband Wife Chat", """
< Coffee bana do :love:
> Abhi?
< Haan
> Office ke call pe hoon
< Mute pe ho. Mujhe dikh raha hai :eyes:
""")

chat("hi_mummy_charger", "Mummy", "M", "mom", "Mummy ka charger kisne liya? 😂 | Family WhatsApp Chat", """
< Mera charger kisne liya?
> Maine nahi
< Tumhare kamre mein mila
> …
< Teen charger aur meri kainchi bhi :angry:
""")

chat("hi_papa_weather", "Papa", "P", "dad", "Papa ka weather app 😂 | Family WhatsApp Chat", """
< Beta, chhata le jaana. Baarish hogi
> Papa, dhoop hai
< App pe baarish hai
> Kaunsa app?
< Jo tumne download kiya tha
> Papa, usme London set hai :smile:
""")

chat("hi_dadi_kahani", "Dadi", "D", "gma", "Dadi ki 12 minute ki kahani 😂 | Family WhatsApp Chat", """
> Dadi, kahani sunao
< Ek raja tha
> Phir?
< [voice 12:30]
> Dadi, 12 minute?? :eyes:
< Raja ke 7 bete the. Sabki kahani hai :love:
""")

chat("hi_mummy_screentime", "Mummy", "M", "mom", "Mummy: «Kitne ghante phone chalaya?» 😳 | Family WhatsApp Chat", """
< Kitne ghante phone chalaya?
> 1 ghanta
< Screen time 6 ghante dikha raha hai :eyes:
> Wo… phone akela chal raha tha
< Toh aaj khana bhi phone ko de dena :angry:
""")

chat("hi_saas_cheeni", "Mummy ji", "M", "saas", "Saas: «Chai mein cheeni kam thi» 😂 | Family WhatsApp Chat", """
< Bahu, chai mein cheeni kam thi
> Mummy ji, doctor ne bola kam
< Doctor ko kaun poochta hai
> Aapne hi bola tha doctor ki suno :smile:
< Kab?
> Jab Papa ji ki chai band hui :rofl:
""")

chat("hi_group_card", "Sharma Parivar", "S", "group", "Chachu: «Shaadi mein bulaya nahi!» 😂 | Family Group Chat", """
<Chachu> Pinky ki shaadi mein humein bulaya nahi :angry:
<Papa> Card bheja tha
<Chachu> Mila nahi
<Mummy> WhatsApp pe bhi bheja tha
<Chachu> Wo… dekha tha :sweat:
<Bua> Phir?
<Chachu> Khana kaisa tha? :smile:
""")

chat("hi_papa_sim", "Papa", "P", "dad", "Papa ke phone mein «No SIM» 😂 | Family WhatsApp Chat", """
< Beta, phone mein "No SIM" aa raha hai
> SIM hil gayi hogi
< Kaise nikaalun?
> Side mein chhota chhed hai, suyi se
< Suyi daali. Ab suyi bhi andar :sweat:
""")

chat("hi_mummy_status", "Mummy", "M", "mom", "Mummy ne bachpan ki photo status pe laga di 😳 | Family Chat", """
< Beta, tumhari bachpan ki photo status pe lagayi :love:
> Mummy, kaunsi??
< Nahaane wali :smile:
> MUMMY!!
< 50 logon ne "cute" likha :love:
""")

chat("hi_biwi_daal", "Biwi", "B", "wife", "Biwi: «Tumhari mummy ki daal itni acchi kyun?» 😳 | Family Chat", """
< Tumhari mummy ki daal itni acchi kyun hai?
> Pata nahi
< Recipe poochi?
> Haan
< Kya boli?
> "Pyaar se banti hai" :love:
< Toh meri kaise banti hai? :angry:
> …Tumhari bhi pyaar se :sweat:
""")

chat("hi_papa_tie", "Papa", "P", "dad", "Papa aur tie 😂 | Family WhatsApp Chat", """
< Beta, tie kaise baandhte hain?
> YouTube pe dekho papa
< Dekha. Ab tie gale mein phansi hai :sweat:
> Mummy ko bulao
< Wo hans rahi hain. Video bana rahi hain :sweat:
""")

chat("hi_nani_ladoo", "Nani", "N", "gma", "Nani ke secret ladoo 😂 | Family WhatsApp Chat", """
< Beta, tumhare liye ladoo banaye :love:
> Thank you nani :love:
< Bhaiya ko mat batana
> Kyun?
< Usse bola hai sirf uske liye banaye hain :smile:
""")

chat("hi_group_panipuri", "Sharma Parivar", "S", "group", "Panipuri party 😂 | Family Group Chat", """
<Didi> Aaj panipuri party :love:
<Bhaiya> Kitni?
<Didi> 100
<Chotu> 50 meri :smile:
<Mummy> Aur khana?
<Papa> Panipuri hi khana hai :rofl:
""")

chat("hi_mummy_machhar", "Mummy", "M", "mom", "Mummy ne machhar bhagane ki coil jalayi 😂 | Family WhatsApp Chat", """
< Beta, raat ko machhar aaye?
> Haan, bahut
< Coil jalayi thi
> Kahan?
< Tumhare kamre mein. Khidki khol ke :sweat:
""")

chat("hi_saas_beststatus", "Mummy ji", "M", "saas", "Bahu ne status pe likha «Best saas» ❤️ | Family WhatsApp Chat", """
< Bahu, status pe meri photo lagayi :love:
> Haan mummy ji :love:
< Kya likha?
> "Best saas"
< Achha. Ab ek hafte bartan main karungi :love:
""")

chat("hi_papa_kadhi", "Papa", "P", "dad", "Papa ne Mummy ki kadhi ko «theek» bola 😳 | Family WhatsApp Chat", """
< Beta, tumhari mummy mujhse baat nahi kar rahi
> Kya kiya papa?
< Kuch nahi
> Sach batao
< Unki kadhi ko "theek" bola :sweat:
> Papa, "lajawaab" bolna tha :smile:
< Ab bol doon?
> Ab gajra le ke bolo :love:
""")

chat("hi_dadi_lipstick", "Dadi", "D", "gma", "Dadi ne lipstick lagayi 😂 | Family WhatsApp Chat", """
< Beta, meri lipstick kaisi lag rahi hai? :love:
> Dadi, aap lipstick lagaati ho?
< Aaj se. Pinky ki dadi lagaati hai :smile:
> Bahut sundar :love:
< Photo kheench ke Pinky ki dadi ko bhejo :smile:
""")

chat("hi_mummy_dhaniya", "Mummy", "M", "mom", "Mummy: «Bas dhaniya le aana» 😂 | Family WhatsApp Chat", """
< Aate hue dhaniya le aana
> Ok
< Aur 5 kilo aaloo, 3 kilo pyaaz, 2 kilo tamatar
> Mummy, main bike pe hoon :sweat:
< Dhaniya free mein maang lena :smile:
""")

chat("hi_biwi_shirt", "Biwi", "B", "wife", "Biwi ne shirt li… pasand aayegi? 😂 | Husband Wife WhatsApp Chat", """
< Tumhare liye shirt li :love:
> Wah! Kaunsi?
< Jo mujhe pasand hai
> Mujhe pasand aayegi?
< Tumhe pasand karne ki zaroorat nahi. Pehenni hai :smile:
""")

chat("hi_papa_train", "Papa", "P", "dad", "Train 3 ghante late, Papa ki diet bhi 😂 | Family WhatsApp Chat", """
< Beta, train 3 ghante late hai
> Platform pe ho?
< Haan. 4 samose kha liye :sweat:
> Papa, diet?
< Train late hai. Diet bhi late :smile:
""")

chat("hi_mummy_handwriting", "Mummy", "M", "mom", "Mummy ki recipe: «namak» ya «nahi»? 😂 | Family WhatsApp Chat", """
< Beta, meri likhi recipe padh ke batao
> Mummy, ye kya likha hai?
< "Namak"
> Ye toh "nahi" lag raha hai
< Isliye kal sabzi pheeki thi :sweat:
""")

chat("hi_bhai_udhaar", "Bhaiya", "B", "bro", "Bhaiya ko birthday pe kya chahiye? 😂 | Family WhatsApp Chat", """
> Bhaiya, birthday pe kya chahiye?
< Kuch nahi
> Pakka?
< Haan. Bas wo 500 jo udhaar liye the :smile:
""")

chat("hi_papa_golu", "Papa", "P", "dad", "Dadu ne Golu ko chocolate di 😂 | Family WhatsApp Chat", """
< Beta, Golu ko chocolate de di
> Papa, doctor ne mana kiya hai
< Bas ek di
> Golu bol raha hai 5 di :eyes:
< Golu ko ginti nahi aati :sweat:
> Papa, wo 6 saal ka hai :smile:
""")

chat("hi_saas_sofa", "Mummy ji", "M", "saas", "Saas: «Sofa idhar kyun kiya?» 😂 | Family WhatsApp Chat", """
< Bahu, sofa idhar kyun kiya?
> Mummy ji, jagah zyada lagti hai
< Pehle accha tha
> Theek hai, wapas kar deti hoon
< Ruko. Pinky ki mummy aayi thi, boli naya accha hai :love:
< Aise hi rehne do :smile:
""")

chat("hi_group_dadi_likes", "Sharma Parivar", "S", "group", "Dadi ki photo pe 100 likes 😂 | Family Group Chat", """
<Didi> Dadi ki photo pe 100 likes :love:
<Dadi> 100 log kaun hain?
<Didi> Followers
<Dadi> Unhe ghar bulao, chai pilaungi :love:
<Bhaiya> Dadi, wo 100 alag shehron mein hain :smile:
<Dadi> Toh chai bhej do :smile:
""")

chat("hi_papa_rashifal", "Papa", "P", "dad", "Papa ka rashifal: «aaj bada kharcha» 😂 | Family WhatsApp Chat", """
< Beta, rashifal mein likha hai "aaj bada kharcha"
> Toh?
< Aaj ghar se nahi niklunga :smile:
> Papa, aaj mummy ka birthday hai :eyes:
< …Rashifal sahi tha :sweat:
""")

chat("hi_mummy_selfiestick", "Mummy", "M", "mom", "Mummy ko selfie stick chahiye 😂 | Family WhatsApp Chat", """
< Beta, selfie stick mangwa do
> Kyun mummy?
< Kitty ki group photo mein main hamesha bahar rehti hoon :sweat:
> Ok mummy :love:
< 2 mangwana. Ek Sharma aunty ke liye, warna wo meri le legi :smile:
""")

chat("hi_biwi_alarm", "Biwi", "B", "wife", "Subah 5 baje ka alarm… jogging 😂 | Husband Wife WhatsApp Chat", """
< Subah 5 baje alarm kisne lagaya?
> Maine. Jogging ke liye :smile:
< Gaye?
> Nahi
< Alarm 7 baar baja. Main uth gayi, tum nahi :angry:
""")

chat("hi_nani_mannat", "Nani", "N", "gma", "Nani ki mannat aur nayi saree ❤️ | Family WhatsApp Chat", """
< Beta, tumhari job ke liye mannat maangi thi :pray:
> Thank you nani :love:
< Job lagi?
> Haan nani!
< Ab 101 rupaye ka prasad chadhana hai :smile:
> Theek hai nani
< Aur Nani ke liye ek nayi saree :love:
""")


# ───────── партия 6 (08.12.2026): 45 переписок — до ~10.03.2027 ─────────

chat("hi_mummy_paneer", "Mummy", "M", "mom", "Mummy: «Paneer kisne khaya?» 😂 | Family WhatsApp Chat", """
< Fridge mein 500 gram paneer tha
> Achha
< Ab 100 gram hai :angry:
> Chuha hoga
< Chuhe ne matar paneer bana ke khaya? Bartan sink mein hai :eyes:
""")

chat("hi_papa_dhoop", "Papa", "P", "dad", "Papa ka winter plan 😂 | Family WhatsApp Chat", """
< Beta, aaj chhat pe dhoop mein baithunga
> Accha hai papa
< Mungfali, gajak, chai sab le liya :love:
> Kitne baje?
< Dhoop gayi. Badal aa gaye :sweat:
> Toh?
< Mungfali neeche kha raha hoon :smile:
""")

chat("hi_saas_rishtedaar", "Mummy ji", "M", "saas", "Saas: «Rishtedaar aa rahe hain, tum bolna mat» 😂 | Family Chat", """
< Bahu, rishtedaar aa rahe hain
> Ji mummy ji
< Kuch poochein toh bas muskurana
> Kyun?
< Pichli baar tumne sach bata diya tha ki khana maine nahi banaya :sweat:
""")

chat("hi_bhai_haircut_mummy", "Bhaiya", "B", "bro", "Mummy ne ghar pe haircut kiya 😳 | Family WhatsApp Chat", """
> Bhaiya, mummy ne ghar pe haircut kiya :sweat:
< Photo bhej
> [sticker:laugh]
< Cap pehen le :rofl:
> Mummy bol rahi hain tera bhi karengi :smile:
< Main aaj ghar nahi aa raha :sweat:
""")

chat("hi_group_geyser", "Sharma Parivar", "S", "group", "Geyser ka garam paani kisne khatam kiya? 🥶 | Family Group Chat", """
<Papa> Garam paani khatam :angry:
<Mummy> Didi 40 minute naha rahi thi
<Didi> Baal dhoye the
<Bhaiya> Mere liye kuch bacha?
<Chotu> Main toh naha liya :smile:
<Mummy> Chotu, tum kab nahaye?
<Chotu> Kal :sweat:
""")

chat("hi_dadi_glasses", "Dadi", "D", "gma", "Dadi ka chashma sir pe 😂 | Family WhatsApp Chat", """
< Beta, mera chashma nahi mil raha
> Dadi, sir pe dekho
< Nahi hai
> Photo bhejo
< [sticker:think]
< …Mil gaya. Sir pe tha :sweat:
""")

chat("hi_mummy_gol", "Mummy", "M", "mom", "Mummy: «Roti gol kyun nahi?» 😂 | Family WhatsApp Chat", """
> Mummy, pehli baar roti banayi :love:
< Photo bhejo
> [sticker:smile]
< Ye kaunsa desh ka naksha hai? :eyes:
> Mummy!!
< Swaad accha hai toh chalega :heart:
""")

chat("hi_papa_lift", "Papa", "P", "dad", "Papa lift mein phas gaye 😂 | Family WhatsApp Chat", """
< Beta, lift mein phas gaya hoon
> Papa! Guard ko bulaya?
< Haan. Wo 10 minute bol raha hai
> Aap theek ho?
< Haan. Yahan wifi accha hai :smile:
""")

chat("hi_biwi_saas_call2", "Biwi", "B", "wife", "Biwi aur saas ki 2 ghante ki call 😂 | Husband Wife WhatsApp Chat", """
> Kiske saath 2 ghante baat ki?
< Tumhari mummy ke saath :love:
> Kya baat hui?
< Tumhari burai :smile:
> …
< Mazaak. Tumhare bachpan ki baatein. Ab sab pata hai :rofl:
""")

chat("hi_mummy_maayka", "Mummy", "M", "mom", "Mummy maayke gayi… ghar ka haal 😂 | Family WhatsApp Chat", """
< Beta, 2 din se ghar kaisa hai?
> Sab badhiya mummy :love:
< Papa ne khana banaya?
> Haan
< Kya?
> Noodles, noodles, aur aaj… noodles :sweat:
< Main kal aa rahi hoon :angry:
""")

chat("hi_saas_bahu_tv_news", "Mummy ji", "M", "saas", "Saas ne bahu ko «famous» bataya 😂 | Family WhatsApp Chat", """
< Bahu, poore mohalle mein tumhari tareef ho rahi hai :love:
> Sach mummy ji? Kis baat ki?
< Tumhare gajar ke halwe ki
> Wah :love:
< Isliye 20 kilo gajar le aayi hoon :smile:
""")

chat("hi_papa_quiz", "Papa", "P", "dad", "Papa aur KBC wala sawaal 😂 | Family WhatsApp Chat", """
< Beta, TV pe sawaal aaya, mujhe aata tha :love:
> Wah papa!
< 1 crore ka
> Kya tha?
< Bhool gaya :sweat:
""")

chat("hi_mummy_rakhna", "Mummy", "M", "mom", "Mummy ki «sambhaal ke rakhi» cheez 😂 | Family WhatsApp Chat", """
< Beta, maine ek cheez sambhaal ke rakhi thi
> Kya?
< Yaad nahi
> Kahan rakhi?
< Wo bhi yaad nahi
> Phir?
< Isliye sambhaal ke rakhi thi :sweat:
""")

chat("hi_group_cricket_team", "Sharma Parivar", "S", "group", "Family ki cricket team 😂 | Family Group Chat", """
<Bhaiya> Sunday ko family cricket match :love:
<Papa> Main captain
<Chachu> Main bowling
<Dadi> Main umpire :smile:
<Chotu> Main?
<Bhaiya> Tum ball dhoondhoge :rofl:
""")

chat("hi_nani_doctor", "Nani", "N", "gma", "Nani ko doctor pe bharosa nahi 😂 | Family WhatsApp Chat", """
< Beta, doctor ne kya bola?
> Nani, aaram karo
< Itna toh main bhi bol deti
> Aur dawai bhi di
< Fees kitni li?
> 500
< 500 mein "aaram karo"? Main free mein bol deti hoon :angry:
""")

chat("hi_biwi_weekend", "Biwi", "B", "wife", "Weekend plan: ghoomna ya sona? 😂 | Husband Wife WhatsApp Chat", """
< Weekend pe kahin chalein? :love:
> Haan! Kahan?
< Shopping
> Ya ghar pe aaram?
< Shopping
> Ya movie?
< Shopping :smile:
""")

chat("hi_papa_shoes", "Papa", "P", "dad", "Papa ke joote beta pehen gaya 😳 | Family WhatsApp Chat", """
< Beta, mere naye joote kahan hain?
> Mere paas papa
< Kyun?
> Party thi
< Mujhe bhi party thi :angry:
> Aapne kya pehna?
< Tumhari chappal :sweat:
""")

chat("hi_mummy_light", "Mummy", "M", "mom", "Mummy: «Light band karo» 💡 | Family WhatsApp Chat", """
< Beta, tumhare kamre ki light jal rahi hai
> Mummy, main kamre mein nahi hoon
< Isliye toh bol rahi hoon :angry:
> Main college mein hoon :sweat:
< Bill tumhare kharche se katega :smile:
""")

chat("hi_saas_neend", "Mummy ji", "M", "saas", "Saas: «Bahu, itni der tak soti ho?» 😂 | Family WhatsApp Chat", """
< Bahu, itni der tak soti ho?
> Mummy ji, abhi 6 baje hain
< Main 5 baje uthi
> Kyun?
< Tumhe ye message bhejne ke liye :smile:
""")

chat("hi_didi_sasural", "Didi", "D", "sis", "Didi sasural se: «Ghar ki yaad aa rahi» ❤️ | Family WhatsApp Chat", """
< Ghar ki bahut yaad aa rahi hai :heart:
> Aa jao didi :love:
< Mummy ke haath ke rajma
> Bana rahi hain
< Sach? :love:
> Haan. Aur tumhara kamra ab mera hai :smile:
< Main kal aa rahi hoon :angry:
""")

chat("hi_papa_fan", "Papa", "P", "dad", "Papa aur pankhe ki speed 😂 | Family WhatsApp Chat", """
< Pankha 5 pe kyun hai?
> Garmi hai papa
< Abhi February hai
> Toh?
< Bijli ka meter bhi 5 pe chal raha hai :angry:
""")

chat("hi_group_pet", "Sharma Parivar", "S", "group", "Sheru ka birthday 🐶 | Family Group Chat", """
<Didi> Kal Sheru ka birthday hai :love:
<Papa> Kute ka birthday?
<Mummy> Haan. Cake bhi aayega :cake:
<Papa> Mera birthday pe cake nahi aaya tha :sweat:
<Chotu> Papa, aap Sheru jitne cute nahi ho :smile:
""")

chat("hi_mummy_chocolate", "Mummy", "M", "mom", "Mummy ki chhupi chocolate 😂 | Family WhatsApp Chat", """
> Mummy, aate me chocolate kisne chhupayi?
< Aate mein?
> Haan, aate ke dabbe mein 4 chocolate
< Wo… Chotu se chhupayi thi :sweat:
> Chotu ne pehle hi 2 kha li :smile:
""")

chat("hi_biwi_naam", "Biwi", "B", "wife", "Pati ne biwi ka number kya save kiya? 😳 | Husband Wife Chat", """
< Mera number kis naam se save hai?
> "Jaan" :love:
< Phir "Home Minister" kaun hai? :eyes:
> Wo bhi tum :sweat:
< Do number?
> Pyaar aur dar, dono alag hain :rofl:
""")

chat("hi_papa_cheque", "Papa", "P", "dad", "Papa ka cheque bounce… spelling se 😂 | Family WhatsApp Chat", """
< Beta, bank ne cheque wapas kar diya
> Kyun papa?
< Bol rahe hain sign nahi milta
> Kaise sign kiya?
< Naye pen se. Thoda style mein :smile:
""")

chat("hi_dadi_ringtone", "Dadi", "D", "gma", "Dadi ki ringtone 😂 | Family WhatsApp Chat", """
< Beta, mera phone gaana kyun ga raha hai?
> Dadi, ringtone hai
< Kisne lagaya?
> Chotu ne
< Kaunsa gaana hai?
> Party wala :smile:
< Mandir mein baj gaya :sweat:
""")

chat("hi_mummy_rishta_beta", "Mummy", "M", "mom", "Mummy ne beta ka biodata bhej diya 😳 | Family WhatsApp Chat", """
< Beta, tumhara biodata bhej diya :love:
> Kahan??
< Shaadi wale group mein
> Mummy!! Photo kaunsi lagayi?
< Jisme tum gym ke baad ho :smile:
> Mummy, wo photo filter wali thi :sweat:
""")

chat("hi_saas_bahu_hug", "Mummy ji", "M", "saas", "Saas ka pehla «I love you bahu» ❤️ | Family WhatsApp Chat", """
< Bahu, tum na hoti toh ghar ka kya hota
> Kya hua mummy ji? :love:
< Kuch nahi. Bas aise hi :heart:
> Mummy ji? :eyes:
< Achha, sach bataun? Mera phone wapas chalu kar do :sweat:
""")

chat("hi_group_blackout", "Sharma Parivar", "S", "group", "Bijli gayi… family ek kamre mein 😂 | Family Group Chat", """
<Papa> Bijli 2 ghante nahi aayegi
<Mummy> Sab ek kamre mein aa jao, ek pankha chalega
<Didi> Phir baatein karenge? :love:
<Bhaiya> Antakshari? :smile:
<Chotu> Phone ki battery 3% hai :sweat:
<Dadi> Bachpan mein aise hi rehte the :heart:
""")

chat("hi_papa_reunion", "Papa", "P", "dad", "Papa ka school reunion 😂 | Family WhatsApp Chat", """
< Beta, school ka reunion hai :love:
> Wah papa!
< 35 saal baad
> Kaisa raha?
< Kisi ne kisi ko nahi pehchana :sweat:
> Phir?
< Naam tag lagaye, tab gale mile :rofl:
""")

chat("hi_mummy_baatein", "Mummy", "M", "mom", "Mummy ki «bas 2 minute» wali call 😂 | Family WhatsApp Chat", """
< [call]
< Beta, phone uthao, bas 2 minute
> Mummy, meeting mein hoon
< 2 minute
> Theek hai :love:
< …
> Mummy, 47 minute ho gaye :sweat:
< Abhi toh asli baat shuru hi nahi hui :smile:
""")

chat("hi_biwi_tareef", "Biwi", "B", "wife", "Biwi: «Main kaisi lag rahi hoon?» 😂 | Husband Wife WhatsApp Chat", """
< Main kaisi lag rahi hoon?
> Bahut sundar :love:
< Phone dekh ke bola?
> Nahi
< Mujhe dekh ke bolo
> Main office mein hoon :sweat:
< Photo bheji thi. Dekhi bhi nahi? :angry:
""")

chat("hi_nani_bus", "Nani", "N", "gma", "Nani akele bus mein 😂 | Family WhatsApp Chat", """
< Beta, bus mein baith gayi
> Nani, sahi bus?
< Haan. Conductor ne bola
> Kaunsa stop?
< Pata nahi. Usse bola mujhe ghar chhod dena :smile:
> Nani!!
< Wo bol raha hai main uski dadi jaisi hoon :love:
""")

chat("hi_papa_photo_studio", "Papa", "P", "dad", "Papa ki passport photo 😂 | Family WhatsApp Chat", """
< Beta, passport ki photo kheenchwayi
> Kaisi aayi?
< Photographer bola muskurana mana hai
> Toh?
< Main itna serious hua ki chor jaisa aaya :sweat:
""")

chat("hi_mummy_mehmaan_khana", "Mummy", "M", "mom", "Mehmaan ke saamne beta ka sach 😳 | Family WhatsApp Chat", """
< Mehmaanon ke saamne bolna tum roz padhte ho
> Ok mummy
< Aur subah jaldi uthte ho
> Ok
< Aur ghar ka kaam karte ho
> Mummy, itna jhooth? :sweat:
< Rishta pakka hone tak :smile:
""")

chat("hi_group_wedding_dance", "Sharma Parivar", "S", "group", "Shaadi ke sangeet ki practice 😂 | Family Group Chat", """
<Bua> Sangeet ki practice kal 6 baje :love:
<Papa> Main nahi naachunga
<Mummy> Naachoge
<Papa> Theek hai :sweat:
<Dadi> Main bhi naachungi :love:
<Chotu> Dadi, aap toh lead dancer ho :smile:
""")

chat("hi_saas_gold_bahu", "Mummy ji", "M", "saas", "Saas ne bahu ko kangan diya ❤️ | Family WhatsApp Chat", """
< Bahu, ye kangan tumhare liye :love:
> Mummy ji, ye toh aapka purana hai :heart:
< Haan. Meri saas ne mujhe diya tha
> Itna khoobsurat :love:
< Ab tum ise apni bahu ko dena. Par 30 saal baad :smile:
""")

chat("hi_papa_dog_walk", "Papa", "P", "dad", "Papa ne Sheru ko ghumaya… ya Sheru ne Papa ko? 😂 | Family Chat", """
< Beta, Sheru ko ghumane le gaya tha
> Kaisa raha?
< Wo aage, main peeche
> Phir?
< 5 km bhaaga. Ab Sheru so raha hai, main hospital mein :sweat:
> Papa!!
< Mazaak. Bas pair dard :sweat:
""")

chat("hi_mummy_thali_photo", "Mummy", "M", "mom", "Mummy: «Khana khaya? Photo bhejo» 😂 | Family WhatsApp Chat", """
< Khana khaya?
> Haan mummy
< Photo bhejo
> Mummy, kha liya na
< Photo bhejo :angry:
> [sticker:laugh]
< Ye kal wali photo hai. Usme kal wali shirt hai :eyes:
""")

chat("hi_bhai_shaadi_shopping", "Bhaiya", "B", "bro", "Bhaiya ki shaadi ki shopping 😂 | Family WhatsApp Chat", """
< Shaadi ke liye sherwani le li :love:
> Kitne ki bhaiya?
< 25,000
> Wah!
< Aur tera kurta bhi
> Kitne ka?
< 500. Discount mein mila :smile:
""")

chat("hi_dadi_new_phone", "Dadi", "D", "gma", "Dadi ka naya phone 😂 | Family WhatsApp Chat", """
< Beta, naya phone aaya :love:
> Wah dadi!
< Isme sab angrezi mein hai
> Hindi kar dun?
< Nahi. Pinky ki dadi ka angrezi mein hai :smile:
""")

chat("hi_papa_bp", "Papa", "P", "dad", "Papa ka BP aur cricket ka last over 😂 | Family WhatsApp Chat", """
< Beta, last over mein kya hua?
> Papa, aap toh dekh rahe the
< Doctor ne bola last over mat dekhna. BP badhta hai :sweat:
> India jeet gaya :love:
< Ab BP sahi hai :love:
""")

chat("hi_mummy_kapde", "Mummy", "M", "mom", "Mummy: «Kapde kursi pe kyun?» 😂 | Family WhatsApp Chat", """
< Kursi pe kapdon ka pahaad kyun hai?
> Mummy, wo kal pehnunga
< Saare?
> Haan… sochta hoon kaunsa
< 3 hafte se soch rahe ho :angry:
""")

chat("hi_biwi_anniversary_gift", "Biwi", "B", "wife", "Anniversary pe pati ne kya diya? 😂 | Husband Wife WhatsApp Chat", """
< Anniversary pe kya de rahe ho? :love:
> Surprise :smile:
< Hint do
> Gol hai
< Anguthi? :love:
> Pizza :smile:
< …
> Aur pizza ke neeche anguthi :love:
""")

chat("hi_group_last", "Sharma Parivar", "S", "group", "Family group ka sabse lamba message 😂 | Family Group Chat", """
<Papa> Kal sab ghar pe rehna, zaroori baat hai
<Mummy> Kya hua? :eyes:
<Didi> Papa?
<Bhaiya> Sab theek?
<Chotu> Main kuch nahi toda :sweat:
<Papa> Kal family photo khinchegi. Sab acche kapde pehenna :love:
""")


# к праздникам: ключ → дата. Очередь — 3 в день с 09.12.2026 (hi_run.START), поэтому место = 3·(день от 09.12) + 1.
# ---------------------------------------------------------------------------------------------------------------
# 18.12.2026 (Михаил: «да» на план). Обычный ролик упирается в первую проверочную партию; лучше всего идут «старшие
# и телефон» (Nani, «Saas ne seekha blue tick», Dadi video call / forward), хуже — общие темы. Теперь: вперёд —
# 20 новых коротких переписок с одной героиней-бабушкой Dadi (4–6 сообщений, 15–18 с) и прежние «бабушки/свекровь
# и телефон»; в конце у роликов с Dadi — «Dadi kal phir aayengi», чтобы ждали продолжения и подписывались.
DADI_ASK = "Dadi kal phir aayengi — Subscribe karo!"


def dadi(key, title, msgs, hook, group=False):
    if group:
        chat(key, "Sharma Parivar", "S", "group", title + " | Desi Family Group Chat", msgs, hook=hook, ask=DADI_ASK)
    else:
        chat(key, "Dadi", "D", "gma", title + " | Desi Family Chat", msgs, hook=hook, ask=DADI_ASK)


dadi("hi_d_voicetype", "Dadi ne bolkar message type kiya 😂", """
< Beta khana kha liya
< Arre ye phone sab likh raha hai kya
< Chup kar Pinky ki mummy main message bol rahi hoon
> Dadi :laugh: sab aa gaya
< Ab ye bhi likh diya!!
""", "Dadi ne pehli baar voice typing use ki…")

dadi("hi_d_qr", "Dadi ne sabzi wale ko QR se pay kiya 😳", """
< Beta QR scan kar diya
> Wah Dadi! Kitne bheje?
< Paise nahi gaye
< Maine sabzi ki photo scan ki thi :sweat:
""", "Dadi ne pehli baar QR scan kiya…")

dadi("hi_d_dp", "Dadi ne meri bachpan ki photo DP lagayi 😂", """
> Dadi ye kaunsi DP lagayi hai??
< Tumhari bachpan ki photo :love:
> Dadi main nahaate hue hoon usme!
< Isiliye toh cute hai :laugh:
""", "Dadi ne nayi DP lagayi…")

dadi("hi_d_location", "Dadi: «Main sabzi lene ja rahi hoon» 😳", """
<Dadi> Main sabzi lene ja rahi hoon
<Papa> Dadi aapki live location chalu hai
<Papa> Aap cinema hall mein ho
<Dadi> Sabzi wali film lagi hai :sweat:
""", "Dadi ne family group mein bataya…", group=True)

dadi("hi_d_lastseen", "Dadi: «Raat 2 baje online kyun the?» 😳", """
< Beta raat 2 baje online kyun the?
> Dadi aap bhi toh online thi tabhi dekha
< Main pani peene uthi thi
> Pani peene WhatsApp pe?
< Achha so jao ab :angry:
""", "Dadi ne subah subah poocha…")

dadi("hi_d_typing", "Dadi 10 minute se typing… 😂", """
> Dadi aap 10 minute se typing kar rahi ho
< Ok
> Bas itna??
< Baaki galti se delete ho gaya :sweat:
""", "Dadi 10 minute se typing kar rahi thi…")

dadi("hi_d_alarm", "Dadi ne mere phone mein 5 baje ka alarm lagaya 😳", """
> Dadi mera alarm subah 5 baje kisne lagaya??
< Maine :smile:
> Kyun Dadi??
< Main uthi toh tum bhi utho
""", "Subah 5 baje mera alarm baja…")

dadi("hi_d_screenshot", "Dadi ne mera message mujhe hi bhej diya 😂", """
< [photo]
< Beta ye "brb" kya hota hai?
> Dadi ye maine Riya ko likha tha
< Riya kaun hai? :eyes:
""", "Dadi ne mujhe ek screenshot bheja…")

dadi("hi_d_cooker", "Dadi ne online 12 pressure cooker mangwa liye 😳", """
< Beta delivery wala 12 cooker laaya hai
> Dadi aapne quantity 12 daali thi
< Maine toh 1 hi socha tha
< Ab poore mohalle ko gift karungi :laugh:
""", "Dadi ne pehli baar online order kiya…")

dadi("hi_d_wifi", "Dadi ne Wi-Fi password poore mohalle ko bata diya 😂", """
> Dadi internet itna slow kyun hai?
< Pata nahi beta
< Waise Sharma aunty, Gupta ji aur dhobi ne password maanga tha
> DADI!
""", "Ghar ka internet achanak slow ho gaya…")

dadi("hi_d_frontcam", "Dadi ne pehli baar front camera khola 😂", """
< Beta phone mein koi budhiya baithi hai
> Dadi wo aap ho, front camera hai
< Itni budhi lagti hoon main? :angry:
< Ye phone wapas karo
""", "Dadi ne naya phone khola…")

dadi("hi_d_block", "Dadi ne galti se mujhe block kar diya 😳", """
<Dadi> Chotu 2 din se reply nahi kar raha :angry:
<Papa> Chotu?
> Papa maine 20 message bheje
<Papa> Dadi ne tumhe block kiya hua hai :laugh:
""", "Dadi ne family group mein shikayat ki…", group=True)

dadi("hi_d_forward10", "Dadi ka «10 logon ko bhejo» message 😂", """
< Ye message 10 logon ko bhejo varna…
< Ye message 10 logon ko bhejo varna…
< Ye message 10 logon ko bhejo varna…
> Dadi 10 logon ko bhejna tha, mujhe 10 baar nahi
< Ek hi baat hai :smile:
""", "Dadi ne ek forward bheja…")

dadi("hi_d_autocorrect", "Dadi aur autocorrect 😂", """
< Beta aaj gobhi banayi hai
< Gobi Manchurian*
< Gobhi!!
< Ye phone mujhse zyada fancy hai :angry:
""", "Dadi ka phone khud likh raha hai…")

dadi("hi_d_ceiling", "Dadi ka 5 minute ka video call… pankhe ka 😂", """
> Dadi video call pe sirf pankha dikh raha hai
< Main dikh rahi hoon na?
> 5 minute se sirf pankha
< Pankha bhi toh ghar ka hai :heart:
""", "Dadi ne video call kiya…")

dadi("hi_d_cashback", "Dadi ko ₹2 cashback mila… poore khandan ko bataya 😂", """
<Dadi> Mujhe lottery lagi hai!!
<Bua> Kitne ki Dadi?
<Dadi> 2 rupaye ka cashback :money:
<Papa> Party kab de rahi ho? :laugh:
""", "Dadi ne family group mein khushkhabri di…", group=True)

dadi("hi_d_admin", "Dadi family group ki admin ban gayi 😳", """
<Dadi> Aaj se main admin hoon
<Dadi> Jo Good Morning nahi bolega, bahar
<Chachu> Good night Dadi
<Dadi> Chachu ko remove kiya :angry:
""", "Dadi family group ki admin ban gayi…", group=True)

dadi("hi_d_song", "Dadi ne phone se purana gaana lagaya… rap baj gaya 😂", """
< Beta maine phone se bola «purana gaana chalao»
< Ye kaun chilla raha hai?
> Dadi ye rap hai :laugh:
< Achha hai, dobara lagao
""", "Dadi ne phone se gaana lagaya…")

dadi("hi_d_sticker", "Dadi ne pehli baar sticker bheja 😂", """
< [sticker:rofl]
< [sticker:rofl]
< [sticker:rofl]
> Dadi kya hua?
< Pata nahi ye ruk kyun nahi raha :sweat:
""", "Dadi ne pehli baar sticker bheja…")

dadi("hi_d_status", "Dadi ka WhatsApp status 😳", """
> Dadi aapne status pe kya lagaya?
< Ration ki list
> Sabko dikh rahi hai Dadi
< Achha hai, sab yaad dilayenge :smile:
""", "Dadi ne pehli baar status lagaya…")

NEW_1812 = ["hi_d_voicetype", "hi_d_qr", "hi_d_dp", "hi_d_location", "hi_d_lastseen", "hi_d_typing", "hi_d_alarm",
            "hi_d_screenshot", "hi_d_cooker", "hi_d_wifi", "hi_d_frontcam", "hi_d_block", "hi_d_forward10",
            "hi_d_autocorrect", "hi_d_ceiling", "hi_d_cashback", "hi_d_admin", "hi_d_song", "hi_d_sticker",
            "hi_d_status"]
OLD_1812 = ["hi_dadi_tv", "hi_saas_reels", "hi_dadi_mic", "hi_group_dadi_selfie", "hi_nani_fridge", "hi_dadi_insta",
            "hi_saas_awaaz", "hi_saas_ghadi", "hi_saas_beststatus", "hi_group_dadi_likes", "hi_dadi_ringtone",
            "hi_dadi_new_phone"]
for _k in OLD_1812:
    if CHATS[_k]["who"] == "Dadi":
        CHATS[_k].setdefault("ask", DADI_ASK)
DONE_1812 = ["hi_mummy_maggi", "hi_saas_mehmaan", "hi_group_ladoo", "hi_papa_ac", "hi_mummy_marks", "hi_dadi_forward", "hi_biwi_sale", "hi_papa_voice", "hi_mummy_dost", "hi_bhai_wifi", "hi_nani_halka", "hi_chachi_salary", "hi_didi_lipstick", "hi_papa_upi", "hi_saas_daal", "hi_dadi_haldi", "hi_papa_match", "hi_mummy_hostel", "hi_saas_remote", "hi_group_shaadi", "hi_dadi_videocall", "hi_mummy_chawal", "hi_biwi_diet", "hi_saas_bluetick", "hi_mummy_google", "hi_papa_bill", "hi_didi_photographer", "hi_dadi_youtube", "hi_saas_kangan", "hi_mummy_kurkure"]



# ───────── партия 20.12.2026: «Yaari Chat» — молодёжные переписки (друзья, краш, учёба) ─────────
# Михаил 20.12: «6 подписчиков так и висят… тему менять или что?» → да, молодёжная, канал — «Yaari Chat».
# Почему: хиты индийских переписок сейчас — друзья, любовь, учёба (TYPOCRAZE «behas karegi kya mere saath» 311 тыс.
# за сутки, Chat wala «kyo nahi ho rahi padhai» 318 тыс., Typing Tales «Definition of Love», «Proposed to my crush»);
# семейные (мамы, сас, Dadi) у нас — ~1 тыс. на ролик. Названия — по-английски, как у лидеров: «… | Funny WhatsApp Chat».
NAMES.update({"Aman": (70, 150, 80), "Sid": (60, 110, 180), "Neha": (200, 90, 140), "Sir": (120, 120, 140)})
COL.update({"crush": (220, 110, 150), "gf": (196, 110, 160), "teacher": (120, 120, 140)})

chat("hi_y_bhaiya", "Riya", "R", "crush", "My crush bhaiya-zoned me 😭 | Funny WhatsApp Chat", """
> Hey Riya! Kaisi ho? :smile:
< Theek
> Kal free ho?
< Haan
> Movie chalein? :love:
< Haan, Rakhi pe ghar aa jaana, saath mein dekhenge :smile:
""")

chat("hi_y_goa", "Goa Plan 2027", "G", "group", "Goa plan with friends 😭 | Funny WhatsApp Chat", """
<Aman> Goa chalein? :love:
<Sid> Pakka!
<Neha> Main bhi!
> Kab?
<Aman> Jab sabke paas paise honge
<Sid> Matlab 2035 ka plan hai :sweat:
""")

chat("hi_y_syllabus", "Aman", "A", "frnd", "Night before exam 💀 | Funny WhatsApp Chat", """
< Bhai kal exam hai, kitna padha?
> Index padh liya :smile:
< Main cover page tak pahuncha
> Naam likh liya?
< Haan. Spelling check kar raha hoon :sweat:
""")

chat("hi_y_notes", "Riya", "R", "crush", "I confessed… she asked for my notes 😭 | Funny WhatsApp Chat", """
> Riya, ek baat bolni hai
< Bolo
> Tum mujhe bahut achhi lagti ho :love:
< Aww
< Mujhe bhi tumhare notes bahut achhe lagte hain :smile:
< Kal bhej dena, exam hai
""")

chat("hi_y_udhaar", "Aman", "A", "frnd", "Friend asked for money again 💀 | Funny WhatsApp Chat", """
< Bhai 500 dena, kal lauta dunga
> Pichle mahine wale 500?
< Wo toh dosti ka tax tha :smile:
> Aur ye?
< Ye dosti ka GST :rofl:
""")

chat("hi_y_fees", "Papa", "P", "dad", "Asked Papa for coaching fees 💀 | Funny WhatsApp Chat", """
> Papa, coaching ki fees bharni hai
< Kitni?
> 50,000
< Itne mein toh main tumhe khud padha deta :angry:
> Physics?
< ...Fees bhej di :sweat:
""")

chat("hi_y_late", "Simran", "S", "gf", "1 hour late for date… my excuse 💀 | Funny WhatsApp Chat", """
< 5 baje milna tha. 6 baj gaye :angry:
> Traffic tha baby :sweat:
< Tum ghar se 2 minute door rehte ho
> Isliye toh. Ghar ke saamne hi traffic tha
< Jhooth ki bhi limit hoti hai :angry:
> Limit bhi traffic mein phasi hai :sweat:
""")

chat("hi_y_project", "Project Group", "P", "group", "Group project reality 😂 | Funny WhatsApp Chat", """
<Neha> Project kal submit hai. Kisne kya kiya?
<Aman> Maine group banaya :smile:
<Sid> Maine group ka naam rakha
> Maine group ki DP lagayi
<Neha> Matlab project maine akele kiya?
<Aman> Haan, isliye tera naam sabse upar likhenge :love:
""")

chat("hi_y_dp", "Aman", "A", "frnd", "Asked bestie about my new DP 💀 | Funny WhatsApp Chat", """
< Bhai nayi DP lagayi?
> Haan, kaisi hai? :smile:
< Achhi hai
< Filter ne bahut mehnat ki hai :rofl:
> Block kar raha hoon
< Unblock karke batana, roast abhi baaki hai :smile:
""")

chat("hi_y_kuchnahi", "Simran", "S", "gf", "When she says 'kuch nahi hua' 💀 | Funny WhatsApp Chat", """
< Kuch nahi hua :angry:
> Pakka?
< Haan
> Toh main so jaun?
< Haan, so jao :angry:
> Good night baby :love:
< Itni jaldi so gaye?? Tumhe meri parwah hi nahi :angry:
""")

chat("hi_y_pass", "Aman", "A", "frnd", "Passed by 1 mark 💀 | Funny WhatsApp Chat", """
< Bhai result dekha?
> Haan
< Kitne aaye?
> Pass ho gaya :love:
< Badhai!! Kitne se?
> 1 number se :sweat:
< Wo 1 number bhi sir ne daya karke diya hoga :rofl:
""")

chat("hi_y_mess", "Sid (roommate)", "S", "bro", "Hostel mess paneer 😭 | Funny WhatsApp Chat", """
< Bhai aaj mess mein paneer hai!
> Sach mein?? :love:
< Haan
> Main aa raha hoon
< Ruk. Pehle paneer dhundhna padega, sabzi mein kahin chhupa hai :sweat:
""")

chat("hi_y_proxy", "Aman", "A", "frnd", "Gave proxy for my friend 💀 | Funny WhatsApp Chat", """
< Bhai meri proxy laga dena
> Pakka
< Lagayi?
> Haan. Sir ne bola «Aman present»
< Badhiya!
> Phir sir ne bola «Aman, board pe aake sawal solve karo» :sweat:
""")

chat("hi_y_sir", "Sharma Sir", "S", "teacher", "Coaching sir surprise test 💀 | Funny WhatsApp Chat", """
< Kal test hai. Taiyaari?
> Full sir :smile:
< Formula batao: v = u + ?
> at, sir
< Aur s = ?
> Sir mera network kharab ho raha hai :sweat:
< [call]
""")

chat("hi_y_contacts", "Simran", "S", "gf", "Girlfriend checked my contacts 😳 | Funny WhatsApp Chat", """
< Tumhare phone mein «Mummy 2» kaun hai? :angry:
> Tumhari mummy :sweat:
< Mummy 2??
> Mummy 1 meri mummy hai na :smile:
< Achha. Aur mera naam kya save hai?
> «Boss» :sweat:
""")

chat("hi_y_gym", "Aman", "A", "frnd", "Bestie joining gym 'from tomorrow' 💀 | Funny WhatsApp Chat", """
< Bhai kal se gym pakka
> Ye tu 6 mahine se bol raha hai
< Is baar sach mein
< Gym ki dress le li, shoes bhi
> Aur gym?
< Wo kal se :sweat:
""")

chat("hi_y_sister", "Chhoti", "C", "sis", "Little sister blackmailed me 😂 | Funny WhatsApp Chat", """
< Bhaiya, chocolate chahiye
> Kyun?
< Warna mummy ko bata dungi ki tum raat 2 baje tak game khel rahe the :smile:
> Tu bhi toh jaag rahi thi
< Main tumhe dekh rahi thi :eyes:
> ...Kaunsi chocolate?
< Sabse badi wali chocolate. 2 :smile:
""")

chat("hi_y_hotspot", "Aman", "A", "frnd", "Friend asked for my hotspot 💀 | Funny WhatsApp Chat", """
< Bhai hotspot on kar
> Kitna data chahiye?
< Bas ek video
> Konsi?
< 3 ghante ki movie, HD mein :smile:
> Hotspot ka password badal diya :angry:
""")

chat("hi_y_ex", "Unknown", "?", "gf", "My ex texted after 6 months 💀 | Funny WhatsApp Chat", """
< Hi
> Tum? 6 mahine baad?
< Haan. Kaise ho?
> Achha hoon
< Tumhare paas Netflix ka password hai na? :smile:
""")

chat("hi_y_class_group", "Class 12 B", "C", "group", "Class group excuses 😂 | Funny WhatsApp Chat", """
<Sir> Kal test hai, sab aana
<Aman> Sir kal mera birthday hai
<Sid> Sir kal meri cousin ki shaadi hai
> Sir kal mera bhi birthday hai
<Sir> Bahut badhiya. Test aapka birthday gift hai :smile:
""")

chat("hi_y_samosa", "Aman", "A", "frnd", "Last samosa in the canteen 😭 | Funny WhatsApp Chat", """
< Bhai canteen mein last samosa bacha hai
> Le le mere liye!
< Le liya
> Thank you bhai :love:
< Kha bhi liya :smile:
""")

chat("hi_y_breakup", "Aman", "A", "frnd", "Bestie's breakup reason 💀 | Funny WhatsApp Chat", """
< Bhai breakup ho gaya :sweat:
> Kya hua?
< Usne bola main bahut bachpana karta hoon
> Phir?
< Maine bola «ok», aur uske noodles kha liye :angry:
> Bhai, ye bachpana nahi, crime hai :rofl:
""")

chat("hi_y_alarm", "Sid (roommate)", "S", "bro", "My 7 alarms explained 😂 | Funny WhatsApp Chat", """
< Bhai tera alarm 6 baje se baj raha hai
> Band kar de
< 7 alarm hain!
> Har ek ka alag kaam hai
< Uthne wala kaunsa hai?
> Koi nahi :smile:
""")

chat("hi_y_diet", "Simran", "S", "gf", "Girlfriend on a diet 😂 | Funny WhatsApp Chat", """
< Main diet pe hoon
> Good baby :smile:
< Momos khane chalein?
> Diet?
< Momos steamed hote hain, healthy :love:
> 3 plate?
< Healthy cheez zyada khani chahiye na :smile:
""")

chat("hi_y_tukka", "Aman", "A", "frnd", "Online test answers from bestie 💀 | Funny WhatsApp Chat", """
< Bhai Q5 ka answer?
> B
< Q6?
> B
< Q7?
> B
< Sab B??
> Main bhi tukka laga raha hoon bhai :sweat:
""")

chat("hi_y_rizz", "Papa", "P", "dad", "Papa learned the word 'rizz' 😂 | Funny WhatsApp Chat", """
< Beta, ye «rizz» kya hota hai?
> Papa, kisi ko impress karne ka talent
< Achha
< Tumhari mummy ko maine 1998 mein rizz kiya tha :smile:
> Papa please :sweat:
< Gaana gaa ke. Abhi bhi yaad hai :love:
""")

chat("hi_y_maggi", "Sid (roommate)", "S", "bro", "Who ate my noodles? 😂 | Funny WhatsApp Chat", """
< Mere noodles kisne khaye?
> Mujhe kya pata
< Tere muh pe masala laga hai :eyes:
> Wo... face pack hai :sweat:
""")

chat("hi_y_story", "Aman", "A", "frnd", "Crush replied to my story 😭 | Funny WhatsApp Chat", """
< Bhai Riya ne meri story pe reply kiya!!! :love:
> Kya likha?
< «😂»
> Story kya thi?
< Meri gym wali photo :sweat:
""")

chat("hi_y_shaadi", "Aman", "A", "frnd", "Bestie's wedding is 'fixed' 💀 | Funny WhatsApp Chat", """
< Bhai meri shaadi pakki ho gayi! :love:
> Kya baat! Kisse?
< Ladki abhi nahi mili
> Toh pakki kya hui?
< DJ book kar liya :smile:
""")

chat("hi_y_photo", "Simran", "S", "gf", "She asked 'photo kaisi hai?' 😳 | Funny WhatsApp Chat", """
< [photo]
< Kaisi hai?
> Achhi hai :smile:
< Bas achhi?
> Bahut achhi :love:
< Bas bahut achhi? :angry:
> Itni achhi ki iske liye apna PS5 bech dun :sweat:
""")

chat("hi_y_cricket", "Cricket Gang", "C", "group", "Gully cricket rules 😂 | Funny WhatsApp Chat", """
<Aman> Kal cricket?
<Sid> Haan. Bat kiska?
> Mera
<Aman> Toh pehli batting teri :sweat:
> Aur out hua toh?
<Sid> Bat wale ko out nahi kehte :rofl:
""")

chat("hi_y_seen", "Aman", "A", "frnd", "Left on seen for 3 days 💀 | Funny WhatsApp Chat", """
< Bhai 3 din se seen pe chhoda hai :angry:
> Soch raha tha kya reply karu
< 3 din??
> Achha reply sochne mein time lagta hai
< Toh kya socha?
> «Hmm» :smile:
""")

chat("hi_y_bike", "Aman", "A", "frnd", "Friend returned my bike 💀 | Funny WhatsApp Chat", """
> Bhai meri bike ka mirror kahan gaya?
< Kaunsa mirror?
> Dono!
< Ab teri bike sports model hai bhai :smile:
""")

chat("hi_y_gift", "Aman", "A", "frnd", "Gift for crush in Rs 200 😭 | Funny WhatsApp Chat", """
< Bhai Riya ka birthday hai, kya gift du?
> Budget?
< 200
> Toh card bana de
< Card mein kya likhu?
> «Agle saal gift dunga» :rofl:
""")

chat("hi_y_online", "Online Class 12 B", "O", "group", "Online class, camera off 💀 | Funny WhatsApp Chat", """
<Sir> Rohan, answer do
<Sir> Rohan?
<Sir> Rohan, camera on karo
> Sir network issue hai :sweat:
<Sir> Network issue mein kharrate bhi sunai dete hain? :angry:
""")

chat("hi_y_haircut", "Aman", "A", "frnd", "Bestie's new haircut 😂 | Funny WhatsApp Chat", """
< Bhai naya haircut :smile:
< [photo]
> Kitne ka?
< 500
> 500 dekar bhi waisa hi dikh raha hai bhai :rofl:
""")

chat("hi_y_bday_party", "Aman", "A", "frnd", "Birthday party promise 💀 | Funny WhatsApp Chat", """
< Happy birthday bhai!!! :cake:
> Thank you bhai! :love:
< Party kab?
> Kal
< Pakka? Main 10 logon ko bata chuka hoon :smile:
> 10 log?! Mere paas 500 rupaye hain :sweat:
""")

chat("hi_y_library", "Aman", "A", "frnd", "Library at 8 AM?! 😭 | Funny WhatsApp Chat", """
< Bhai kal 8 baje library chalein?
> Raat 8?
< Subah 8
> Subah bhi 8 bajte hain?? :eyes:
""")

chat("hi_y_chai", "Sid (roommate)", "S", "bro", "Can you make chai? 😂 | Funny WhatsApp Chat", """
< Bhai chai banana aata hai?
> Haan
< Kaise?
> Online order karke :smile:
""")

chat("hi_y_mummy_online", "Mummy", "M", "mom", "Mummy caught me online 😂 | Funny WhatsApp Chat", """
< Padhai ho rahi hai?
> Haan mummy
< Toh online kyun ho?
> Notes download kar raha hoon
< 3 ghante se? :angry:
> Notes bahut bade hain :sweat:
< Reels bhi notes hain? :angry:
""")

chat("hi_y_crush_seat", "Riya", "R", "crush", "Asked my crush to sit with me 😭 | Funny WhatsApp Chat", """
> Kal class aaogi?
< Haan
> Mere saath baithogi? :love:
< Haan
> Sach mein?? :love:
< Haan, meri seat tumhare aage wali hai, saath hi toh hai :smile:
""")

chat("hi_y_ny_party", "College Gang", "C", "group", "New Year party plan 😂 | Funny WhatsApp Chat", """
<Aman> New Year party kahan?
<Neha> Club?
<Sid> Entry 3000 hai
> Mere ghar aa jao
<Aman> Pakka! Kya kya hai?
> Wifi aur mummy ke haath ki chai :smile:
""")


# ───────── H72 (24.12.2026, Михаил «делай сейчас всё»): три линии по слотам — разбор claude/yaari-razbor-2.md ─────────
# Слот 3 (22:00 IST) — пахели (загадка в чате, ответ в комментариях, правильный — в описании).
# Слот 2 (18:00 IST) — подкол с панчлайном (друзья, брат-сестра). Слот 1 (12:30 IST) — семья для женщин 25–44.
PZ_ASK = "Jawab comment mein likho! Sirf 1% sahi batate hain"   # эмодзи в этой строке рендер не рисует
FUN_ASK = "Aise dost ko tag karo!"
FAM_ASK = "Aapke ghar mein bhi aisa hota hai? Comment karo"


def pz(key, who, avatar, color, q, hook, title, msgs, ans):
    chat(key, who, avatar, color, title, msgs, hook=hook, ans=ans, ask=PZ_ASK, line="pz")


pz("hi_pz_pyaas", "Family Group", "F", "group", "Paani peete hi mar jaati hai",
   "Paani peete hi mar jaati hai? Sirf 1% bata payenge :think:",
   "Paani peete hi mar jaati hai — kya hai? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Papa> Paheli: aisi kaunsi cheez hai jo paani peete hi mar jaati hai? :think:
<Bhaiya> Machhli?
<Papa> Machhli toh paani mein hi rehti hai :rofl:
<Didi> Mera phone. Kal paani mein gira tha :sweat:
> Papa ka diet plan :laugh:
<Papa> Sab galat!
<Mummy> Main bataun?
<Papa> Nahi! Pehle comment wale batayenge :eyes:
""", "Pyaas (thirst) 💧")

pz("hi_pz_17bhed", "Family Group", "F", "group", "17 bhed",
   "17 bhed thi, 9 ko chhod kar sab mar gayi. Kitni bachi? :think:",
   "17 bhed, 9 ko chhod kar sab mar gayi — kitni bachi? 🧠 Sirf 1% sahi | Paheli Chat", """
<Chachu> Sawal: kisan ke paas 17 bhed thi. 9 ko chhod kar sab mar gayi. Kitni bachi?
<Bhaiya> 8 :ok:
<Didi> 17 minus 9 = 8. Easy
<Chotu> Ek bhi nahi, kisan ne bech di :laugh:
<Chachu> Sab galat :rofl:
> Chachu, hint do
<Chachu> Sawal dhyan se padho :eyes:
""", "9 — «9 ko chhod kar sab mar gayi», yaani 9 zinda hain 🐑")

pz("hi_pz_28din", "Dost Log", "D", "group", "28 din",
   "Kaunse mahine mein 28 din hote hain? 99% galat bolte hain :think:",
   "Kaunse mahine mein 28 din hote hain? 99% galat bolte hain 🤔 | Paheli Chat", """
<Aman> Bata: kaunse mahine mein 28 din hote hain?
<Neha> February, obviously :smile:
<Sid> Leap year mein 29 :ok:
> Salary ke baad wala har mahina 28 din ka lagta hai :sweat:
<Aman> Teenon galat :rofl:
<Neha> Kaise galat?? February hi hai
<Aman> Soch ke batao. Comment wale jaldi batayenge :eyes:
""", "Har mahine mein — har mahine mein kam se kam 28 din hote hain 📅")

pz("hi_pz_anda", "Family Group", "F", "group", "Tootne ke baad kaam",
   "Aisi cheez jo tootne ke baad hi kaam aati hai? :think:",
   "Tootne ke baad hi kaam aati hai — kya hai? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Dadi> Bachcho, paheli: aisi cheez jo tootne ke baad hi kaam aati hai?
<Bhaiya> Dil :heart:
<Dadi> Filmy mat ban :angry:
<Didi> Neend? Tootne ke baad hi college jaate hain :sweat:
> Papa ka gussa :laugh:
<Papa> Main bhi group mein hoon :eyes:
<Dadi> Sab galat. Nashte mein roz khaate ho :smile:
""", "Anda (egg) 🥚")

pz("hi_pz_kanghi", "Dost Log", "D", "group", "Daant hain par kaat nahi sakti",
   "Daant hain par kaat nahi sakti — kya hai? :think:",
   "Daant hain par kaat nahi sakti — kya hai? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Neha> Paheli: daant hain par kaat nahi sakti. Kya hai?
<Sid> Meri dadi :laugh:
<Neha> Dadi ko bata dun? :eyes:
<Aman> Zipper?
<Neha> Close hai, par nahi
> Mera boss. Bas bhaunkta hai, kaat ta nahi :sweat:
<Neha> Roz subah sab use karte hain :smile:
""", "Kanghi (comb) 🪮")

pz("hi_pz_naam", "Family Group", "F", "group", "Aapki cheez",
   "Aapki cheez, par log aapse zyada use karte hain? :think:",
   "Aapki hai, par log aapse zyada use karte hain — kya hai? 🧠 | Paheli Chat", """
<Didi> Paheli: cheez aapki hai, par doosre log use aapse zyada use karte hain
<Bhaiya> Mera charger :angry:
<Mummy> Mera phone. Sab reels dekhte hain :sweat:
<Papa> Meri gaadi :ok:
> Didi ka wifi password :laugh:
<Didi> Sab galat! Abhi bhi sab use kar rahe ho :eyes:
""", "Aapka naam — log aapka naam aapse zyada bolte hain 😄")

pz("hi_pz_ganja", "Dost Log", "D", "group", "Baarish mein baal",
   "Baarish mein bina chhatri gaya, baal geele nahi hue. Kaise? :think:",
   "Bina chhatri baarish mein gaya, baal geele nahi hue — kaise? 🤔 | Paheli Chat", """
<Sid> Sawal: ek aadmi baarish mein bina chhatri ke chala. Uske baal geele nahi hue. Kaise?
<Aman> Raincoat pehna tha :ok:
<Sid> Nahi
<Neha> Ghar mein hi chal raha tha :laugh:
<Sid> Nahi, bahar tha
> Woh hero hai, baal slow motion mein sookh gaye :sweat:
<Sid> :rofl: Socho. Jawab bahut simple hai
""", "Uske sir pe baal hi nahi the — ganja tha 😄")

pz("hi_pz_goli", "Family Group", "F", "group", "3 goliyan",
   "3 goliyan, har aadhe ghante mein ek. Kitni der mein khatam? :think:",
   "3 goliyan, har aadhe ghante ek — kitni der mein khatam? 🧠 99% galat | Paheli Chat", """
<Mummy> Doctor ne 3 goliyan di. Bola har aadhe ghante mein ek lena
<Mummy> Kitni der mein khatam hongi?
<Bhaiya> Dedh ghanta :ok:
<Papa> 3 × 30 = 90 minute
<Didi> Mummy, aap goli lete hi kahan ho :eyes:
> Papa aur Bhaiya dono galat :laugh:
<Mummy> Beta tum bata do phir
> Pehle comment wale batayenge :smile:
""", "1 ghanta — pehli abhi, doosri 30 minute baad, teesri 60 minute baad 💊")

pz("hi_pz_behen", "Family Group", "F", "group", "5 behenein",
   "5 behenein, har ek ka 1 bhai. Total kitne bachche? :think:",
   "5 behenein, har behen ka 1 bhai — total kitne bachche? 🧠 | Paheli Chat", """
<Bua> Paheli: ek ghar mein 5 behenein hain. Har behen ka ek bhai hai. Total kitne bachche?
<Chotu> 10 :ok:
<Didi> 5 behen + 5 bhai = 10
<Bhaiya> Itne bachche? Ghar mein jagah kahan hai :sweat:
<Bua> Galat :rofl:
> Bua, aapka ghar hai kya? :laugh:
<Bua> Comment mein batao, 99% galat bolte hain :eyes:
""", "6 — paanchon behenon ka ek hi bhai hai 👨‍👧‍👧")

pz("hi_pz_haan", "Dost Log", "D", "group", "Kabhi haan nahi",
   "Aisa sawal jiska jawab kabhi «haan» nahi ho sakta? :think:",
   "Aisa sawal jiska jawab kabhi «haan» nahi ho sakta? 🤔 | Paheli Chat", """
<Aman> Paheli: aisa sawal batao jiska jawab kabhi «haan» nahi ho sakta
<Neha> «Kya tune padhai ki?» :laugh:
<Aman> Iska jawab kabhi kabhi haan hota hai
<Sid> «Udhaar wapas karega?» :sweat:
> «Exam easy tha?» :rofl:
<Aman> Sab galat. Raat ko 2 baje sabse poochte ho :eyes:
""", "«Kya tum so rahe ho?» — sota hua koi «haan» nahi bolta 😴")

pz("hi_pz_umar", "Family Group", "F", "group", "Upar jaati hai",
   "Upar jaati hai par kabhi neeche nahi aati? :think:",
   "Upar jaati hai par kabhi neeche nahi aati — kya hai? 🤔 | Paheli Chat", """
<Nani> Bachcho, paheli: upar jaati hai, par kabhi neeche nahi aati
<Chotu> Patang? :smile:
<Nani> Patang toh neeche aa jaati hai
<Didi> Petrol ka daam :sweat:
<Papa> :rofl:
> Nani, aapka gussa? :laugh:
<Nani> Mera gussa neeche aata hai, chappal ke saath :angry:
<Nani> Sahi jawab comment wale batayenge :eyes:
""", "Umar (age) 🎂")

pz("hi_pz_andhera", "Dost Log", "D", "group", "Jitna bada utna kam",
   "Jitni badi hoti hai, utni kam dikhti hai? :think:",
   "Jitni badi hoti hai, utni kam dikhti hai — kya hai? 🧠 | Paheli Chat", """
<Neha> Paheli: jitni badi hoti hai, utni kam dikhti hai. Kya hai?
<Sid> Meri salary. Badhti hai toh bhi dikhti nahi :sweat:
<Aman> Doori?
<Neha> Nahi
> Hostel ka khaana. Plate badi, khaana kam :laugh:
<Neha> :rofl: Galat. Raat ko light jaane par milti hai
""", "Andhera (darkness) 🌑")


def fun(key, who, avatar, color, hook, title, msgs):
    chat(key, who, avatar, color, title, msgs, hook=hook, ask=FUN_ASK, line="fun")


fun("hi_p_english", "Aman", "A", "frnd", "Iski English ka koi jawab nahi :rofl:",
    "Iski English ka koi jawab nahi 🤣 | Funny WhatsApp Chat", """
< Bro I am very much happy today
> Kyun?
< Because my mood is hungry :smile:
> Tu English mat bol bhai
< Why? I am speaking very fluently
> Google Translate ro raha hai :rofl:
""")

fun("hi_p_haal", "Sid", "S", "frnd", "Bhai se haal-chaal puchna galti hai :laugh:",
    "Bhai se haal-chaal puchna bhi galti hai 😂 | Funny WhatsApp Chat", """
> Aur bhai, kya haal hai?
< Hall mein baitha hoon
> Arre haal-chaal pucha
< Chaal bhi theek hai. Seedha chal raha hoon :smile:
> Main block kar raha hoon
< Block karne se pehle haal toh bata de apna :rofl:
""")

fun("hi_p_business", "Neha", "N", "sis", "Zero investment business idea :laugh:",
    "Zero investment wala business idea 💡😂 | Funny WhatsApp Chat", """
< Bhai, maine zero investment business soch liya
> Kya?
< Logon ko advice dungi
> Kaisi advice?
< Ki business mat karo, bahut risky hai :ok:
> Aur paise kaise kamayegi?
< Woh bhi advice ke saath sochungi :rofl:
""")

fun("hi_p_homework", "Class Group", "C", "group", "Homework na karne ka sabse solid bahana :laugh:",
    "Homework na karne ka sabse solid bahana 😂 | Funny WhatsApp Chat", """
<Sir> Kal kisne homework nahi kiya?
<Aman> Sir, maine kiya tha
<Sir> Toh dikhaya kyun nahi?
<Aman> Sir, aapne hi kaha tha
<Sir> Kya?
<Aman> «Ghar ko school mat banao» :smile:
<Sir> Kal parents ko lekar aana :angry:
""")

fun("hi_p_wifi_padhai", "Sid", "S", "frnd", "Exam ki taiyari, 2026 version :rofl:",
    "Exam ki taiyari ka naya tareeka 🤣 | Funny WhatsApp Chat", """
< Kal exam hai, kitna padha?
> Syllabus ka PDF download kar liya
< Phir?
> Phir so gaya
< Matlab padha nahi?
> Wifi raat bhar chala hai, kuch toh padh liya hoga :rofl:
""")

fun("hi_p_ny_shayari", "Aman", "A", "frnd", "Best friend ki New Year shayari :rofl:",
    "Best friend ki New Year shayari 🤣 Beizzati ho gayi | Funny WhatsApp Chat", """
< Bhai, New Year ki ek shayari suno
> Sunao :love:
< Saal badla, calendar badla
< Badal gaye log, badal gaye yaar
> Wah! Aage?
< Par tu nahi badla mere bhai
< Mere 500 rupaye abhi bhi udhaar :rofl:
""")

fun("hi_p_photogenic", "Neha", "N", "sis", "Behen ki tareef pe bharosa mat karna :rofl:",
    "Behen ki tareef pe bharosa mat karna 🤣 | Funny WhatsApp Chat", """
> Didi, nayi photo dekho :smile:
< Wah, tu toh bahut photogenic hai
> Sach mein? Thank you :love:
< Main camera ki baat kar rahi thi
> Matlab?
< Itna sab jhel ke bhi kharab nahi hua :rofl:
""")

fun("hi_p_savings", "Sid", "S", "frnd", "January se savings shuru :laugh:",
    "January se savings ka plan 😂 | Funny WhatsApp Chat", """
< Bhai, January se savings shuru
> Kitne bachane ka plan hai?
< Har mahine 5000
> Abhi tak kitne bachaye?
< Zero. Par plan bahut solid hai :ok:
> Aur party?
< Party toh plan ka hissa hai :rofl:
""")

fun("hi_p_lucky", "Aman", "A", "frnd", "Iska lucky number sunke has doge :rofl:",
    "Lucky number ka asli matlab 🤣 | Funny WhatsApp Chat", """
> Tera lucky number kya hai?
< 7 :smile:
> Kyun?
< Itne subjects mein back aayi hai
> Toh lucky kaise?
< Sabse zyada wahi number dikhta hai :rofl:
""")

fun("hi_p_treat", "Neha", "N", "sis", "Treat maangne wale dost ko tag karo :laugh:",
    "Treat maangne wale dost ko tag karo 😂 | Funny WhatsApp Chat", """
< Promotion hua? Treat kab de raha hai?
> Jab tu mera udhaar lautayegi
< Matlab kabhi nahi?
> Exactly :ok:
< Theek hai, main hi treat deti hoon
> Sach?
< Haan, tere paise se :rofl:
""")

fun("hi_p_gym_alarm", "Sid", "S", "frnd", "Kal se gym — har saal ka sabse bada jhooth :rofl:",
    "«Kal se gym» — saal ka sabse bada jhooth 🤣 | Funny WhatsApp Chat", """
< Kal subah 5 baje gym. Pakka
> Pakka?
< 100% pakka
> [call]
> 11 baje hain bhai, gym nahi aaya?
< Gym toh khula tha
< Meri aankh band thi :rofl:
""")

fun("hi_p_chai", "Aman", "A", "frnd", "Pehli baar chai banayi :sweat:",
    "Bhai ne pehli baar chai banayi 😅 | Funny WhatsApp Chat", """
< Bhai, maine pehli baar chai banayi :smile:
> Kaisi bani?
< Mummy ne ek ghoont piya
> Phir?
< Boli «beta, kal se padhai pe dhyan do» :rofl:
""")


def fam(key, who, avatar, color, hook, title, msgs, ask=FAM_ASK):
    chat(key, who, avatar, color, title, msgs, hook=hook, ask=ask, line="fam")


fam("hi_f_saas_remote", "Mummy ji", "M", "saas", "Saas ko gift mein kya chahiye? :laugh:",
    "Saasu Maa ko gift mein kya chahiye? 😂 | Desi Family Chat", """
< Bahu, serial mein bahu ne saas ko gift diya
> Mummy ji, aapko kya chahiye?
< Kuch nahi chahiye
> Phir bhi bataiye :smile:
< Bas remote
> Remote?
< Haan. 8 baje ke baad TV mera :ok:
""", ask="Aapki saas bhi aisi hain? Comment karo")

fam("hi_f_salary_cart", "Pati", "P", "husb", "Salary aayi aur gayi :sweat:",
    "Salary aayi aur gayi — kahan? 😅 | Desi Pati Patni Chat", """
> Salary aayi?
< Aayi aur chali gayi
> Kahan?
< Tumhare cart mein :sweat:
> Maine toh kuch order nahi kiya
< Abhi tak nahi. Cart dekh lo, mahina bhar ka plan hai :rofl:
""")

fam("hi_f_mummy_sweater", "Mummy", "M", "mom", "Jab mummy ko thand lagti hai :laugh:",
    "Jab Mummy ko thand lagti hai 😂 | Desi Family Chat", """
< Beta, sweater pehna?
> Mummy, 25 degree hai
< Toh?
> Garmi hai mummy
< Mujhe thand lag rahi hai
< Tum sweater pehno :ok:
""", ask="Aapki mummy bhi aisa karti hain? Comment karo")

fam("hi_f_shopping", "Biwi", "B", "wife", "«Sirf dekhne ja rahe hain» :rofl:",
    "Biwi: «Sirf dekhne ja rahe hain» 🤣 | Desi Pati Patni Chat", """
< Mall chal rahe hain. Sirf dekhne
> Pakka sirf dekhne?
< Haan, kuch nahi lenge :smile:
> [call]
< Gaadi lekar aa jao
> Kyun?
< Saaman zyada ho gaya :sweat:
""")

fam("hi_f_mausi_chai", "Mausi", "M", "aunt", "Mausi: «Bas chai pe aa jao» :laugh:",
    "Mausi: «Bas chai pe aa jao» 😂 | Desi Family Chat", """
< Beta, shaam ko aa jao. Bas chai pe
> Theek hai mausi, sirf chai
< Haan haan, sirf chai :smile:
> [photo]
> Mausi, ye kya hai??
< Chai ke saath thoda sa: samose, pakode, paneer, halwa, kheer
< Aur khana khaake jaana :love:
""", ask="Aapki mausi bhi aisi hain? Comment karo")

fam("hi_f_anniversary", "Biwi", "B", "wife", "Pati ko aaj ki date yaad hai? :sweat:",
    "Aaj kya date hai? Pati ka jawab 😅 | Desi Pati Patni Chat", """
< Aaj kya date hai?
> 25
< Aur?
> Salary aane mein 5 din :ok:
< Aur kuch?
> Hmm… Thursday?
< Anniversary hai!! :angry:
> Haan wahi bolne wala tha :sweat:
""")

fam("hi_f_shaadi_saree", "Mummy ji", "M", "saas", "Shaadi mein kya pehnogi? :laugh:",
    "Saas: «Shaadi mein woh saree mat pehnna» 😂 | Desi Family Chat", """
< Bahu, Sharma ji ki shaadi mein kya pehnogi?
> Laal saree, mummy ji :smile:
< Woh mat pehnna. Pichhli shaadi mein sabne dekhi thi
> Mummy ji, woh aapki saree thi
< …
< Phir toh zaroor pehnna. Bahut achhi lagti hai :love:
""", ask="Aapki saas bhi aisi hain? Comment karo")

fam("hi_f_heater", "Papa", "P", "dad", "Papa: «Heater kisne chalaya?» :rofl:",
    "Papa: «Heater kisne chalaya?» 🤣 | Desi Family Chat", """
< Heater kisne chalaya?
> Papa, bahut thand hai :sweat:
< Thand mein kambal hota hai
> Kambal mein bhi thand hai
< Toh do kambal lo
< Bijli ka bill tumhari pocket money se katega :ok:
""")

fam("hi_f_walk", "Mummy", "M", "mom", "Mummy ki morning walk :laugh:",
    "Mummy ki morning walk ka sach 😂 | Desi Family Chat", """
> Mummy, doctor ne walk bola tha. Ki?
< Haan, bahut chali :smile:
> Kitna?
< Fridge tak 15 baar
> Mummy!
< 15 baar fridge kholna bhi exercise hai :ok:
""", ask="Aapki mummy bhi aisi hain? Comment karo")

fam("hi_f_pati_cook", "Pati", "P", "husb", "Pati ne khana banaya :rofl:",
    "Biwi bimar, pati ne khana banaya 🤣 | Desi Pati Patni Chat", """
< Aaj tum aaram karo, khana main banaunga :love:
> Sach mein? Kya banaoge?
< Surprise hai
> [call]
< Khana aa gaya
> Itni jaldi?
< Online order bhi khana banana hi hai :ok:
""")

fam("hi_f_shaadi_kab", "Mummy", "M", "mom", "Mummy: «Shaadi kab karoge?» :laugh:",
    "Mummy: «Shaadi kab karoge?» 😂 | Desi Family Chat", """
< Beta, shaadi kab karoge?
> Mummy, pehle achhi job toh lag jaaye
< Job wali ladki dhoondh lenge
> Mummy!
< Woh kamayegi, tum ghar sambhalna :ok:
""", ask="Aapki mummy bhi yahi poochti hain? Comment karo")

fam("hi_f_saas_bahu_tv", "Family Group", "F", "group", "Ghar mein TV kiska? :rofl:",
    "8 baje TV kiska? Ghar ki jung 🤣 | Desi Family Group Chat", """
<Papa> 8 baje cricket hai
<Mummy> 8 baje mera serial hai
<Bhaiya> 8 baje mera match hai, PS5 pe
<Dadi> 8 baje mera bhajan
> Main kya karun?
<Papa> Tum padhai karo :ok:
""")

# ───────── 27.12.2026 (Михаил «делай»): линия «sw» — цепочка «глупый вопрос — ещё глупее ответ» ─────────
# Разбор канала: каждый ролик быстро останавливается, лайков и комментариев почти нет;
# у лидеров ниши самый сильный ролик — цепочка вопросов с дурацкими ответами («Aisa Sawal Kabhi Suna Hai?»).
# Неделю ставим её в слот 3 (22:00 IST) вместо пахели; пахели остаются в очереди за ней. В конце — призыв
# выбрать лучший ответ в комментариях.
SW_ASK = "Kaunsa jawab sabse best laga? Comment karo"   # эмодзи в этой строке рендер не рисует
NAMES.update({"Aman": (60, 110, 180), "Rahul": (200, 120, 60), "Neha": (190, 80, 110), "Sid": (70, 150, 80),
              "Sir": (120, 120, 140), "Bunty": (200, 120, 60)})


def sw(key, who, avatar, color, hook, title, msgs):
    chat(key, who, avatar, color, title, msgs, hook=hook, ask=SW_ASK, line="sw")


sw("hi_sw_sawal", "Homies", "H", "group", "Aisa sawal kabhi suna hai? :think:",
   "Aisa Sawal Kabhi Suna Hai? 😂 Last wala best | Funny WhatsApp Chat", """
<Aman> Sawal: koi 10 din bina soye kaise reh sakta hai?
<Rahul> Exam ke time :sweat:
<Aman> Raat ko so jaayega na :rofl:
<Neha> Meri baari: aisi kya cheez hai jo sirf badhti hai, kabhi ghatti nahi?
<Rahul> Mera wajan
<Neha> Umar, pagal :laugh:
<Sid> Last: kis mahine mein log sabse kam bolte hain?
<Rahul> Jis mahine result aata hai
<Sid> February. Sabse chhota hai :smile:
<Rahul> Tum log sawal nahi, beizzati pooch rahe ho :rofl:
""")

sw("hi_sw_haathi", "Bunty", "B", "frnd", "99% log 3rd sawal pe fail :think:",
   "Haathi fridge mein kaise jaayega? 🤯 99% fail | Funny WhatsApp Chat", """
> Bunty, haathi ko fridge mein kaise daaloge?
< Fridge kholo, haathi daalo, band karo :ok:
> Aur giraffe ko?
< Fridge kholo, haathi nikalo, giraffe daalo :smile:
> Jungle mein sher ki meeting hai. Kaun nahi aaya?
< Giraffe. Fridge mein band hai :rofl:
> Nadi mein magarmach hain. Paar kaise karoge?
< Tair ke. Saare magarmach meeting mein hain :laugh:
> Bhai tu toh genius nikla :eyes:
""")

sw("hi_sw_business", "Bunty", "B", "frnd", "Bunty ka billionaire idea :money:",
   "Bunty ka Billionaire Business Idea 💡😂 | Funny WhatsApp Chat", """
< Bhai, mere paas business idea hai :money:
> Bol
< Garmi mein baraf bechunga
> Aur sardi mein?
< Fridge mein rakh dunga, agli garmi tak :ok:
> Doosra idea?
< Chhatri ki dukaan. Baarish nahi hui toh "dhoop wali" bolke bechunga
> Teesra?
< Coaching kholunga: "Business kaise karein"
> Tera koi business chala hai?
< Nahi. Isliye toh coaching kholunga :rofl:
""")

sw("hi_sw_teacher", "Class 10-B", "C", "teacher", "Bunty ke jawab sun ke Sir pagal :rofl:",
   "Paani ka formula? Bunty: H I J K L M N O 😂 | Funny WhatsApp Chat", """
<Sir> Bunty, paani ka formula batao
<Bunty> H I J K L M N O
<Sir> Ye kya hai?
<Bunty> Aapne hi kaha tha "H to O" :smile:
<Sir> 1 kele ke 3 tukde, 2 kele ke 6. Toh 5 kele ke?
<Bunty> Fruit chaat, sir :laugh:
<Sir> Kal school kyun nahi aaye?
<Bunty> Aapne kaha tha "kal aana". Main aaj aa gaya :ok:
<Sir> Class se bahar jao!
<Bunty> Group se kaise jaun sir? Admin toh aap ho :rofl:
""")

sw("hi_sw_mummy", "Mummy", "M", "mom", "Mummy ne 1 doodh manga… :eyes:",
   "Mummy ne 1 doodh manga… beta 6 le aaya 😂 | Funny WhatsApp Chat", """
< Beta, ek doodh ka packet lana. Ande mil jaayein toh 6 le aana
> Le aaya mummy :ok:
< 6 doodh ke packet?? :angry:
> Ande mil gaye the na :smile:
< Achha, bartan dho de
> Dho diye
< Plate pe toh masala laga hai
> Aapne dhone ko kaha tha, saaf karne ko nahi :rofl:
< Ruk, tere Papa ko bolti hoon :angry:
> Papa ne hi sikhaya hai :eyes:
""")

sw("hi_sw_interview", "HR", "H", "teacher", "Interview mein aise jawab :eyes:",
   "Interview mein aise jawab 💀 Salary 15 hazaar | Funny WhatsApp Chat", """
< Apni ek kamzori batao
> Main bahut sach bolta hoon
< Ye kamzori nahi hai
> Mujhe farak nahi padta aap kya sochte ho :smile:
< 5 saal baad khud ko kahan dekhte ho?
> Aapki kursi pe :ok:
< Salary kitni chahiye?
> Aap kitna doge?
< 15 hazaar
> Theek hai. Kaam bhi 15 hazaar jitna hi karunga :rofl:
""")

sw("hi_sw_seedha", "Rahul", "R", "frnd", "Dost se seedha jawab mile toh batana :laugh:",
   "Dost se ek bhi seedha jawab nahi milta 😂 | Funny WhatsApp Chat", """
> Kahan hai?
< Duniya mein
> Arre kis jagah?
< Apni jagah pe :smile:
> Kya kar raha hai?
< Saans le raha hoon
> Khana khaya?
< Haan, muh se :ok:
> Kal exam hai, yaad hai?
< Ab yaad dila diya… neend udd gayi :sweat:
""")

sw("hi_sw_chotu", "Chotu", "C", "kid", "Chhote bhai ke sawal :think:",
   "Chhote bhai ke sawal, Didi ka dimag kharab 🤯 | Funny WhatsApp Chat", """
< Didi, machhli paani mein kyun rehti hai?
> Wahi uska ghar hai
< Toh usse pyaas lagti hai? :think:
> Pata nahi
< Sab "good night" bolte hain. Raat good kab hoti hai?
> So ja Chotu
< Last: main padhke bada aadmi bana, toh chhota kaun rahega? :think:
> So ja, warna Mummy ko bolti hoon :angry:
< Toh mera jawab? :eyes:
""")

H72_LINES = {1: [k for k in CHATS if CHATS[k].get("line") == "fam"],
             2: [k for k in CHATS if CHATS[k].get("line") == "fun" and k != "hi_p_ny_shayari"],   # шаяри — 31.12
             3: [k for k in CHATS if CHATS[k].get("line") == "sw"]          # 27.12: сначала цепочки,
                + [k for k in CHATS if CHATS[k].get("line") == "pz"]}         # потом пахели


YOUNG = ["hi_y_bhaiya", "hi_y_goa", "hi_y_syllabus", "hi_y_notes", "hi_y_udhaar", "hi_y_fees", "hi_y_late",
         "hi_y_project", "hi_y_dp", "hi_y_kuchnahi", "hi_y_pass", "hi_y_mess", "hi_y_proxy", "hi_y_sir",
         "hi_y_contacts", "hi_y_gym", "hi_y_sister", "hi_y_hotspot", "hi_y_ex", "hi_y_class_group", "hi_y_samosa",
         "hi_y_breakup", "hi_y_alarm", "hi_y_diet", "hi_y_tukka", "hi_y_rizz", "hi_y_maggi", "hi_y_story",
         "hi_y_shaadi", "hi_y_photo", "hi_y_cricket", "hi_y_seen", "hi_y_bike", "hi_y_gift", "hi_y_online",
         "hi_y_haircut", "hi_y_bday_party", "hi_y_library", "hi_y_chai", "hi_y_mummy_online", "hi_y_crush_seat"]

SEASON = {"hi_p_ny_shayari": "2026-12-31", "hi_y_ny_party": "2026-12-31", "hi_xmas_dadi": "2026-12-25", "hi_ny_resolution": "2026-12-31", "hi_ny_mummy": "2026-12-31",
          "hi_ny_papa": "2027-01-01", "hi_lohri": "2027-01-13", "hi_patang": "2027-01-14",
          "hi_republic_speech": "2027-01-26", "hi_valentine_papa": "2027-02-14", "hi_womensday": "2027-03-08"}


# 13.12.2026, «да» Михаила («переделай для их аудитории, чтобы в другую мы не попадали»): узнаваемо индийские
# темы (сас, Sharma ji, Maggi, бабушки, праздники, еда) YouTube показывает в основном Индии и Пакистану,
# а общие (кондиционер, голосовое, покупки) — другим странам, где хинглиш не понимают.
# Поэтому общие темы — в конец очереди. Названия: «Desi …» вместо «Family WhatsApp Chat».
LATER = ['hi_biwi_lastseen', 'hi_group_photo', 'hi_biwi_aajkyahai', 'hi_mummy_storage', 'hi_papa_gym',
         'hi_mummy_reel', 'hi_papa_selfie', 'hi_mummy_5min', 'hi_pati_dinner', 'hi_mummy_sheru', 'hi_papa_status',
         'hi_mummy_raat1', 'hi_mummy_sheesha', 'hi_biwi_5min', 'hi_mummy_contact', 'hi_didi_result',
         'hi_mummy_monday', 'hi_papa_pocket', 'hi_pati_mummyjaisa', 'hi_group_wifi', 'hi_mummy_dp', 'hi_papa_car',
         'hi_bhai_chocolate', 'hi_papa_font', 'hi_group_trip', 'hi_mummy_party', 'hi_papa_chashma', 'hi_mummy_jeans',
         'hi_group_naam', 'hi_mummy_educational', 'hi_mummy_coupon', 'hi_biwi_gym', 'hi_papa_share',
         'hi_mummy_settle', 'hi_mummy_class', 'hi_biwi_kuchnahi', 'hi_papa_netflix', 'hi_mummy_iphone',
         'hi_mummy_haircut', 'hi_biwi_meeting', 'hi_didi_photo', 'hi_mummy_goa', 'hi_papa_parking',
         'hi_mummy_pattern', 'hi_group_bathroom', 'hi_papa_bday', 'hi_mummy_licence', 'hi_biwi_ac',
         'hi_mummy_remote', 'hi_papa_iloveyou', 'hi_group_maths', 'hi_mummy_lastseen', 'hi_bhai_scratch',
         'hi_biwi_cart', 'hi_papa_retire', 'hi_papa_atm', 'hi_group_chhutti', 'hi_bhai_kdrama', 'hi_papa_sale',
         'hi_mummy_sweater', 'hi_biwi_photo', 'hi_group_surprise', 'hi_mummy_icecream', 'hi_biwi_movie',
         'hi_papa_dietcoke', 'hi_papa_data', 'hi_mummy_canteen', 'hi_biwi_sunday', 'hi_mummy_gamer', 'hi_group_cake',
         'hi_papa_baal', 'hi_biwi_coffee', 'hi_mummy_charger', 'hi_papa_weather', 'hi_mummy_screentime',
         'hi_papa_sim', 'hi_mummy_status', 'hi_papa_tie', 'hi_biwi_shirt', 'hi_mummy_handwriting', 'hi_bhai_udhaar',
         'hi_papa_golu', 'hi_biwi_alarm', 'hi_bhai_haircut_mummy', 'hi_mummy_gol', 'hi_papa_lift', 'hi_papa_quiz',
         'hi_biwi_weekend', 'hi_papa_shoes', 'hi_mummy_light', 'hi_papa_fan', 'hi_group_pet', 'hi_mummy_chocolate',
         'hi_biwi_naam', 'hi_papa_cheque', 'hi_group_blackout', 'hi_papa_reunion', 'hi_mummy_baatein',
         'hi_biwi_tareef', 'hi_papa_photo_studio', 'hi_papa_dog_walk', 'hi_mummy_kapde', 'hi_biwi_anniversary_gift',
         'hi_group_last']

# Прошедшие праздники (Дивали, Дхантерас, Ракхи) — в самый конец, не в декабре.
OFFSEASON = ['hi_mummy_safai', 'hi_group_diwali', 'hi_biwi_dhanteras', 'hi_didi_rakhi']

SUFFIX = {"Family WhatsApp Chat": "Desi Family Chat", "Family Chat": "Desi Family Chat",
          "Family Group Chat": "Desi Family Group Chat", "Husband Wife WhatsApp Chat": "Desi Pati Patni Chat",
          "Husband Wife Chat": "Desi Pati Patni Chat"}
for _c in CHATS.values():
    _h, _sep, _suf = _c["title"].partition(" | ")
    if _suf in SUFFIX:
        _c["title"] = f"{_h} | {SUFFIX[_suf]}"


def _order():
    import datetime as _dt
    late = set(LATER) | set(OFFSEASON)
    base = ([k for k in CHATS if k not in SEASON and k not in late] + [k for k in LATER if k in CHATS]
            + [k for k in OFFSEASON if k in CHATS])
    # 18.12.2026: после уже выложенных — новые с Dadi вперемешку с прежними «старшие и телефон», потом остальное
    pri, a, b = [], [k for k in NEW_1812 if k in base], [k for k in OLD_1812 if k in base]
    while a or b:
        pri += a[:2] + b[:1]
        a, b = a[2:], b[1:]
    done = [k for k in DONE_1812 if k in base]
    # 20.12.2026: «Yaari Chat» — молодёжные вперёд всех невыложенных; семейные — запас после них
    young = [k for k in YOUNG if k in base]
    base = done + young + pri + [k for k in base if k not in done and k not in pri and k not in young]
    for k, d in sorted(SEASON.items(), key=lambda kv: kv[1]):
        pos = 3 * (_dt.date.fromisoformat(d) - _dt.date(2026, 12, 9)).days + 1
        base.insert(min(pos, len(base)), k)
    return base


ORDER = _order()
assert len(ORDER) == len(set(ORDER)) == len(CHATS)

# ───────── 31.12.2026 (Михаил: «пополни на 30 дней»; разбор: лучше всех — молодёжь и друзья: «Passed by 1 mark»,
# «новая DP», «English», «kuch nahi hua»; в семье — пати-патни, мама, тётя, свекровь; Dadi проваливается).
# +30 fam, +30 fun, +15 sw, +15 pz. Кто пишет — понятно с первой реплики; время суток — по тексту.
fam("hi_f2_mummy_maths", "Mummy", "M", "mom", "Mummy ka maths alag hi level ka hai :laugh:",
    "Mummy ka maths alag hi level ka hai 😂 | Desi Family Chat", """
< Beta 10 roti bana di hain
> Mummy main 4 hi khaunga
< Theek hai, 4 tum, baaki 6 bhi tum :smile:
> Ye kaunsa maths hai?
< Mummy wala :love:
""")

fam("hi_f2_papa_ac", "Papa", "P", "dad", "Papa aur AC ka 24 degree :angry:",
    "Papa aur AC ka 24 degree 🥵 | Desi Family Chat", """
< AC kisne 18 pe kiya?
> Pata nahi Papa
< Bill aayega toh pata chal jayega :angry:
> Main toh room mein bhi nahi tha
< Remote tumhare takiye ke neeche kya kar raha hai? :eyes:
""")

fam("hi_f2_biwi_5min", "Biwi", "B", "wife", "Biwi ka '5 minute mein ready' :sweat:",
    "Biwi: «Bas 5 minute mein ready» 😅 | Desi Pati Patni Chat", """
> Kitni der? Shaadi 8 baje hai
< Bas 5 minute
> Ek ghanta ho gaya :sweat:
< Haan toh 5 minute ho gaye, ab dupatta choose kar rahi hoon
> Dulha-dulhan chale gaye honeymoon pe :rofl:
""")

fam("hi_f2_mausi_shaadi", "Mausi", "M", "aunt", "Mausi ka pehla sawal hamesha yahi :laugh:",
    "Mausi: «Shaadi kab kar rahe ho?» 😂 | Desi Family Chat", """
< Beta kaise ho?
> Badhiya Mausi
< Job lag gayi?
> Haan
< Toh shaadi kab?
> Mausi, job kal hi lagi hai :sweat:
< Toh rishta aaj hi dekhte hain :love:
""")

fam("hi_f2_saas_recipe", "Mummy ji", "M", "saas", "Saasu Maa ne recipe bheji :eyes:",
    "Saasu Maa ki 'secret recipe' 😂 | Desi Family Chat", """
< Bahu, mere wale rajma ki recipe bhej rahi hoon
> Thank you Mummy ji :love:
< Rajma, pyaaz, tamatar, masala
> Kitna masala?
< Andaaze se
> Kitna andaaza?
< Jitna mera hota hai :smile:
""")

fam("hi_f2_bhaiya_bike", "Bhaiya", "B", "bro", "Bhaiya ki bike kisne li? :angry:",
    "Bhaiya ki bike kisne li? 🏍️ | Desi Family Chat", """
< Meri bike kahan hai?
> Mujhe kya pata
< Petrol khatam hai aur seat pe tera helmet hai :angry:
> Helmet ne li hogi bike
""")

fam("hi_f2_mummy_online", "Mummy", "M", "mom", "Mummy ne raat 2 baje online dekh liya :eyes:",
    "Mummy ne raat 2 baje online dekh liya 👀 | Desi Family Chat", """
< Kal raat 2 baje online kyun the?
> Padhai kar raha tha Mummy
< Kaunsi padhai mein reels aati hain? :eyes:
> Science ki
< Toh aaj phone science teacher ke paas rahega :angry:
""")

fam("hi_f2_pati_shopping", "Pati", "P", "husb", "Pati ka 'sirf ek cheez lena hai' :sweat:",
    "Pati: «Sirf ek cheez leni hai» 😂 | Desi Pati Patni Chat", """
< Mall mein ho?
> Haan, bas ek cheez leni hai
< 3 ghante ho gaye
> Ek cheez dhoondh rahi hoon
< Kaunsi?
> Yaad nahi aa rahi :sweat:
""")

fam("hi_f2_papa_wifi", "Papa", "P", "dad", "Papa ne Wi-Fi ka password badal diya :rofl:",
    "Papa ne Wi-Fi password badal diya 😂 | Desi Family Chat", """
< Wi-Fi ka password badal diya hai
> Kyun Papa?
< Naya password hai: "pehle room saaf karo"
> Spaces ke saath?
< Pehle room saaf karo :rofl:
""")

fam("hi_f2_mummy_tiffin", "Mummy", "M", "mom", "Tiffin wapas khaali aaya… par kaise? :think:",
    "Tiffin wapas khaali aaya 🤔 | Desi Family Chat", """
< Tiffin poora khaya?
> Haan Mummy, ek ek daana
< Toh Golu ki mummy kyun bol rahi hai Golu ne do tiffin khaye? :eyes:
> Wo… sharing is caring :love:
""")

fam("hi_f2_chachi_result", "Chachi", "C", "aunt", "Chachi ko result sabse pehle chahiye :laugh:",
    "Chachi ko result sabse pehle chahiye 😂 | Desi Family Chat", """
< Beta result aaya?
> Haan Chachi
< Kitne percent?
> 85
< Sharma ji ke bete ke 92 aaye :smile:
> Sharma ji ka beta mere saath hi tuition jaata hai
< Toh tumne kya kiya tuition mein? :eyes:
""")

fam("hi_f2_biwi_tareef", "Biwi", "B", "wife", "Biwi ne nayi saree mein photo bheji :eyes:",
    "Biwi: «Main kaisi lag rahi hoon?» 😅 | Desi Pati Patni Chat", """
< Nayi saree mein photo bheji hai, kaisi lag rahi hoon?
> Achhi
< Bas achhi? :angry:
> Bahut achhi
< Pehle kyun nahi bola?
> Network slow tha :sweat:
""")

fam("hi_f2_papa_cricket", "Papa", "P", "dad", "Papa ka cricket aur Mummy ka serial :rofl:",
    "Papa ka cricket vs Mummy ka serial 📺 | Desi Family Chat", """
< Beta TV ka remote kahan hai?
> Mummy ke paas
< Match ka last over hai!
> Serial ka bhi last scene hai
< Mera match 3 saal baad aata hai kya? :angry:
> Unka serial 3 saal se chal raha hai :rofl:
""")

fam("hi_f2_mummy_jacket", "Mummy", "M", "mom", "Mummy ki jacket wali chinta :love:",
    "Mummy aur jacket wali chinta 🧥 | Desi Family Chat", """
< Jacket pehni?
> Haan Mummy
< Topi?
> Haan
< Muffler?
> Mummy main Goa mein hoon :sweat:
< Goa mein thand nahi lagti kya? :love:
""")

fam("hi_f2_saas_tv", "Mummy ji", "M", "saas", "Saasu Maa aur naya smart TV :laugh:",
    "Saasu Maa aur naya smart TV 😂 | Desi Family Chat", """
< Bahu ye TV mujhse baat kar raha hai
> Mummy ji, wo voice remote hai
< Maine bas 'purane gaane' bola, isne 50 gaane chala diye :eyes:
> Toh sun lijiye :smile:
""")

fam("hi_f2_bhai_chocolate", "Chhota Bhai", "C", "bro", "Chhote bhai ne meri chocolate kha li :angry:",
    "Chhote bhai ne meri chocolate kha li 🍫 | Desi Family Chat", """
> Fridge mein meri chocolate thi, kisne khayi?
< Mujhe nahi pata
> Tere munh pe chocolate lagi hai :angry:
< Wo toh lipstick hai
> Tu 8 saal ka hai :rofl:
""")

fam("hi_f2_pati_cooking", "Pati", "P", "husb", "Pati ne pehli baar khana banaya :sweat:",
    "Pati ne pehli baar khana banaya 🍳 | Desi Pati Patni Chat", """
< Aaj dinner main banaunga :love:
> Sach mein? Kya bana rahe ho?
< Pulao
> Waah!
< Thodi der baad: order kar lo, rice ne gas pe protest kar diya :sweat:
""")

fam("hi_f2_mummy_insta", "Mummy", "M", "mom", "Mummy ne Instagram pe comment kar diya :eyes:",
    "Mummy ne mere post pe comment kar diya 😳 | Desi Family Chat", """
< Beta tumhari photo pe comment kiya hai
> Mummy kya likha?
< "Khana time pe khaya karo, patle ho gaye ho"
> Sab dost dekh rahe hain :sweat:
< Toh dost bhi khana khaya karein :love:
""")

fam("hi_f2_papa_petrol", "Papa", "P", "dad", "Papa ki car le gaye… petrol ka meter dekha :rofl:",
    "Papa ki car le gaye… aur petrol? ⛽ | Desi Family Chat", """
< Car kal tum le gaye the?
> Haan, bas market tak
< Market 5 km hai. Petrol 50 km ka gaya :eyes:
> Market door shift ho gaya hoga
""")

fam("hi_f2_didi_makeup", "Didi", "D", "sister", "Didi ka makeup kisne use kiya? :angry:",
    "Didi ka makeup kisne use kiya? 💄 | Desi Family Chat", """
< Meri lipstick toot kaise gayi?
> Pata nahi Didi
< Pinky ke chehre pe meri lipstick hai
> Pinky ne khud lagayi
< Pinky 3 saal ki hai :angry:
""")

fam("hi_f2_biwi_kuchnahi", "Biwi", "B", "wife", "Biwi: 'Mujhe kuch nahi chahiye' :think:",
    "Biwi: «Mujhe kuch nahi chahiye» 🤔 | Desi Pati Patni Chat", """
> Anniversary pe kya chahiye?
< Kuch nahi
> Pakka?
< Haan
> Theek hai
< "Theek hai" matlab? Tum sach mein kuch nahi loge? :angry:
""")

fam("hi_f2_mummy_kapde", "Mummy", "M", "mom", "Mummy ne kapde fold karne ko bola :sweat:",
    "Mummy ne kapde fold karne ko bola 👕 | Desi Family Chat", """
< Kapde fold kiye?
> Haan, almari mein rakh diye
< Almari khol ke dekhu?
> Nahi nahi Mummy, kholna mat
< Kyun?
> Sab gir jayenge :sweat:
""")

fam("hi_f2_papa_sms", "Papa", "P", "dad", "Papa ko bank ka SMS aaya :eyes:",
    "Papa ko bank ka SMS aaya 😳 | Desi Family Chat", """
< 2000 rupay kahan gaye?
> Kaunse?
< Mere account se. Message aaya hai: "Gaming store"
> Wo… educational game tha Papa
< Kaunsi class mein PUBG padhate hain? :angry:
""")

fam("hi_f2_saas_aloo", "Mummy ji", "M", "saas", "Saasu Maa: 'Namak thoda kam tha' :laugh:",
    "Saasu Maa: «Namak thoda kam tha» 😅 | Desi Family Chat", """
< Bahu, aloo ki sabzi achhi thi
> Thank you Mummy ji :love:
< Bas namak thoda kam tha
< Aur mirchi thodi zyada
< Aur aloo thode kachche
> Toh achhi kya thi?
< Tumhari koshish :smile:
""")

fam("hi_f2_bhaiya_exam", "Bhaiya", "B", "bro", "Bhaiya ne exam ki tips di :rofl:",
    "Bhaiya ki exam tips 📚 | Desi Family Chat", """
> Bhaiya kal exam hai, koi tip?
< Raat bhar mat padhna
> Achha
< Subah 4 baje utho
> Phir?
< Phir sochna raat bhar kyun nahi padha :rofl:
""")

fam("hi_f2_mummy_guest", "Mummy", "M", "mom", "Mehmaan aa rahe hain — Mummy ka emergency message :sweat:",
    "Mummy: «Mehmaan aa rahe hain!» 🏃 | Desi Family Chat", """
< Jaldi ghar aao, mehmaan aa rahe hain!
> Kaun?
< Verma Aunty
> Kab?
< 10 minute mein. Aur aate hue doodh, samose, mithai aur ek naya parda le aana :sweat:
""")

fam("hi_f2_pati_cricket_match", "Pati", "P", "husb", "Pati office mein 'meeting' mein hain :eyes:",
    "Pati: «Meeting mein hoon» 👀 | Desi Pati Patni Chat", """
> Call kyun nahi utha rahe?
< Meeting mein hoon
> Kaunsi meeting?
< Bahut important
> Peeche se "SIXER!" kyun aa raha hai? :eyes:
""")

fam("hi_f2_mummy_bday", "Mummy", "M", "mom", "Mummy ka birthday aur papa ka gift :laugh:",
    "Papa ne Mummy ko birthday pe kya diya? 🎁 | Desi Family Chat", """
> Mummy Papa ne birthday pe kya diya?
< Pressure cooker
> Papa!!
< Wo bole: tumhe kitchen mein madad chahiye thi :angry:
> Aapne kya kaha?
< Main kal unke birthday pe jhaadu dungi — ghar saaf karne mein madad ke liye :smile:
""")

fam("hi_f2_nana_video", "Nanaji", "N", "grandpa", "Nanaji ka pehla video call :rofl:",
    "Nanaji ka pehla video call 📱 | Desi Family Chat", """
< Beta kaise ho? Dikh rahe ho?
> Nanaji mujhe sirf aapki chhat dikh rahi hai
< Ab?
> Ab aapka kaan
< Ab?
> Ab Nani aapko phone ulta pakadna sikha rahi hain :rofl:
""")

fam("hi_f2_biwi_gym", "Biwi", "B", "wife", "Biwi ne gym join kiya :laugh:",
    "Biwi ne gym join kiya 💪 | Desi Pati Patni Chat", """
< Aaj se gym shuru!
> Waah
< Ek ghanta kiya
> Kya kiya?
< Trainer se baat ki, photo khinchi, smoothie pi :love:
> Workout?
< Kal se :smile:
""")

fun("hi_p2_attendance", "Rahul", "R", "frnd", "Attendance ke liye proxy maangna :sweat:",
    "Bhai proxy laga de please 😭 | Funny WhatsApp Chat", """
< Bhai aaj proxy laga dena
> Theek hai
< Roll number 23 hai
> Sir ne aaj sabka naam leke dekha
< Phir?
> Tera naam liya toh main bhi khada hua aur tu bhi khada tha… peeche ki bench pe :rofl:
""")

fun("hi_p2_maggi_fund", "Hostel Group", "H", "group", "Hostel ka 10 rupay ka contribution :money:",
    "Hostel mein 10 rupay ka contribution 😂 | Funny WhatsApp Chat", """
<Aman> Sab 10-10 rupay do, raat ko party hai
<Rohit> Kis cheez ki?
<Aman> Chai aur biscuit ki
<Neha> 10 rupay mein party?
<Aman> Haan, biscuit mere paas pehle se hain :smile:
""")

fun("hi_p2_crush_seen", "Sid", "S", "frnd", "Crush ne seen karke chhod diya :sweat:",
    "Crush ne seen karke chhod diya 💀 | Funny WhatsApp Chat", """
> Bhai maine usko "hi" bheja
< Phir?
> Seen kar liya
< Reply?
> Nahi. 3 ghante ho gaye
< Bhai shayad wo abhi tak soch rahi hai "hi" ka matlab :rofl:
""")

fun("hi_p2_borrow_charger", "Aman", "A", "frnd", "Dost ne charger 'thodi der' ke liye liya :angry:",
    "Dost ne charger thodi der ke liye liya 🔌 | Funny WhatsApp Chat", """
> Bhai mera charger wapas de
< Kaunsa charger?
> Jo tune "5 minute" ke liye liya tha
< Kab?
> Pichhle saal Holi pe :angry:
""")

fun("hi_p2_selfie", "Neha", "N", "frnd", "Group selfie mein sirf ek ka chehra achha :angry:",
    "Group selfie mein sirf uska chehra achha aaya 😤 | Funny WhatsApp Chat", """
< Kal ki group photo daal di Insta pe :love:
> Meri aankhein band hain usme :angry:
< Par main achhi lag rahi hoon :smile:
> Aur Rahul aadha cut gaya hai
< Wo toh pehle se aadha hai :rofl:
""")

fun("hi_p2_trip_plan", "College Group", "C", "group", "Trip plan ka sach :rofl:",
    "Har trip plan ka asli sach 😂 | Funny WhatsApp Chat", """
<Rohit> Is weekend Manali chalein?
<Aman> Haan pakka!
<Neha> Main bhi!
<Rohit> Toh 2000-2000 bhejo
<Rohit> Hello?
<Rohit> Sab online hain, reply koi nahi :sweat:
""")

fun("hi_p2_exam_tomorrow", "Rahul", "R", "frnd", "Exam se ek raat pehle :sweat:",
    "Exam se ek raat pehle ka haal 💀 | Funny WhatsApp Chat", """
< Bhai kitna padha?
> Syllabus dekh liya
< Bas?
> Haan, aur dekh ke dar gaya :sweat:
< Main toh abhi tak book dhoondh raha hoon :rofl:
""")

fun("hi_p2_gym_bro", "Vicky", "V", "frnd", "Dost ka gym ka pehla din :laugh:",
    "Dost ka gym mein pehla din 💪 | Funny WhatsApp Chat", """
< Bhai aaj gym gaya!
> Kya kiya?
< Sabse pehle selfie
> Phir?
< Phir protein shake
> Workout?
< Bhai pehle din itna hi hota hai :smile:
""")

fun("hi_p2_late_reply", "Aman", "A", "frnd", "Dost ka 'abhi aaya' :eyes:",
    "Dost: «Bas 2 minute mein aaya» 👀 | Funny WhatsApp Chat", """
> Kahan hai? Movie shuru hone wali hai
< Bas 2 minute
> Interval ho gaya :angry:
< Bas nikal raha hoon
> Nikal raha hai?? Tu abhi ghar pe hai? :angry:
""")

fun("hi_p2_new_shoes", "Sid", "S", "frnd", "Dost ne naye joote dikhaye :rofl:",
    "Dost ke naye joote — original ya? 👟 | Funny WhatsApp Chat", """
< Naye joote liye bhai, original hain
> Kitne ke?
< 500 ke
> 500 mein original?? :eyes:
< Haan, original 500 wale :smile:
""")

fun("hi_p2_salary", "Rohit", "R", "frnd", "Pehli salary ka plan :money:",
    "Pehli salary aayi aur… 💸 | Funny WhatsApp Chat", """
< Bhai pehli salary aa gayi :money:
> Party kab?
< Pehle EMI, phone ka bill, rent, udhaar
> Phir?
< Phir agle mahine ka intezaar :sweat:
""")

fun("hi_p2_class_group", "Class Group", "C", "group", "Class group mein galti se voice note :sweat:",
    "Class group mein galti se gaana bhej diya 😳 | Funny WhatsApp Chat", """
<Ma'am> Kal assignment submit karna hai
<Aman> [voice: 0:45]
<Rohit> Bhai tune gaana gaa ke bheja hai :rofl:
<Aman> Delete kaise karte hain??
<Ma'am> Achha gaate ho. Assignment bhi gaa ke submit karna :smile:
""")

fun("hi_p2_lift", "Neha", "N", "frnd", "Dost ne 'lift' maangi :laugh:",
    "Dost ne lift maangi 🛵 | Funny WhatsApp Chat", """
< Bhai college tak lift de dega?
> Haan, kahan hai tu?
< Tere ghar ke neeche
> Main toh college pahunch gaya :sweat:
< Toh wapas aa ja, abhi 10 minute hain :smile:
""")

fun("hi_p2_birthday_wish", "Rahul", "R", "frnd", "Dost ka birthday wish 12 baje :rofl:",
    "Raat 12 baje ka birthday wish 🎂 | Funny WhatsApp Chat", """
< Happy birthday bhai!!! :cake:
> Thanks bhai :love:
< Party kab?
> Bhai mera birthday kal tha :sweat:
< Toh advance mein agle saal ka :smile:
""")

fun("hi_p2_cheat_sheet", "Vicky", "V", "frnd", "Exam mein dost ka 'help' :eyes:",
    "Exam hall mein dost ki help 😂 | Funny WhatsApp Chat", """
> Bhai exam mein tune answer dikhaya tha
< Haan
> Mere bhi same answers aaye hain
< Toh?
> Sir bol rahe hain naam bhi same likha hai :rofl:
""")

fun("hi_p2_diet", "Neha", "N", "frnd", "Dost ki diet ka pehla din :laugh:",
    "Dost ki diet — Day 1 🥗 | Funny WhatsApp Chat", """
< Aaj se diet shuru!
> Lunch mein kya khaya?
< Salad
> Aur?
< Salad ke saath 2 samose, taaki salad akela feel na kare :smile:
""")

fun("hi_p2_room_rent", "Roommate", "R", "bro", "Roommate ka rent wala bahana :sweat:",
    "Roommate aur rent ka bahana 🏠 | Funny WhatsApp Chat", """
> Bhai rent kal dena hai
< Haan bhai, salary aate hi
> Kab aayegi?
< Pehle job lagegi, phir :sweat:
""")

fun("hi_p2_online_class", "Aman", "A", "frnd", "Online class mein camera on :rofl:",
    "Online class mein camera on reh gaya 💀 | Funny WhatsApp Chat", """
< Bhai class mein tera camera on tha
> Toh?
< Tu so raha tha
> Sir ne kuch bola?
< Sir ne sabko bola "isko mat uthana, sapne mein padh raha hai" :rofl:
""")

fun("hi_p2_ex_number", "Sid", "S", "frnd", "Dost ne ex ka number delete kiya… sort of :eyes:",
    "Dost ne ex ka number delete kar diya… 👀 | Funny WhatsApp Chat", """
< Bhai maine uska number delete kar diya :sweat:
> Shabash!
< Par number yaad hai
> Toh?
< Toh "Mat karna call" naam se save kar liya :rofl:
""")

fun("hi_p2_cricket_team", "Gully Team", "G", "group", "Gully cricket ke rules :laugh:",
    "Gully cricket ke rules 🏏 | Funny WhatsApp Chat", """
<Rohit> Shaam ko match?
<Aman> Haan, par bat mera hai toh pehli batting meri
<Vicky> Ball meri hai toh main out nahi hounga
<Neha> Aur main umpire, kyunki ghar mera hai :smile:
<Rohit> Toh khelega kaun? :rofl:
""")

fun("hi_p2_assignment", "Rahul", "R", "frnd", "Assignment copy karne ka shortcut :sweat:",
    "Assignment copy karne ka shortcut 📝 | Funny WhatsApp Chat", """
< Bhai assignment bhej de
> Bhej diya, thoda change kar lena
< Kar diya
> Kya change kiya?
< Apna naam :smile:
> Mera naam toh upar bhi tha :sweat:
""")

fun("hi_p2_free_food", "College Group", "C", "group", "Free khana sunte hi :rofl:",
    "Free khana sunte hi pura group online 😂 | Funny WhatsApp Chat", """
<Neha> Kal seminar hai, attendance zaroori
<Neha> Hello?
<Neha> Waise lunch free hai
<Aman> Main aa raha hoon!
<Rohit> Main bhi!
<Vicky> Kaunsa seminar? Kaunsa topic? Kitne baje khana? :smile:
""")

fun("hi_p2_bike_ride", "Vicky", "V", "frnd", "Dost ki nayi bike ka pehla ride :laugh:",
    "Dost ki nayi bike 🏍️ | Funny WhatsApp Chat", """
< Nayi bike le li bhai :love:
> Ride kab?
< Abhi aa raha hoon tere ghar
> Itni der kyun lagi?
< Bike start karna YouTube se seekh raha tha :sweat:
""")

fun("hi_p2_seen_zone", "Neha", "N", "frnd", "Best friend ne reply nahi kiya :angry:",
    "Best friend ka 'busy tha' 😤 | Funny WhatsApp Chat", """
> Kal reply kyun nahi kiya?
< Busy thi yaar
> Busy thi aur 14 stories daali? :angry:
< Wo bhi busy hokar daali thi :smile:
""")

fun("hi_p2_teacher_call", "Rohit", "R", "frnd", "Sir ne ghar pe phone kar diya :sweat:",
    "Sir ne ghar pe phone kar diya 💀 | Funny WhatsApp Chat", """
< Bhai sir ne aaj ghar pe call kiya
> Kya bola?
< "Aapka beta class mein bahut active hai"
> Achhi baat hai na
< Bhai unhone "active" mein jokes bhi gin liye :sweat:
""")

fun("hi_p2_friend_cooking", "Roommate", "R", "bro", "Roommate ne chai banayi :rofl:",
    "Roommate ne pehli baar chai banayi ☕ | Funny WhatsApp Chat", """
< Bhai chai bana di :love:
> Waah!
< Bas cheeni ki jagah namak daal diya
> Toh?
< Toh ab ye "namkeen chai" hai, naya flavour :smile:
""")

fun("hi_p2_marks_mummy", "Aman", "A", "frnd", "Marks ghar pe kaise bataun? :sweat:",
    "Marks ghar pe kaise bataun? 😭 | Funny WhatsApp Chat", """
< Bhai 40 aaye hain, ghar pe kya bolu?
> Bol de out of 50
< Out of 100 hai
> Bol de class mein sabse "unique" aaye :rofl:
""")

fun("hi_p2_splitting_bill", "College Group", "C", "group", "Bill split karte waqt dosti ka test :money:",
    "Bill split karte waqt asli dost pata chalte hain 💸 | Funny WhatsApp Chat", """
<Rohit> Bill 1200 aaya, 4 log, 300-300
<Aman> Maine sirf cold drink pi thi
<Vicky> Maine sirf fries khaye
<Neha> Maine sirf photo khinchi :smile:
<Rohit> Toh pizza kisne khaya? :angry:
""")

sw("hi_sw2_kyun", "Bunty", "B", "frnd", "Bunty ke jawab sunke dimaag ghoom jayega :think:",
   "Bunty ke jawab sunke dimaag ghoom jayega 🤯 | Funny WhatsApp Chat", """
> Bunty, train late kyun hoti hai?
< Kyunki wo hamesha peeche se aati hai :smile:
> Machhar sirf raat ko kyun kaatte hain?
< Din mein unki class hoti hai :rofl:
> Aur school Monday ko kyun khulta hai?
< Taaki Sunday ko achha lage :love:
""")

sw("hi_sw2_doctor", "Bunty", "B", "frnd", "Bunty doctor bana toh :rofl:",
   "Agar Bunty doctor ban jaye 🩺😂 | Funny WhatsApp Chat", """
> Bunty, sar dard ho toh kya karein?
< Sar mat lagao kahin :smile:
> Neend nahi aati toh?
< Exam ki book khol lo, 2 minute mein so jaoge :rofl:
> Aur pet dard?
< Mummy ko mat batana ki bahar ka khaya :sweat:
""")

sw("hi_sw2_teacher", "Class Group", "C", "group", "Sir ke sawal, class ke jawab :laugh:",
   "Sir ke sawal, class ke jawab 😂 Last wala best | Funny WhatsApp Chat", """
<Sir> Batao, sabse bada ocean kaunsa hai?
<Bunty> WhatsApp ka class group, sir :smile:
<Sir> Hum saans kyun lete hain?
<Pinky> Kyunki chhodne ke baad wapas chahiye hoti hai :rofl:
<Sir> Light ki speed kya hai?
<Bunty> Bill bharne se pehle ki :sweat:
""")

sw("hi_sw2_job", "Bunty", "B", "frnd", "Bunty ka job interview :eyes:",
   "Bunty ka job interview 💼😂 | Funny WhatsApp Chat", """
> Bunty, interview mein kya pucha?
< Aapki sabse badi kamzori?
> Tune kya kaha?
< Imaandari
> Ye kamzori kaise hai?
< Unhone bhi yahi pucha. Maine kaha: mujhe parwah nahi aap kya sochte ho :rofl:
""")

sw("hi_sw2_maths", "Bunty", "B", "frnd", "Bunty ka maths :think:",
   "Bunty ka maths — 99% log fail 🤯 | Funny WhatsApp Chat", """
> Bunty, 5 aam the, 3 kha liye, kitne bache?
< 5
> Kaise?
< Baaki 2 aur jo pet mein hain 3 — sab mere hain :smile:
> 10 log 10 din mein deewar banate hain, 20 log?
< 0 din. Deewar pehle se bani hai :rofl:
""")

sw("hi_sw2_aliens", "Homies", "H", "group", "Agar aliens aa gaye toh :rofl:",
   "Agar aliens aa gaye toh group kya karega? 👽😂 | Funny WhatsApp Chat", """
<Aman> Agar kal aliens aa gaye toh?
<Bunty> Unse pehla sawal: Wi-Fi password kya hai?
<Neha> Main unke saath selfie lungi :love:
<Rohit> Main unhe Sharma ji ke bete se milaunga, wo sab jaanta hai :rofl:
<Bunty> Aur Mummy unse puchegi: khana khaya? :smile:
""")

sw("hi_sw2_animals", "Bunty", "B", "frnd", "Janwaron pe Bunty ka gyaan :laugh:",
   "Bunty ka janwaron pe gyaan 🐘😂 | Funny WhatsApp Chat", """
> Bunty, giraffe ki gardan lambi kyun hoti hai?
< Kyunki uska sir upar hai :smile:
> Machhli kyun nahi bolti?
< Paani mein phone nahi chalta :rofl:
> Aur ullu raat ko kyun jaagta hai?
< Uske bhi exam hain :sweat:
""")

sw("hi_sw2_future", "Bunty", "B", "frnd", "Bunty 2050 mein :think:",
   "2050 mein duniya kaisi hogi? Bunty ka jawab 😂 | Funny WhatsApp Chat", """
> Bunty, 2050 mein kya hoga?
< Robot hamara homework karenge
> Aur hum?
< Hum robot ka homework check karenge :smile:
> Aur gaadi?
< Udegi. Phir bhi traffic hoga :rofl:
""")

sw("hi_sw2_cricket", "Homies", "H", "group", "Cricket pe group ke gyaani :laugh:",
   "Cricket pe group ke gyaani 🏏😂 | Funny WhatsApp Chat", """
<Rohit> Sawal: cricket mein sabse mushkil kya hai?
<Bunty> Mummy se 5 minute aur maangna :sweat:
<Aman> Ball padosi ke ghar se lana :rofl:
<Neha> Batting dene wale ko out bolna :smile:
<Bunty> Aur jiska bat hai, use out karna :angry:
""")

sw("hi_sw2_superpower", "Homies", "H", "group", "Ek superpower milegi toh :think:",
   "Ek superpower milegi toh kya loge? 🦸 Last wala best | Funny WhatsApp Chat", """
<Aman> Ek superpower milegi toh kya loge?
<Neha> Udna, traffic se bachne ke liye
<Rohit> Ghayab hona, exam se bachne ke liye :smile:
<Bunty> Mummy ka "abhi aati hoon" samajhna — kitne minute ka hota hai :rofl:
""")

sw("hi_sw2_geography", "Bunty", "B", "frnd", "Bunty ka geography :rofl:",
   "Bunty ka geography 🌍😂 | Funny WhatsApp Chat", """
> Bunty, sooraj kahan se nikalta hai?
< Purab se
> Aur doobta kahan hai?
< Jahan main subah uthta hoon, wahan kabhi nahi dekha :sweat:
> Sabse thandi jagah?
< Mummy ka fridge, jahan meri ice cream hoti hai :smile:
""")

sw("hi_sw2_shaadi", "Bunty", "B", "frnd", "Shaadi pe Bunty ke sawal :eyes:",
   "Shaadi mein khana pehle ya photo? Bunty ka jawab 😂 | Funny WhatsApp Chat", """
> Bunty, shaadi mein sabse pehle kya karte hain?
< Khane ka counter dhoondhte hain :smile:
> Phir?
< Mithai wala counter
> Dulha-dulhan se milte nahi?
< Wo photo mein dikh jaate hain :rofl:
""")

sw("hi_sw2_history", "Class Group", "C", "group", "History class ke jawab :rofl:",
   "History class mein Bunty ke jawab 📜😂 | Funny WhatsApp Chat", """
<Ma'am> Taj Mahal kisne banwaya?
<Bunty> Mistriyon ne, ma'am :smile:
<Ma'am> Pehla insaan chaand pe kab gaya?
<Bunty> Jab main paida bhi nahi hua tha, isliye mujhe nahi pata :sweat:
<Ma'am> Bunty, kal se pehli bench pe baithna :angry:
""")

sw("hi_sw2_phone", "Bunty", "B", "frnd", "Phone ke bina Bunty :sweat:",
   "Phone ke bina ek din? Bunty ka jawab 📵😂 | Funny WhatsApp Chat", """
> Bunty, ek din phone ke bina reh sakta hai?
< Haan
> Sach mein?
< Haan, raat bhar charge pe lagake so jaata hoon :smile:
> Wo toh raat hai
< Raat bhi toh din ka hissa hai :rofl:
""")

sw("hi_sw2_weather", "Bunty", "B", "frnd", "Mausam pe Bunty ka gyaan :laugh:",
   "Mausam pe Bunty ka gyaan 🌧️😂 | Funny WhatsApp Chat", """
> Bunty, baarish kyun hoti hai?
< Kyunki badal ko bhi kabhi rona aata hai :sweat:
> Aur thand mein dhoop achhi kyun lagti hai?
< Kyunki wo free hai :smile:
> Aur garmi mein?
< Bijli ka bill dekh ke :rofl:
""")

pz("hi_pz2_ghadi", "Family Group", "F", "group", "Haath hain par kuch pakad nahi sakti",
   "Haath hain par kuch pakad nahi sakti? Sirf 1% bata payenge :think:",
   "Haath hain par kuch pakad nahi sakti — kya hai? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Papa> Paheli: haath hain par kuch pakad nahi sakti, chehra hai par muskura nahi sakti :think:
<Bhaiya> Mera boss
<Didi> Gudiya?
<Papa> Gudiya muskura sakti hai :rofl:
> Papa ka diet plan :laugh:
<Papa> Sab galat! Comment wale batayenge :eyes:
""", "Ghadi (clock) 🕰️")

pz("hi_pz2_ande", "Family Group", "F", "group", "Todne se pehle use karna padta hai",
   "Aisi cheez jo use karne se pehle todni padti hai? :think:",
   "Use karne se pehle todna padta hai — kya hai? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Papa> Paheli: aisi kaunsi cheez hai jise use karne se pehle todna padta hai? :think:
<Chhotu> Mera gullak :money:
<Mummy> Gullak toh baad mein todte ho :angry:
<Didi> Rishte?
<Papa> Galat! Comment mein batao :eyes:
""", "Anda (egg) 🥚")

pz("hi_pz2_naam", "Family Group", "F", "group", "Tumhari hai par doosre zyada use karte hain",
   "Cheez tumhari hai par doosre zyada use karte hain? :think:",
   "Tumhari cheez, par doosre zyada use karte hain — kya? 🤔 | Paheli Chat", """
<Papa> Paheli: cheez tumhari hai, par doosre log use zyada use karte hain :think:
<Bhaiya> Mera charger :angry:
<Didi> Meri lipstick
<Mummy> Mera phone, sab game khelte hain :sweat:
<Papa> Sab galat! Comment wale batayenge :eyes:
""", "Tumhara naam (your name) 📛")

pz("hi_pz2_sadak", "Family Group", "F", "group", "Chalti hai par pair nahi",
   "Shehar se shehar jaati hai par hilti nahi? :think:",
   "Ek shehar se doosre shehar jaati hai par hilti nahi 🤔 Sirf 1% | Paheli Chat", """
<Papa> Paheli: ek shehar se doosre shehar tak jaati hai, par apni jagah se hilti nahi :think:
<Chhotu> Train!
<Papa> Train toh hilti hai :rofl:
<Didi> Bus?
<Bhaiya> Mera WhatsApp forward
<Papa> Sab galat! Comment mein batao :eyes:
""", "Sadak (road) 🛣️")

pz("hi_pz2_chhaya", "Family Group", "F", "group", "Din mein saath, raat mein gayab",
   "Din bhar saath chalti hai, raat ko gayab? :think:",
   "Din bhar saath, raat ko gayab — kaun? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Papa> Paheli: din bhar tumhare saath chalti hai, raat hote hi gayab ho jaati hai :think:
<Bhaiya> Meri girlfriend :sweat:
<Mummy> Tumhari koi girlfriend nahi :angry:
<Didi> Neend?
<Papa> Galat! Comment wale batayenge :eyes:
""", "Parchhai (shadow) 🌑")

pz("hi_pz2_sui", "Family Group", "F", "group", "Ek aankh hai par dekh nahi sakti",
   "Ek aankh hai par dekh nahi sakti? :think:",
   "Ek aankh hai par dekh nahi sakti — kya hai? 🤔 Sirf 1% | Paheli Chat", """
<Papa> Paheli: ek aankh hai, par kuch dekh nahi sakti :think:
<Chhotu> Samudri daaku!
<Papa> Wo dekh sakta hai :rofl:
<Didi> Camera?
<Mummy> Main jaanti hoon, roz use karti hoon :smile:
<Papa> Mummy chup! Comment wale batayenge :eyes:
""", "Sui (needle) 🪡")

pz("hi_pz2_tauliya", "Family Group", "F", "group", "Jitna sukhati hai utni geeli",
   "Jitna sukhati hai, utna khud geela hota hai? :think:",
   "Jitna sukhata hai utna geela — kya hai? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Papa> Paheli: jitna doosron ko sukhata hai, utna khud geela hota jaata hai :think:
<Bhaiya> Sooraj?
<Papa> Sooraj kab geela hua :rofl:
<Didi> Hair dryer?
<Papa> Galat! Comment mein batao :eyes:
""", "Tauliya (towel) 🧺")

pz("hi_pz2_seedhi", "Family Group", "F", "group", "Upar neeche jaati hai par hilti nahi",
   "Upar-neeche jaati hai par apni jagah se hilti nahi? :think:",
   "Upar-neeche jaati hai par hilti nahi 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Papa> Paheli: upar bhi jaati hai, neeche bhi, par apni jagah se hilti nahi :think:
<Chhotu> Lift!
<Papa> Lift toh hilti hai :rofl:
<Didi> Petrol ke daam :sweat:
<Papa> Haha, par galat! Comment wale batayenge :eyes:
""", "Seedhi (stairs) 🪜")

pz("hi_pz2_bhavishya", "Family Group", "F", "group", "Hamesha aage, kabhi aata nahi",
   "Hamesha aane wala, par kabhi aata nahi? :think:",
   "Hamesha aane wala par kabhi aata nahi — kya? 🤔 | Paheli Chat", """
<Papa> Paheli: hamesha aane wala hai, par kabhi aata nahi :think:
<Bhaiya> Meri salary increment :sweat:
<Didi> Bhaiya ki shaadi :rofl:
<Bhaiya> Didi!! :angry:
<Papa> Dono galat! Comment mein batao :eyes:
""", "Kal (tomorrow) 📅")

pz("hi_pz2_dant", "Family Group", "F", "group", "32 sipahi, ek laal raani",
   "32 sipahi ek laal raani ke saath? :think:",
   "32 sipahi aur ek laal raani — kya hai? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Papa> Paheli: 32 safed sipahi aur beech mein ek laal raani :think:
<Chhotu> Chess!
<Papa> Chess mein 32 safed nahi hote :rofl:
<Didi> Cricket team?
<Mummy> Mujhe pata hai, roz brush karti hoon :smile:
<Papa> Mummy! Comment wale batayenge :eyes:
""", "Daant aur jeebh (teeth and tongue) 🦷")

pz("hi_pz2_baadal", "Family Group", "F", "group", "Bina pankh udta hai, bina aankh rota hai",
   "Bina pankh udta hai, bina aankh rota hai? :think:",
   "Bina pankh udta, bina aankh rota — kya? 🤔 Sirf 1% | Paheli Chat", """
<Papa> Paheli: bina pankh ke udta hai, bina aankh ke rota hai :think:
<Bhaiya> Mera result :sweat:
<Didi> Patang?
<Papa> Patang roti nahi :rofl:
<Papa> Galat! Comment wale batayenge :eyes:
""", "Baadal (cloud) ☁️")

pz("hi_pz2_raaz", "Family Group", "F", "group", "Batate hi khatam ho jaata hai",
   "Aisi cheez jo batate hi khatam ho jaati hai? :think:",
   "Batate hi khatam ho jaata hai — kya? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Papa> Paheli: aisi cheez jo kisi ko batate hi khatam ho jaati hai :think:
<Chhotu> Chocolate, agar Didi ko batao :angry:
<Didi> Haha sahi bola
<Mummy> Bhaiya ki pocket money?
<Papa> Galat! Comment mein batao :eyes:
""", "Raaz (secret) 🤫")

pz("hi_pz2_moombatti", "Family Group", "F", "group", "Jitni lambi, utni jaldi nahi; jalte hi chhoti",
   "Jalte hi chhoti hoti jaati hai? :think:",
   "Jalte hi chhoti hoti jaati hai — kya hai? 🤔 Sirf 1% | Paheli Chat", """
<Papa> Paheli: jab tak jalti hai, roshni deti hai aur chhoti hoti jaati hai :think:
<Bhaiya> Meri salary :sweat:
<Didi> Bulb?
<Papa> Bulb chhota nahi hota :rofl:
<Papa> Galat! Comment wale batayenge :eyes:
""", "Mombatti (candle) 🕯️")

pz("hi_pz2_chaabi", "Family Group", "F", "group", "Taala kholti hai par khud nahi khulti",
   "Bahut saare darwaaze kholti hai, par khud ek bhi nahi? :think:",
   "Darwaaze kholti hai par khud nahi khulti 🤔 Sirf 1% | Paheli Chat", """
<Papa> Paheli: bahut saare darwaaze khol deti hai, par khud ek kamra bhi nahi rakhti :think:
<Chhotu> Watchman!
<Papa> Watchman ka kamra hota hai :rofl:
<Didi> Password?
<Papa> Galat! Comment mein batao :eyes:
""", "Chaabi (key) 🔑")

pz("hi_pz2_umar", "Family Group", "F", "group", "Badhti hai par kabhi ghatti nahi",
   "Hamesha badhti hai, kabhi ghatti nahi? :think:",
   "Hamesha badhti, kabhi ghatti nahi — kya? 🤔 Sirf 1% bata payenge | Paheli Chat", """
<Papa> Paheli: hamesha badhti hai, kabhi ghatti nahi :think:
<Bhaiya> Mehngaai :money:
<Mummy> Papa ka pet :rofl:
<Papa> Arre! Dono galat :angry:
<Papa> Comment wale batayenge :eyes:
""", "Umar (age) 🎂")

fun("hi_p2_wrong_group", "Family Group", "F", "group", "Galti se family group mein bhej diya :sweat:",
    "Plan galti se family group mein bhej diya 💀 | Funny WhatsApp Chat", """
> Bhai aaj 10 baje nikalte hain, ghar pe bolunga library ja raha hoon :smile:
<Mummy> Library raat 10 baje khulti hai?
<Papa> Hum bhi chalenge library :eyes:
<Didi> Main popcorn laungi :rofl:
> Wo… galat group tha
""")

fun("hi_p2_haircut", "Sid", "S", "frnd", "Nayi haircut pe dost ka review :rofl:",
    "Nayi haircut pe dost ka review 💇 | Funny WhatsApp Chat", """
< Bhai nayi haircut karwayi :love:
> Kitne ki?
< 500 ki
> Aur baal kitne bache?
< Thode se :sweat:
> Bhai 500 mein toh pura sir saaf ho jaata, discount ke saath :rofl:
""")

# время по сюжету (зрители замечают несовпадение часов в чате)
CHATS["hi_p2_birthday_wish"]["at"] = (0, 1)
CHATS["hi_f2_biwi_5min"].update(at=(19, 2), jumps={2: 58})
CHATS["hi_f2_pati_shopping"].update(at=(15, 10), jumps={2: 170})
CHATS["hi_p2_late_reply"].update(at=(18, 20), jumps={2: 70})
CHATS["hi_p2_trip_plan"]["jumps"] = {4: 25}
CHATS["hi_p2_wrong_group"]["at"] = (19, 40)

_NEW_3112 = [k for k in CHATS if k.startswith(("hi_f2_", "hi_p2_", "hi_sw2_", "hi_pz2_"))]
_sw_old = [k for k in CHATS if CHATS[k].get("line") == "sw" and k not in _NEW_3112]
_sw_new = [k for k in _NEW_3112 if CHATS[k].get("line") == "sw"]
_pz_all = [k for k in CHATS if CHATS[k].get("line") == "pz"]          # старые пахели, потом новые
_mix3 = []
while _sw_new or _pz_all:                                               # цепочка, пахели, цепочка…
    if _sw_new:
        _mix3.append(_sw_new.pop(0))
    if _pz_all:
        _mix3.append(_pz_all.pop(0))
H72_LINES = {1: [k for k in CHATS if CHATS[k].get("line") == "fam"],
             2: [k for k in CHATS if CHATS[k].get("line") == "fun" and k != "hi_p_ny_shayari"],
             3: _sw_old + _mix3}
ORDER = ORDER + [k for k in _NEW_3112 if k not in ORDER]
assert len(ORDER) == len(set(ORDER)) == len(CHATS), "очередь 31.12"
