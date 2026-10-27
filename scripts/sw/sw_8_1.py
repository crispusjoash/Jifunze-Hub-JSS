"""Kiswahili Gredi ya 9: Mada 8 Misukosuko ya Kijamii"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "8-1", "Misukosuko ya Kijamii"
KIQ = ["Ni lini tunatumia mbinu za kushawishi katika mazungumzo?", "Je, mashairi huelezaje misukosuko ya kijamii?", "Je, mabano na kistari kifupi hutumiwa wapi?", "Ni vitu gani hupatana katika ngeli ya U-ZI na YA-YA?"]
OUT = [("a", "Kuzungumza kwa kushawishi kwa kuzingatia mbinu za ushawishi"), ("b", "Kusoma shairi kuhusu misukosuko ya kijamii kwa kina"), ("c", "Kutumia mabano na kistari kifupi ipasavyo katika maandishi"), ("d", "Kutumia ngeli za U-ZI na YA-YA na kufanya upatanisho wa kisarufi")]
GLOSS = [("Misukosuko ya kijamii", "Matatizo yanayoikumba jamii, kama uraibu wa dawa za kulevya, njaa na ukosefu wa ajira."), ("Kushawishi", "Kumfanya mtu akubali wazo lako kwa hoja na maneno ya busara."), ("Mabano", "Alama ( ) inayotumika kufungia maelezo ya ziada."), ("Kistari kifupi", "Alama ( - ) inayotumika kuunganisha maneno au kugawa neno mwishoni mwa mstari."), ("Ngeli", "Makundi ya nomino kulingana na upatanisho wa kisarufi."),
         ("Upatanisho wa kisarufi", "Mpangilio wa viambishi vinavyolingana na ngeli ya nomino."), ("Uraibu", "Kuzoea kitu kibaya hadi kushindwa kukiacha."), ("Hoja", "Wazo linalotolewa kuunga mkono jambo.")]

T = [
 dict(name="Uzungumzaji wa Kushawishi",
  beats=[("Kushawishi ni kumfanya msikilizaji akubali wazo lako. Mbinu za kushawishi ni kutoa hoja zenye ushahidi, kutumia mifano, kuuliza maswali ya balagha, kutumia lugha ya heshima, kuonyesha hisia zinazofaa na kurudia ujumbe mkuu ili ukumbukwe.", "Mbinu za ushawishi", ["hoja zenye ushahidi", "mifano na maswali ya balagha", "lugha ya heshima", "kurudia ujumbe mkuu"]),
         ("Unapowashawishi vijana waepuke dawa za kulevya, anza kwa kuvutia usikivu, toa hoja tatu, jibu pingamizi, kisha utoe wito wa kuchukua hatua. Tumia sauti wazi, tazama wasikilizaji na usimame vizuri.", "Kuzungumza kwa kushawishi", ["vutia usikivu", "toa hoja tatu", "jibu pingamizi", "toa wito wa kuchukua hatua"])],
  prac=[("order", "Panga hatua za hotuba ya kushawishi", ["Vutia usikivu", "Toa hoja zenye ushahidi", "Jibu pingamizi", "Toa wito wa kuchukua hatua"]),
        ("act", "Shawishi darasa", "Shawishi wenzako waepuke dawa za kulevya.", ["Andika hoja tatu.", "Tumia mfano mmoja.", "Uliza swali la balagha.", "Toa wito mwishoni."])],
  rev=("ul", "Ni lini tunatumia mbinu za kushawishi katika mazungumzo?", ["Tunapotaka mtu <b>akubali</b> wazo letu.", "Mbinu: <b>hoja</b> zenye ushahidi, mifano na maswali ya balagha.", "Tumia lugha ya heshima na hisia zinazofaa.", "Toa <b>wito</b> wa kuchukua hatua."], True),
  ex=("Taja mbinu mbili za kushawishi. (alama 2)", "Kutoa hoja zenye ushahidi na kutumia mifano."),
  quiz=[("m", "Kushawishi ni:", "kumfanya mtu akubali wazo", ["kumchukia mtu", "kumpiga mtu", "kumkimbia mtu"]), ("m", "Mbinu ya kushawishi ni:", "kutoa hoja zenye ushahidi", ["kupiga kelele", "kutukana", "kunyamaza"]), ("t", "Wito wa kuchukua hatua ni sehemu ya hotuba ya kushawishi.", True)]),
 dict(name="Kusoma kwa Kina: Ushairi",
  beats=[("Mashairi ya misukosuko ya kijamii huelezea matatizo kama umaskini, ukosefu wa ajira na uraibu. Mshairi hutumia taswira, tashbihi, sitiari na takriri kuonyesha ukubwa wa tatizo na kuvutia hisia za msomaji.", "Mashairi ya jamii", ["matatizo ya jamii", "taswira na tashbihi", "sitiari na takriri", "huvutia hisia za msomaji"]),
         ("Unaposoma, tambua mada, ujumbe, toni ya mshairi, mtindo na maudhui. Jadili funzo: jamii inapaswa kushirikiana kutatua matatizo, na mtu mmoja mmoja ana wajibu wake. Linganisha shairi na hali ya jamii yako.", "Kuchambua shairi", ["mada na ujumbe", "toni na mtindo", "funzo la shairi", "linganisha na jamii yako"])],
  prac=[("match", "Unganisha kipengele na maana yake", [("Takriri", "Kurudia neno au mstari"), ("Taswira", "Picha ya akilini"), ("Toni", "Hisia za mshairi"), ("Maudhui", "Yaliyomo katika shairi")]),
        ("act", "Chambua shairi", "Soma shairi kuhusu tatizo la jamii na ulichambue.", ["Tambua mada.", "Eleza ujumbe.", "Taja tamathali moja.", "Eleza funzo."])],
  rev=("ul", "Je, mashairi huelezaje misukosuko ya kijamii?", ["Kwa <b>taswira</b>, tashbihi, sitiari na <b>takriri</b>.", "Kwa kuonyesha <b>matatizo</b> ya jamii.", "Kwa kutoa <b>funzo</b> na wito wa mabadiliko."], True),
  ex=("Takriri ni nini? (alama 1)", "Kurudia neno au mstari."),
  quiz=[("m", "Takriri ni:", "kurudia neno au mstari", ["kuchora", "kuhesabu", "kuruka"]), ("m", "Mashairi ya jamii huangazia:", "matatizo ya jamii", ["hesabu", "ramani", "michezo pekee"]), ("t", "Shairi linaweza kutoa wito wa mabadiliko.", True)]),
 dict(name="Viakifishi: Mabano na Kistari Kifupi",
  beats=[("Mabano ( ) hufungia maelezo ya ziada au ufafanuzi, kama majina kamili ya vifupisho, au maneno yasiyo ya lazima. Mfano: Tume ya Kuajiri Walimu (TSC) iliajiri walimu. Mwalimu (aliyestaafu) alitembelea shule.", "Mabano", ["maelezo ya ziada", "ufafanuzi wa kifupisho", "Tume (TSC)", "maneno yasiyo ya lazima"]),
         ("Kistari kifupi ( - ) hutumika kuunganisha maneno mawili, kama mama-lishe na kiongozi-mwanafunzi, na kugawa neno mwishoni mwa mstari kwa silabi. Mfano: Kuna vyama vya kijamii: vya wakulima, vya wafanyabiashara na vya vijana-wanawake.", "Kistari kifupi", ["kuunganisha maneno", "kugawa neno kwa silabi", "mama-lishe", "kiongozi-mwanafunzi"])],
  prac=[("sort", "Je, mfano huu unatumia mabano au kistari kifupi?", [("m", "Mabano"), ("k", "Kistari kifupi")], [("Wizara ya Elimu (MoE)", "m"), ("Mama-lishe", "k"), ("Mwalimu (mstaafu)", "m"), ("Mwanafunzi-kiongozi", "k")]),
        ("act", "Weka viakifishi", "Andika sentensi tatu zenye mabano na kistari kifupi.", ["Andika sentensi yenye mabano.", "Andika sentensi yenye kistari kifupi.", "Msomee mwenzako."])],
  rev=("tb", "Je, mabano na kistari kifupi hutumiwa wapi?", ["Alama", "Matumizi"], [["Mabano ( )", "Maelezo ya ziada, ufafanuzi wa vifupisho"], ["Kistari kifupi ( - )", "Kuunganisha maneno, kugawa neno kwa silabi"]], True),
  ex=("Andika sentensi moja yenye mabano. (alama 2)", "Mwalimu (aliyestaafu) alitutembelea."),
  quiz=[("m", "Alama ( ) huitwa:", "mabano", ["kistari", "koloni", "nukta"]), ("m", "Kistari kifupi hutumika:", "kuunganisha maneno", ["kuuliza", "kuita", "kumaliza sentensi"]), ("t", "Mabano hufungia maelezo ya ziada.", True)]),
 dict(name="Ngeli na Upatanisho wa Kisarufi: U-ZI na YA-YA",
  beats=[("Ngeli ya U-ZI ina nomino zenye umoja U- na wingi ZI-: ufunguo-funguo, ubao-mbao, uso-nyuso, ukuta-kuta, ua-nyua. Upatanisho: Ubao mmoja uko ukutani; mbao mbili ziko ukutani. Kiambishi cha umoja ni u-, wingi ni zi-.", "Ngeli ya U-ZI", ["umoja: u-", "wingi: zi-", "ubao mmoja, mbao mbili", "ukuta mrefu, kuta ndefu"]),
         ("Ngeli ya YA-YA ina nomino za wingi pekee, mara nyingi vitu visivyohesabika: maji, mafuta, maziwa, mavi, mate, matunda. Upatanisho: Maji haya ni safi; yamechemka. Kiambishi cha kuonyesha ni ya-.", "Ngeli ya YA-YA", ["maji, mafuta, maziwa", "wingi pekee", "maji haya ni safi", "kiambishi: ya-"])],
  prac=[("sort", "Je, nomino hii ni ya ngeli ya U-ZI au ya YA-YA?", [("u", "U-ZI"), ("y", "YA-YA")], [("Ubao", "u"), ("Maji", "y"), ("Ukuta", "u"), ("Maziwa", "y"), ("Uso", "u"), ("Mafuta", "y")]),
        ("match", "Kamilisha sentensi", [("Maji ___ ni safi", "haya"), ("Ubao ___ umevunjika", "huu"), ("Maziwa ___ yamechemka", "hayo"), ("Ukuta ___ mrefu", "ule")])],
  rev=("tb", "Ni vitu gani hupatana katika ngeli ya U-ZI na YA-YA?", ["Ngeli", "Mifano na upatanisho"], [["U-ZI", "ubao-mbao; ubao huu, mbao hizi"], ["YA-YA", "maji, mafuta; maji haya yamechemka"]], True),
  ex=("Andika wingi wa ubao. (alama 1)", "Mbao."),
  quiz=[("m", "Wingi wa ubao ni:", "mbao", ["ubao", "maubao", "vibao"]), ("m", "Ngeli ya maji ni:", "YA-YA", ["U-ZI", "A-WA", "KI-VI"]), ("t", "Maji haya ni sentensi yenye upatanisho wa YA-YA.", True)]),
]
GAME = [("Kumfanya mtu akubali wazo lako", "kushawishi"), ("Alama ( )", "mabano"), ("Kundi la nomino", "ngeli"), ("Kurudia neno katika shairi", "takriri")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
