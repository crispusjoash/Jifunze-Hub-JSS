"""Kiswahili Gredi ya 9: Mada 5 Mitazamo Hasi ya Kijinsia"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "5-1", "Mitazamo Hasi ya Kijinsia"
KIQ = ["Je, ni mambo gani ya kuzingatia unapofuatilia ufahamu wa kusikiliza?", "Kwa nini tusome kwa ufahamu?", "Kwa nini watu huandika shajara?", "Hali ya masharti -nge- na -ngali- hutumiwaje?"]
OUT = [("a", "Kujibu maswali ya ufahamu wa kusikiliza kuhusu mitazamo ya kijinsia"), ("b", "Kusoma kifungu kwa ufahamu na kujibu maswali"), ("c", "Kuandika shajara kwa kuzingatia sifa zake"), ("d", "Kutumia hali ya masharti -nge- na -ngali- ipasavyo")]
GLOSS = [("Jinsia", "Tofauti kati ya mwanamke na mwanamume katika jamii."), ("Mtazamo hasi", "Fikira mbaya au zisizo za haki kuhusu watu."), ("Usawa wa kijinsia", "Hali ya kila jinsia kupewa nafasi na haki sawa."), ("Ufahamu", "Kuelewa maana ya matini."), ("Shajara", "Kitabu cha kuandika matukio ya kila siku na hisia za mwandishi."),
         ("-nge-", "Kiambishi cha hali ya masharti kinachoonyesha jambo lisilotendeka, kama angalisoma angefaulu."), ("-ngali-", "Kiambishi cha hali ya masharti kinachoonyesha jambo lililoendelea, kama angalikuwepo."), ("Ubaguzi", "Kutendea watu kwa njia isiyo ya haki kwa sababu ya jinsia au sifa nyingine.")]

T = [
 dict(name="Ufahamu wa Kusikiliza",
  beats=[("Katika ufahamu wa kusikiliza, msomaji hukusoma kifungu na wewe husikiliza kwa makini. Zingatia nani, wapi, lini na nini kinatendeka. Andika mambo muhimu kisha ujibu maswali kwa kutumia habari ulizosikia.", "Kusikiliza kwa ufahamu", ["sikiliza kwa makini", "zingatia nani, wapi, lini, nini", "andika mambo muhimu", "jibu kwa habari ulizosikia"]),
         ("Kifungu kuhusu mitazamo ya kijinsia kinaweza kueleza kuwa wasichana na wavulana wana uwezo sawa. Jifunze kutofautisha ukweli na maoni, na kutambua ujumbe mkuu: kila mtu anastahili heshima na nafasi sawa.", "Ujumbe wa kifungu", ["wasichana na wavulana wana uwezo sawa", "tofautisha ukweli na maoni", "tambua ujumbe mkuu", "kila mtu anastahili heshima"])],
  prac=[("sort", "Je, ni ukweli au maoni?", [("u", "Ukweli"), ("m", "Maoni")], [("Wasichana na wavulana wanaweza kuwa walimu", "u"), ("Kazi fulani ni za wavulana tu", "m"), ("Kila mtoto ana haki ya kusoma", "u"), ("Wasichana hawawezi kucheza mpira", "m")]),
        ("act", "Sikiliza na ujibu", "Sikiliza kifungu kisha ujibu maswali.", ["Msikilize msomaji kwa makini.", "Andika mambo muhimu.", "Jibu maswali matatu.", "Linganisha majibu na mwenzako."])],
  rev=("ul", "Je, ni mambo gani ya kuzingatia unapofuatilia ufahamu wa kusikiliza?", ["Sikiliza kwa makini na uandike <b>mambo muhimu</b>.", "Zingatia <b>nani, wapi, lini, nini</b>.", "Tofautisha <b>ukweli</b> na <b>maoni</b>.", "Tambua ujumbe mkuu."], True),
  ex=("Taja jambo moja la kuzingatia unaposikiliza kifungu. (alama 1)", "Kuandika mambo muhimu."),
  quiz=[("m", "Katika ufahamu wa kusikiliza tunafaa:", "kusikiliza kwa makini", ["kuongea", "kulala", "kuchora"]), ("m", "Usawa wa kijinsia ni:", "kila jinsia kupata haki sawa", ["wavulana tu kusoma", "wasichana tu kufanya kazi", "hakuna haki"]), ("t", "Wasichana na wavulana wana uwezo sawa wa kusoma.", True)]),
 dict(name="Kusoma kwa Ufahamu",
  beats=[("Kusoma kwa ufahamu hutusaidia kuelewa matini na kujibu maswali. Soma kifungu mara mbili, ukizingatia kichwa, aya na maneno magumu. Dondoa habari, eleza maana ya msamiati kimuktadha na tambua ujumbe mkuu wa mwandishi.", "Kusoma ili kuelewa", ["soma mara mbili", "zingatia kichwa na aya", "eleza msamiati kimuktadha", "tambua ujumbe mkuu"]),
         ("Majibu yawe kamili na yatokane na kifungu. Tumia maneno yako mwenyewe unapoeleza, na usinakili kila kitu. Kifungu kuhusu kuondoa mitazamo hasi hufundisha kwamba watu wote wanastahili heshima na nafasi.", "Kujibu maswali", ["majibu kamili", "yatokane na kifungu", "tumia maneno yako", "usinakili kila kitu"])],
  prac=[("order", "Panga hatua za kusoma kwa ufahamu", ["Soma kichwa na kifungu", "Soma tena kwa makini", "Soma maswali", "Tafuta majibu katika kifungu", "Andika majibu kamili"]),
        ("match", "Unganisha neno na maana yake", [("Ubaguzi", "Kutendea watu kwa njia isiyo ya haki"), ("Heshima", "Kumthamini mtu"), ("Mtazamo", "Namna ya kufikiri kuhusu jambo"), ("Haki", "Stahili ya kila mtu")])],
  rev=("ul", "Kwa nini tusome kwa ufahamu?", ["Ili <b>kuelewa</b> habari na ujumbe wa mwandishi.", "Ili <b>kujibu maswali</b> kwa usahihi.", "Ili kujifunza msamiati na kuondoa mitazamo hasi."], True),
  ex=("Eleza hatua mbili za kusoma kwa ufahamu. (alama 2)", "Kusoma mara mbili na kutafuta majibu katika kifungu."),
  quiz=[("m", "Majibu ya ufahamu yatokane na:", "kifungu", ["mawazo ya mtu mwingine", "ndoto", "wimbo"]), ("m", "Ubaguzi ni:", "kutendea watu isivyo haki", ["kuwapenda wote", "kuwasaidia", "kuwasalimu"]), ("t", "Tunapaswa kusoma maswali na kutafuta majibu katika kifungu.", True)]),
 dict(name="Insha za Kiuamilifu: Shajara",
  beats=[("Shajara ni kitabu ambamo mtu huandika matukio ya siku na hisia zake. Huandikwa kwa nafsi ya kwanza (mimi), kwa wakati uliopita, na huwa na tarehe na siku ya kuandikwa. Ni siri ya mwandishi, hivyo hutumia lugha ya kawaida.", "Sifa za shajara", ["tarehe na siku", "nafsi ya kwanza: mimi", "wakati uliopita", "hisia za mwandishi"]),
         ("Mfano wa shajara: Jumatatu, 5 Mei. Leo darasani mwalimu alituuliza kama wasichana wanaweza kuwa marubani. Nilifurahi kuona wenzangu wakisema ndiyo. Nimejifunza kuwa kila mtu ana uwezo. Andika shajara yako kuhusu siku uliyopinga mtazamo hasi.", "Mfano wa shajara", ["Jumatatu, 5 Mei", "tukio la siku", "hisia: nilifurahi", "funzo nililojifunza"])],
  prac=[("sort", "Je, kifungu hiki ni sifa ya shajara?", [("y", "Ni sifa"), ("n", "Si sifa")], [("Ina tarehe", "y"), ("Hutumia nafsi ya kwanza", "y"), ("Huandikwa kwa mkurugenzi", "n"), ("Ina hisia za mwandishi", "y"), ("Ina kimalizio cha barua", "n")]),
        ("act", "Andika shajara", "Andika shajara ya siku moja kuhusu usawa wa kijinsia.", ["Andika siku na tarehe.", "Simulia tukio la siku.", "Eleza hisia zako.", "Andika ulichojifunza."])],
  rev=("ul", "Kwa nini watu huandika shajara?", ["Kuhifadhi <b>matukio</b> na <b>hisia</b> zao.", "Huandikwa kwa nafsi ya kwanza na wakati uliopita.", "Huwa na <b>tarehe</b> na siku.", "Hukuza uandishi na kutafakari."], True),
  ex=("Taja sifa mbili za shajara. (alama 2)", "Ina tarehe na hutumia nafsi ya kwanza."),
  quiz=[("m", "Shajara huandikwa kwa nafsi ya:", "kwanza", ["pili", "tatu", "nne"]), ("m", "Shajara huwa na:", "tarehe", ["kimalizio cha barua", "anwani ya posta", "alama ya biashara"]), ("t", "Shajara huandika matukio ya siku.", True)]),
 dict(name="Hali za Masharti: -nge- na -ngali-",
  beats=[("Hali ya masharti -nge- huonyesha jambo ambalo halikutendeka au haliwezi kutendeka: Ningejua, ningekuambia. Kama angesoma, angefaulu. Hujengwa kwa nafsi, -nge-, na mzizi: a-nge-soma, tu-nge-cheza.", "-nge-", ["a-nge-soma: angesoma", "ningejua, ningekuambia", "jambo ambalo halikutendeka", "nafsi + nge + mzizi"]),
         ("Hali ya masharti -ngali- ni ya zamani na huonyesha jambo ambalo lingeendelea: Angalikuwepo, angalituongoza. Kwa kawaida hutumika katika lugha ya kishairi na ya kale. Hutumia -ngali- badala ya -nge-.", "-ngali-", ["a-ngali-kuwepo", "angalituongoza", "lugha ya kishairi", "hutumika badala ya -nge-"])],
  prac=[("sort", "Je, kiambishi hiki ni -nge- au -ngali-?", [("n", "-nge-"), ("g", "-ngali-")], [("Angesoma, angefaulu", "n"), ("Angalikuwepo, angalituongoza", "g"), ("Tungecheza, tungeshinda", "n"), ("Wangaliimba, wangalifurahi", "g")]),
        ("match", "Kamilisha sentensi", [("-nge-: mimi + jua", "ningejua"), ("-nge-: yeye + soma", "angesoma"), ("-ngali-: wao + imba", "wangaliimba"), ("-nge-: sisi + cheza", "tungecheza")])],
  rev=("tb", "Hali ya masharti -nge- na -ngali- hutumiwaje?", ["Hali", "Mfano"], [["-nge-", "Ningejua, ningekuambia"], ["-ngali-", "Angalikuwepo, angalituongoza"]], True),
  ex=("Andika sentensi moja yenye -nge-. (alama 2)", "Angesoma, angefaulu."),
  quiz=[("m", "Kiambishi cha sharti ni:", "-nge-", ["-me-", "-li-", "-ta-"]), ("m", "Ningejua, ___ kuambia", "ningekuambia", ["nilikuambia", "nitakuambia", "nimekuambia"]), ("t", "-ngali- hutumika zaidi katika lugha ya kishairi.", True)]),
]
GAME = [("Tofauti kati ya mwanamke na mwanamume", "jinsia"), ("Kitabu cha kuandika matukio ya kila siku", "shajara"), ("Kuelewa maana ya matini", "ufahamu"), ("Kutendea watu isivyo haki", "ubaguzi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
