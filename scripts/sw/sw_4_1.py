"""Kiswahili Gredi ya 9: Mada 4 Utunzaji wa Maliasili"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "4-1", "Utunzaji wa Maliasili"
KIQ = ["Vitendawili na nahau vina umuhimu gani katika mazungumzo?", "Unafanya nini ili kusoma kwa ufasaha?", "Unazingatia nini unapoandika insha ya masimulizi?", "Viambishi -ki- na -ka- hutumiwaje katika sentensi?"]
OUT = [("a", "Kueleza maana na matumizi ya vitendawili na nahau"), ("b", "Kusoma matini kwa ufasaha kwa kuzingatia kasi, matamshi na kiimbo"), ("c", "Kuandika insha ya masimulizi kuhusu utunzaji wa maliasili"), ("d", "Kutumia -ki- ya masharti na -ka- ya kufuatana kwa vitendo ipasavyo")]
GLOSS = [("Maliasili", "Rasilimali za asili kama misitu, maji, udongo, wanyama na madini."), ("Kitendawili", "Fumbo linalotolewa ili msikilizaji alitegue."), ("Nahau", "Msemo wenye maana tofauti na maana ya maneno yake."), ("Kasi", "Kiwango cha usomaji, si haraka mno wala polepole mno."), ("Kiimbo", "Kupanda na kushuka kwa sauti wakati wa kusema."),
         ("-ki- ya masharti", "Kiambishi kinachoonyesha sharti, kama ukisoma utafaulu."), ("-ka- ya kufuatana", "Kiambishi kinachoonyesha vitendo vinavyofuatana, kama alikuja akala akaondoka."), ("Uhifadhi", "Kulinda na kutunza maliasili.")]

T = [
 dict(name="Semi: Vitendawili na Nahau",
  beats=[("Kitendawili ni fumbo ambalo mtu hulitegua. Hutolewa kwa Kitendawili! na jibu ni Tega! Mfano: Nyumba yangu haina mlango. Jibu: yai. Mfano mwingine: Mama anapika ila hali. Jibu: sufuria. Vitendawili hukuza fikra na kufundisha.", "Vitendawili", ["huanza kwa Kitendawili!", "msikilizaji hujibu Tega!", "mfano: nyumba isiyo na mlango", "hukuza fikra"]),
         ("Nahau ni msemo wenye maana tofauti na maana ya maneno yake. Mifano: kuvunja moyo (kukatisha tamaa), kupiga mbizi (kuzama majini), kula chumvi nyingi (kuwa na umri mkubwa), kuwa mkono wa birika (kuwa bahili). Nahau hupamba lugha.", "Nahau", ["kuvunja moyo: kukatisha tamaa", "kula chumvi nyingi: umri mkubwa", "mkono wa birika: bahili", "hupamba lugha"])],
  prac=[("match", "Unganisha nahau na maana yake", [("Kuvunja moyo", "Kukatisha tamaa"), ("Kula chumvi nyingi", "Kuwa na umri mkubwa"), ("Kupiga mbizi", "Kuzama majini"), ("Mkono wa birika", "Bahili")]),
        ("act", "Kitendawili", "Tegeni vitendawili kuhusu maliasili.", ["Tunga kitendawili kuhusu maji au mti.", "Kitoe kwa wenzako.", "Wategue vya wenzako.", "Eleza funzo lake."])],
  rev=("ul", "Vitendawili na nahau vina umuhimu gani katika mazungumzo?", ["<b>Vitendawili</b> hukuza fikra na hutoa funzo.", "<b>Nahau</b> hupamba lugha na huonyesha maana ya kina.", "Semi hizi hudumisha utamaduni wetu."], True),
  ex=("Eleza maana ya nahau kuvunja moyo. (alama 2)", "Kukatisha mtu tamaa."),
  quiz=[("m", "Kitendawili hutegwa kwa kusema:", "Tega!", ["Kimya!", "Kwaheri!", "Haya!"]), ("m", "Nahau mkono wa birika ni:", "bahili", ["mkarimu", "mwerevu", "mrefu"]), ("t", "Nahau ina maana tofauti na maana ya maneno yake.", True)]),
 dict(name="Kusoma kwa Ufasaha",
  beats=[("Kusoma kwa ufasaha ni kusoma kwa kasi ifaayo, matamshi sahihi, kiimbo na sauti inayosikika. Epuka kusoma haraka sana au polepole sana. Tamka kila neno wazi na usimame pale penye alama za uakifishaji.", "Ufasaha", ["kasi ifaayo", "matamshi sahihi", "sauti inayosikika", "simama kwenye alama za uakifishaji"]),
         ("Tumia kiimbo kinachofaa: sauti hupanda kwenye swali na hushuka kwenye kauli. Soma kwa hisia zinazofaa, tazama hadhira na ufanye mazoezi kabla. Soma kifungu kuhusu utunzaji wa misitu au maji kwa sauti mbele ya darasa.", "Kiimbo na hisia", ["sauti hupanda kwenye swali", "sauti hushuka kwenye kauli", "soma kwa hisia", "fanya mazoezi kabla"])],
  prac=[("sort", "Je, ni dalili ya kusoma kwa ufasaha au la?", [("f", "Ufasaha"), ("h", "Si ufasaha")], [("Kasi ifaayo", "f"), ("Kusoma kwa kunong'ona", "h"), ("Kusimama kwenye nukta", "f"), ("Kukimbia maneno", "h"), ("Matamshi sahihi", "f")]),
        ("act", "Soma kwa sauti", "Soma kifungu kuhusu maliasili mbele ya darasa.", ["Fanya mazoezi mara mbili.", "Zingatia kasi na kiimbo.", "Soma mbele ya wenzako.", "Pokea maoni yao."])],
  rev=("ul", "Unafanya nini ili kusoma kwa ufasaha?", ["Soma kwa <b>kasi</b> ifaayo na <b>matamshi</b> sahihi.", "Tumia <b>kiimbo</b> na sauti inayosikika.", "Simama kwenye alama za uakifishaji.", "Fanya mazoezi kabla ya kusoma."], True),
  ex=("Taja vipengele viwili vya kusoma kwa ufasaha. (alama 2)", "Kasi ifaayo na matamshi sahihi."),
  quiz=[("m", "Kiimbo ni:", "kupanda na kushuka kwa sauti", ["rangi ya wino", "ukubwa wa herufi", "jina la kitabu"]), ("m", "Msomaji fasaha:", "husoma kwa kasi ifaayo", ["hulala", "hukimbia", "hunong'ona"]), ("t", "Tunasimama kwenye alama za uakifishaji tunaposoma.", True)]),
 dict(name="Insha za Kubuni: Masimulizi",
  beats=[("Insha ya masimulizi kuhusu maliasili inaweza kusimulia siku ya kupanda miti, kuokoa chemchemi au kulinda msitu. Anza kwa utangulizi wenye kuvutia, kisha toa matukio kwa mfuatano, ukitumia wahusika, mahali na wakati wazi.", "Mpangilio wa insha", ["utangulizi wa kuvutia", "wahusika, mahali na wakati", "matukio kwa mfuatano", "hitimisho lenye funzo"]),
         ("Pamba insha kwa semi, methali na maelezo ya kuvutia. Tumia wakati uliopita na viunganishi kama kisha, baadaye na hatimaye. Maliza kwa funzo kama Tukitunza maliasili, maliasili itatutunza. Soma tena na usahihishe makosa kabla ya kuwasilisha.", "Kupamba na kukamilisha", ["semi na methali", "viunganishi: kisha, baadaye, hatimaye", "funzo la mwisho", "soma tena na usahihishe"])],
  prac=[("order", "Panga hatua za kuandika masimulizi", ["Chagua kichwa", "Panga mawazo", "Andika utangulizi", "Andika matukio ya kiini", "Andika hitimisho", "Soma na usahihishe"]),
        ("act", "Andika masimulizi", "Andika insha kuhusu siku ya kupanda miti.", ["Chagua kichwa.", "Tambulisha wahusika na mahali.", "Simulia matukio kwa mfuatano.", "Maliza kwa funzo."])],
  rev=("ul", "Unazingatia nini unapoandika insha ya masimulizi?", ["<b>Utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Matukio kwa mfuatano na wakati uliopita.", "Semi, methali na <b>funzo</b>.", "Soma tena na usahihishe."]),
  ex=("Eleza umuhimu wa hitimisho katika masimulizi. (alama 2)", "Hutoa funzo na kumaliza hadithi."),
  quiz=[("m", "Insha ya masimulizi huanza kwa:", "utangulizi", ["hitimisho", "anwani ya posta", "jina la mwisho"]), ("m", "Kiunganishi cha mfuatano ni:", "hatimaye", ["lakini", "ingawa", "kwa sababu"]), ("t", "Hitimisho la masimulizi lina funzo.", True)]),
 dict(name="Nyakati na Hali: -ki- ya Masharti na -ka- ya Kufuatana kwa Vitendo",
  beats=[("Kiambishi -ki- ya masharti huonyesha sharti: ukipanda mti, utapata kivuli; tukitunza maji, hayataisha. Hujengwa kwa nafsi, -ki-, na mzizi: u-ki-soma, tu-ki-panda, wa-ki-lima.", "-ki- ya masharti", ["ukipanda mti, utapata kivuli", "tukitunza maji, hayataisha", "nafsi + ki + mzizi", "u-ki-soma, wa-ki-lima"]),
         ("Kiambishi -ka- huonyesha vitendo vinavyofuatana: alikwenda msituni akapanda miti akarudi nyumbani. Kitendo cha kwanza huwa na wakati uliopita (a-li-), vinavyofuata hutumia -ka-. Epuka kurudia wakati kila mara.", "-ka- ya kufuatana", ["alikwenda, akapanda, akarudi", "cha kwanza: a-li-", "vinavyofuata: -ka-", "hufupisha sentensi"])],
  prac=[("sort", "Je, kiambishi hiki ni -ki- ya masharti au -ka- ya kufuatana?", [("k", "-ki- ya masharti"), ("a", "-ka- ya kufuatana")], [("Ukisoma utafaulu", "k"), ("Alikuja akala akaondoka", "a"), ("Tukipanda miti tutapata mvua", "k"), ("Walikimbia wakaruka wakashinda", "a")]),
        ("match", "Kamilisha sentensi", [("Sharti: wewe + soma", "ukisoma"), ("Kufuatana: yeye + keti", "akaketi"), ("Sharti: sisi + panda", "tukipanda"), ("Kufuatana: wao + la", "wakala")])],
  rev=("tb", "Viambishi -ki- na -ka- hutumiwaje katika sentensi?", ["Kiambishi", "Mfano"], [["-ki- ya masharti", "Ukipanda mti, utapata kivuli"], ["-ka- ya kufuatana", "Alikwenda akapanda akarudi"]], True),
  ex=("Andika sentensi moja yenye -ki- ya masharti. (alama 2)", "Tukitunza misitu, tutapata mvua."),
  quiz=[("m", "Kiambishi cha sharti ni:", "-ki-", ["-ka-", "-li-", "-ta-"]), ("m", "Vitendo vinavyofuatana huonyeshwa kwa:", "-ka-", ["-ki-", "-nge-", "-me-"]), ("t", "Ukipanda mti, utapata kivuli ni sentensi ya sharti.", True)]),
]
GAME = [("Fumbo linalotegwa", "kitendawili"), ("Msemo wenye maana ya ndani", "nahau"), ("Rasilimali za asili", "maliasili"), ("Kupanda na kushuka kwa sauti", "kiimbo")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
