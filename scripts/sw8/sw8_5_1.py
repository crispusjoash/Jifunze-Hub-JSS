"""Kiswahili Gredi ya 8: Mada 5 Majukumu ya Kijinsia"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "5-1", "Majukumu ya Kijinsia"
KIQ = ["Unazingatia nini unaposikiliza maagizo?", "Unazingatia nini unaposoma kwa ufahamu?", "Insha ya maelekezo huandikwaje?", "Wakati uliopita hali timilifu hutumiwaje?"]
OUT = [("a", "Kusikiliza maagizo na kuyatekeleza ipasavyo"), ("b", "Kusoma kifungu kwa ufahamu na kujibu maswali"), ("c", "Kuandika insha ya maelekezo kwa mpangilio"), ("d", "Kutumia wakati uliopita hali timilifu ipasavyo")]
GLOSS = [("Jinsia", "Tofauti kati ya mwanamke na mwanamume katika jamii."), ("Majukumu ya kijinsia", "Kazi na wajibu ambao jamii huwapa wanawake na wanaume."), ("Agizo", "Amri au maelekezo anayopewa mtu atekeleze."), ("Maelekezo", "Hatua za kufuata ili kufanya jambo."), ("Usawa wa kijinsia", "Hali ya kila jinsia kupewa nafasi na haki sawa."),
         ("Wakati uliopita hali timilifu", "Kuonyesha jambo lililokamilika kabla ya jambo jingine la zamani, kwa kiambishi -li-me-."), ("Mfuatano", "Mpangilio wa hatua moja baada ya nyingine."), ("Ufahamu", "Kuelewa maana ya matini.")]

T = [
 dict(name="Kusikiliza Maagizo",
  beats=[("Agizo ni amri au maelekezo anayopewa mtu atekeleze. Unaposikiliza maagizo, tega sikio, tulia, usiyakatize, andika hatua muhimu kwa mpangilio na uulize ukiwa na swali. Mfano: Chukua kikapu, kisha weka matunda, halafu kipeleke jikoni.", "Kusikiliza maagizo", ["tega sikio na utulie", "andika hatua kwa mpangilio", "uliza ukiwa na swali", "tekeleza yote"]),
         ("Maagizo huwa na maneno ya mfuatano: kwanza, kisha, halafu, baadaye na mwishowe. Rudia maagizo kwa maneno yako ili uhakikishe umeelewa. Maagizo ya kazi za nyumbani yanapaswa kutolewa kwa usawa kwa wasichana na wavulana, kwani kila mtu anaweza kufanya kazi yoyote ya nyumbani.", "Mfuatano na usawa", ["kwanza, kisha, halafu, mwishowe", "rudia kwa maneno yako", "kazi kwa usawa", "kila mtu anaweza kupika na kufagia"])],
  prac=[("order", "Panga maagizo ya kupika chai", ["Chemsha maji", "Weka majani ya chai", "Weka maziwa na sukari", "Chuja chai", "Mimina na uwahudumie"]),
        ("act", "Tekeleza maagizo", "Sikiliza maagizo kutoka kwa mwenzako na uyatekeleze.", ["Sikiliza kwa makini.", "Andika hatua.", "Rudia maagizo.", "Tekeleza."])],
  rev=("ul", "Unazingatia nini unaposikiliza maagizo?", ["<b>Tega sikio</b> na uandike hatua kwa mpangilio.", "Zingatia maneno ya <b>mfuatano</b>: kwanza, kisha, mwishowe.", "<b>Uliza</b> ukiwa na swali na rudia kwa maneno yako."], True),
  ex=("Taja maneno mawili ya mfuatano. (alama 2)", "Kwanza na kisha."),
  quiz=[("m", "Agizo ni:", "amri au maelekezo", ["wimbo", "hadithi", "picha"]), ("m", "Neno la mfuatano ni:", "kisha", ["lakini", "ingawa", "kwa sababu"]), ("t", "Tunarudia maagizo ili kuhakikisha tumeelewa.", True)]),
 dict(name="Kusoma kwa Ufahamu",
  beats=[("Kusoma kwa ufahamu hutusaidia kuelewa matini na kujibu maswali. Soma kifungu mara mbili, ukizingatia kichwa, aya na maneno magumu. Dondoa habari mahususi na utambue wazo kuu na maana ya msamiati kimuktadha.", "Kusoma ili kuelewa", ["soma mara mbili", "zingatia kichwa na aya", "wazo kuu", "maana ya msamiati kimuktadha"]),
         ("Majibu yawe kamili na yatokane na kifungu. Tumia maneno yako mwenyewe usinakili kila kitu. Kifungu kuhusu majukumu ya kijinsia hufundisha kuwa wanawake na wanaume wanaweza kufanya kazi yoyote, na kila mmoja anastahili heshima na nafasi sawa.", "Kujibu maswali", ["majibu kamili", "yatokane na kifungu", "maneno yako mwenyewe", "usinakili kila kitu"])],
  prac=[("order", "Panga hatua za kusoma kwa ufahamu", ["Soma kichwa na kifungu", "Soma tena kwa makini", "Soma maswali", "Tafuta majibu katika kifungu", "Andika majibu kamili"]),
        ("match", "Unganisha neno na maana yake", [("Jinsia", "Mwanamke au mwanamume"), ("Usawa", "Hali ya kuwa sawa"), ("Haki", "Stahili ya kila mtu"), ("Ubaguzi", "Kutendea watu isivyo haki")])],
  rev=("ul", "Unazingatia nini unaposoma kwa ufahamu?", ["Soma <b>mara mbili</b> na uzingatie kichwa na aya.", "Tambua <b>wazo kuu</b> na maana ya msamiati kimuktadha.", "Jibu kwa <b>majibu kamili</b> yanayotokana na kifungu."], True),
  ex=("Taja hatua mbili za kusoma kwa ufahamu. (alama 2)", "Kusoma mara mbili na kutafuta majibu."),
  quiz=[("m", "Majibu ya ufahamu yatokane na:", "kifungu", ["ndoto", "mwenzako tu", "wimbo"]), ("m", "Ubaguzi ni:", "kutendea watu isivyo haki", ["kuwapenda wote", "kuwasaidia", "kuwasalimu"]), ("t", "Tunasoma maswali na kutafuta majibu katika kifungu.", True)]),
 dict(name="Insha ya Maelekezo",
  beats=[("Insha ya maelekezo hueleza hatua za kufanya jambo, kama kupika, kutengeneza kitu au kufika mahali. Ina kichwa, utangulizi unaotaja mahitaji, hatua kwa mpangilio na hitimisho. Tumia maneno ya mfuatano na vitenzi vya amri.", "Sehemu za maelekezo", ["kichwa", "mahitaji au vifaa", "hatua kwa mpangilio", "hitimisho"]),
         ("Mfano: Jinsi ya Kupika Ugali. Mahitaji: unga, maji na sufuria. Kwanza chemsha maji. Kisha mimina unga polepole na ukoroge. Halafu funika na uache uive. Mwishowe pakua. Hitimisho: Ugali upo tayari. Pika kwa usawa; wavulana na wasichana wanaweza kupika.", "Mfano", ["mahitaji: unga, maji, sufuria", "kwanza, kisha, halafu, mwishowe", "vitenzi vya amri: chemsha, koroga", "hitimisho"])],
  prac=[("order", "Panga insha ya maelekezo", ["Kichwa", "Mahitaji", "Hatua ya kwanza", "Hatua zinazofuata", "Hitimisho"]),
        ("act", "Andika maelekezo", "Andika maelekezo ya kupika ugali au chai.", ["Andika kichwa.", "Taja mahitaji.", "Andika hatua kwa mpangilio.", "Maliza kwa hitimisho."])],
  rev=("ul", "Insha ya maelekezo huandikwaje?", ["<b>Kichwa</b> na mahitaji.", "<b>Hatua</b> kwa mpangilio kwa maneno ya mfuatano.", "Vitenzi vya <b>amri</b> na hitimisho."], True),
  ex=("Taja sehemu tatu za insha ya maelekezo. (alama 3)", "Kichwa, mahitaji na hatua."),
  quiz=[("m", "Insha ya maelekezo hueleza:", "hatua za kufanya jambo", ["hadithi ya kubuni", "mashairi", "wasifu"]), ("m", "Kitenzi cha amri ni:", "chemsha", ["alipika", "atapika", "kupika"]), ("t", "Hatua zinapaswa kupangwa kwa mfuatano.", True)]),
 dict(name="Nyakati na Hali: Wakati Uliopita Hali Timilifu",
  beats=[("Wakati uliopita hali timilifu huonyesha jambo lililokamilika kabla ya jambo jingine la zamani. Kiambishi chake ni -li-me-. Mfano: Alipofika, mama alikuwa ametayarisha chakula. Hujengwa kwa kitenzi cha kusaidia kuwa (nilikuwa, ulikuwa, alikuwa) na kitenzi chenye -me-.", "Kujenga", ["jambo lililokamilika kabla ya jingine", "nilikuwa + -me-", "alikuwa amepika", "kitenzi cha kusaidia: kuwa"]),
         ("Mifano zaidi: Nilikuwa nimeosha vyombo wageni walipofika. Baba alikuwa ametoka tulipoamka. Watoto walikuwa wamelala mama aliporudi. Hutumika kusimulia mpangilio wa matukio ya zamani.", "Mifano", ["nilikuwa nimeosha", "alikuwa ametoka", "walikuwa wamelala", "mpangilio wa zamani"])],
  prac=[("sort", "Je, ni wakati uliopita hali timilifu au wakati uliopita wa kawaida?", [("t", "Uliopita hali timilifu"), ("k", "Uliopita wa kawaida")], [("Alikuwa amepika", "t"), ("Alipika", "k"), ("Nilikuwa nimeosha", "t"), ("Nilioga", "k"), ("Walikuwa wamelala", "t"), ("Walilala", "k")]),
        ("match", "Kamilisha sentensi", [("Mama alipofika, nilikuwa ___ chakula (kupika)", "nimepika"), ("Wageni walipofika, alikuwa ___ (kutoka)", "ametoka"), ("Mwalimu alipoingia, watoto walikuwa ___ (kukaa)", "wamekaa"), ("Baba aliporudi, tulikuwa ___ (kula)", "tumekula")])],
  rev=("tb", "Wakati uliopita hali timilifu hutumiwaje?", ["Kiambishi", "Mfano"], [["-li-me- (kuwa + -me-)", "Alipofika, nilikuwa nimepika."], ["Hutumika kwa jambo la zamani lililokamilika kabla ya jingine", "Walikuwa wamelala mama aliporudi."]], True),
  ex=("Andika sentensi moja katika wakati uliopita hali timilifu. (alama 2)", "Nilikuwa nimeosha vyombo wageni walipofika."),
  quiz=[("m", "Kiambishi cha wakati uliopita hali timilifu ni:", "-li-me-", ["-me-", "-na-", "-ta-"]), ("m", "Kamilisha: Nilikuwa ___ vyombo.", "nimeosha", ["ninaosha", "nitaosha", "huosha"]), ("t", "Hali hii huonyesha jambo lililokamilika kabla ya jingine.", True)]),
]
GAME = [("Tofauti kati ya mwanamke na mwanamume", "jinsia"), ("Amri anayopewa mtu", "agizo"), ("Hatua za kufanya jambo", "maelekezo"), ("Hali ya kila jinsia kupewa nafasi sawa", "usawa wa kijinsia")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
