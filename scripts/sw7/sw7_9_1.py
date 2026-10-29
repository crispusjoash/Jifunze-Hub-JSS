"""Kiswahili Gredi ya 7: Mada 9 Matumizi ya Vifaa vya Kidijitali katika Mawasiliano"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "9-1", "Matumizi ya Vifaa vya Kidijitali katika Mawasiliano"
KIQ = ["Sauti /d/ na /nd/ hutofautianaje?", "Kifungu cha kushawishi kinasomwaje?", "Unakuzaje wazo katika aya ya insha ya masimulizi?", "Ngeli ya KI-VI na LI-YA huonyeshwaje?"]
OUT = [("a", "Kutambua na kutamka sauti /d/ na /nd/ ili kuzitofautisha"), ("b", "Kudondoa habari na kueleza msamiati katika kifungu cha kushawishi"), ("c", "Kuandika insha ya masimulizi kwa kukuza wazo katika aya"), ("d", "Kutambua na kutumia nomino za ngeli ya KI-VI na LI-YA kwa upatanisho wa kisarufi")]
GLOSS = [("Kifaa cha kidijitali", "Kifaa cha kielektroniki kama simu na tarakilishi."), ("Kushawishi", "Kumfanya mtu akubali wazo au afanye jambo."), ("Nahau", "Msemo wenye maana tofauti na maneno yake."), ("Aya", "Sehemu ya insha yenye wazo kuu moja."), ("Ngeli", "Kundi la nomino zinazopatana kisarufi."), ("Msamiati", "Maneno yanayotumiwa katika lugha au kifungu.")]

T = [
 dict(name="Kusikiliza kwa Kina: Sauti /d/ na /nd/",
  beats=[("Sauti /d/ hutamkwa kwa ulimi kugusa ufizi wa juu na kutoa sauti, bila pumzi ya pua mwanzoni. Mifano: dada, dawa, duka, dirisha na dakika. Mfano: Dada alinunua dawa dukani. Soma maneno kwa sauti.", "Sauti /d/", ["dada, dawa", "duka, dirisha", "dakika", "Dada alinunua dawa"]),
         ("Sauti /nd/ hutamkwa kwa kuanza na sauti ya pua kisha /d/. Mifano: ndizi, ndoo, ndege, ndugu na ndama. Mfano: Ndugu yangu ana simu mpya. Tofautisha matamshi: duka na nduguni. Tamka kwa makini ili kuwasiliana vizuri.", "Sauti /nd/", ["ndizi, ndoo", "ndege, ndugu", "ndama", "anza kwa sauti ya pua"])],
  prac=[("sort", "Je, neno hili lina sauti /d/ au /nd/?", [("d", "/d/"), ("n", "/nd/")], [("dawa", "d"), ("ndizi", "n"), ("duka", "d"), ("ndege", "n"), ("dada", "d"), ("ndugu", "n")]),
        ("act", "Tamka maneno", "Tamka maneno yenye /d/ na /nd/ kisha utunge sentensi mbili kuhusu simu.", ["Soma dawa na ndizi.", "Soma duka na ndege.", "Tunga sentensi mbili.", "Msomee mwenzako."])],
  rev=("tb", "Sauti /d/ na /nd/ hutofautianaje?", ["Sauti", "Mifano"], [["/d/", "dada, dawa, duka, dirisha"], ["/nd/", "ndizi, ndoo, ndege, ndugu"]], True),
  ex=("Taja maneno mawili yenye sauti /nd/. (alama 2)", "Ndizi na ndege."),
  quiz=[("m", "Neno lenye /nd/ ni:", "ndizi", ["dada", "dawa", "duka"]), ("m", "Neno lenye /d/ ni:", "dirisha", ["ndoo", "ndugu", "ndama"]), ("t", "Sauti /nd/ huanza na sauti ya pua.", True)]),
 dict(name="Kusoma kwa Ufahamu: Kifungu cha Kushawishi",
  beats=[("Kifungu cha kushawishi kinamfanya msomaji akubali wazo au achukue hatua. Hutumia hoja, mifano na maswali ya kuvutia. Mfano ni kifungu cha kushawishi wanafunzi watumie simu kwa busara na kwa mawasiliano mazuri.", "Kifungu cha kushawishi", ["humfanya msomaji akubali", "hutumia hoja", "mifano na maswali", "wazo: tumia simu kwa busara"]),
         ("Dondoa habari mahususi kama nani, nini na kwa nini. Eleza maana ya msamiati na vifungu vya maneno kama nahau. Mfano: kuchukua hatua ni kufanya jambo. Eleza habari za kifungu kwa ufupi kwa maneno yako.", "Habari na msamiati", ["dondoa habari mahususi", "eleza msamiati na nahau", "kuchukua hatua", "habari kwa ufupi"])],
  prac=[("match", "Unganisha neno na maana yake", [("Kushawishi", "Kumfanya mtu akubali"), ("Hoja", "Sababu ya kuunga wazo"), ("Busara", "Kufikiri kabla ya kutenda"), ("Mawasiliano", "Kupashana habari")]),
        ("order", "Panga hatua za kusoma kifungu cha kushawishi", ["Soma kifungu chote", "Tambua wazo la mwandishi", "Dondoa hoja za mwandishi", "Eleza maana ya msamiati", "Andika habari kwa ufupi"])],
  rev=("ul", "Kifungu cha kushawishi kinasomwaje?", ["Tambua <b>wazo</b> la mwandishi.", "Dondoa <b>hoja</b> zake.", "Eleza <b>msamiati</b> na nahau."], True),
  ex=("Kifungu cha kushawishi kinatumia nini kumfanya msomaji akubali wazo? (alama 1)", "Hoja na mifano."),
  quiz=[("m", "Kifungu cha kushawishi hutumia:", "hoja na mifano", ["nyimbo tu", "picha tu", "majina tu"]), ("m", "Kushawishi ni:", "kumfanya mtu akubali", ["kumkataza mtu", "kumtukana mtu", "kumpuuza mtu"]), ("t", "Tunaweza kueleza habari za kifungu kwa ufupi.", True)]),
 dict(name="Insha za Kubuni: Masimulizi",
  beats=[("Katika insha ya masimulizi, kila aya hukuza wazo moja. Aya ina sentensi kuu inayotaja wazo, sentensi za kueleza wazo na sentensi ya kumalizia. Mfano wa wazo kuu: Simu ilimsaidia Amina kuwasiliana na bibi yake.", "Kukuza wazo", ["sentensi kuu", "sentensi za maelezo", "sentensi ya kumalizia", "wazo moja kwa aya"]),
         ("Insha ina utangulizi, mwili na hitimisho. Kila aya mpya huanza mstari mpya. Tumia viunganishi kama kwanza, baadaye na mwishowe ili mawazo yaonekane yamepangwa. Andika insha: Jinsi nilivyotumia kifaa cha kidijitali kwa manufaa.", "Mpangilio wa insha", ["utangulizi, mwili, hitimisho", "aya mpya, mstari mpya", "kwanza, baadaye, mwishowe", "mawazo yamepangwa"])],
  prac=[("order", "Panga sehemu za insha", ["Utangulizi", "Aya ya kwanza ya mwili", "Aya ya pili ya mwili", "Aya ya tatu ya mwili", "Hitimisho"]),
        ("act", "Kuza wazo", "Andika aya moja ukikuza wazo: Simu ilimsaidia Amina kuwasiliana na bibi yake.", ["Andika sentensi kuu.", "Ongeza sentensi mbili za maelezo.", "Malizia aya.", "Msomee mwenzako."])],
  rev=("ul", "Unakuzaje wazo katika aya ya insha ya masimulizi?", ["Anza kwa <b>sentensi kuu</b>.", "Ongeza sentensi za <b>maelezo</b>.", "Tumia <b>viunganishi</b> kupanga mawazo."], True),
  ex=("Taja sehemu tatu za insha. (alama 3)", "Utangulizi, mwili na hitimisho."),
  quiz=[("m", "Kila aya hukuza:", "wazo moja", ["maneno mia", "majina tu", "alama za kikomo"]), ("m", "Kiunganishi cha mwisho ni:", "mwishowe", ["kwanza", "baadaye", "halafu"]), ("t", "Aya mpya huanza mstari mpya.", True)]),
 dict(name="Ngeli na Upatanisho wa Kisarufi: Ngeli ya KI-VI na LI-YA",
  beats=[("Ngeli ya KI-VI ina nomino za vitu na viumbe. Umoja hutumia ki-, wingi hutumia vi-. Mifano: Kifaa kimeharibika. Vifaa vimeharibika. Kitabu kimefunguliwa. Vitabu vimefunguliwa. Kioo kinameremeta. Vioo vinameremeta.", "Ngeli ya KI-VI", ["umoja: ki-", "wingi: vi-", "kifaa - vifaa", "kitabu - vitabu"]),
         ("Ngeli ya LI-YA ina nomino zenye ji- au ma-. Umoja hutumia li-, wingi hutumia ya-. Mifano: Jina limeandikwa. Majina yameandikwa. Dirisha limefunguliwa. Madirisha yamefunguliwa. Tunda limeiva. Matunda yameiva.", "Ngeli ya LI-YA", ["umoja: li-", "wingi: ya-", "jina - majina", "dirisha - madirisha"])],
  prac=[("sort", "Je, nomino hii ni ya ngeli ya KI-VI au LI-YA?", [("k", "KI-VI"), ("l", "LI-YA")], [("kifaa", "k"), ("jina", "l"), ("kitabu", "k"), ("dirisha", "l"), ("kioo", "k"), ("tunda", "l")]),
        ("match", "Kamilisha kwa kiambishi sahihi", [("Kifaa ___meharibika", "ki"), ("Vifaa ___meharibika", "vi"), ("Jina ___meandikwa", "li"), ("Majina ___meandikwa", "ya")])],
  rev=("tb", "Ngeli ya KI-VI na LI-YA huonyeshwaje?", ["Ngeli", "Mfano wa umoja na wingi"], [["KI-VI", "Kifaa kimeharibika - Vifaa vimeharibika"], ["LI-YA", "Jina limeandikwa - Majina yameandikwa"]], True),
  ex=("Andika wingi: Dirisha limefunguliwa. (alama 1)", "Madirisha yamefunguliwa."),
  quiz=[("m", "Wingi wa kitabu ni:", "vitabu", ["mitabu", "kitabus", "matabu"]), ("m", "Kiambishi cha wingi cha LI-YA ni:", "ya-", ["li-", "vi-", "ki-"]), ("t", "Jina ni nomino ya ngeli ya LI-YA.", True)]),
]
GAME = [("Kifaa cha kuwasiliana kwa kidijitali", "simu"), ("Kumfanya mtu akubali wazo", "kushawishi"), ("Sehemu ya insha yenye wazo moja", "aya"), ("Wingi wa kifaa", "vifaa")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
