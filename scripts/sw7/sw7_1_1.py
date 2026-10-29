"""Kiswahili Gredi ya 7: Mada 1 Usafi wa Kibinafsi"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "1-1", "Usafi wa Kibinafsi"
KIQ = ["Unapaswa kuzingatia nini unaposikiliza na kujibu mazungumzo?", "Unafanya nini ili kuelewa kifungu cha simulizi?", "Herufi kubwa na kikomo hutumiwaje?", "Nomino za makundi na za dhahania ni zipi?"]
OUT = [("a", "Kutambua na kutumia vipengele vya kusikiliza na kujibu mazungumzo"), ("b", "Kusoma kifungu cha simulizi na kujibu maswali ya ufahamu"), ("c", "Kutumia herufi kubwa na kikomo ipasavyo katika matini"), ("d", "Kutambua na kutumia nomino za makundi na za dhahania")]
GLOSS = [("Usafi wa kibinafsi", "Kujiweka safi mwilini, kimavazi na kimazingira."), ("Mazungumzo", "Maongezi kati ya watu wawili au zaidi."), ("Herufi kubwa", "Herufi ya kwanza ya sentensi au jina maalum, kama Amina."), ("Kikomo", "Alama ( . ) inayomalizia sentensi."), ("Nomino za makundi", "Majina yanayoonyesha kundi la vitu au watu, kama jamii na kikosi."), ("Nomino za dhahania", "Majina ya vitu visivyoshikika, kama usafi na afya."), ("Msamiati", "Maneno yanayotumiwa katika lugha au kifungu.")]

T = [
 dict(name="Kusikiliza na Kujibu: Mazungumzo",
  beats=[("Unaposikiliza mazungumzo, tazama mzungumzaji, sikiliza kwa makini na usimkatize. Kumbuka mambo makuu yanayosemwa. Mfano ni mazungumzo kuhusu kuoga kila siku na kupiga mswaki asubuhi na jioni.", "Kusikiliza", ["tazama mzungumzaji", "sikiliza kwa makini", "usimkatize", "kumbuka mambo makuu"]),
         ("Unapojibu, subiri zamu yako, tumia sauti inayosikika na lugha ya adabu. Jibu swali ulilouliza. Igiza mazungumzo ya simu na mzazi kuhusu usafi wa mwili na nguo.", "Kujibu", ["subiri zamu yako", "sauti inayosikika", "lugha ya adabu", "jibu swali lililoulizwa"])],
  prac=[("sort", "Je, kitendo hiki ni cha kusikiliza au cha kujibu?", [("s", "Kusikiliza"), ("j", "Kujibu")], [("Kutazama mzungumzaji", "s"), ("Kutumia lugha ya adabu", "j"), ("Kukumbuka mambo makuu", "s"), ("Kusubiri zamu yako", "j")]),
        ("act", "Igiza mazungumzo", "Igiza mazungumzo ya simu na mzazi kuhusu usafi wa kibinafsi.", ["Msalimie mzazi.", "Uliza swali moja.", "Jibu kwa adabu.", "Muagane kwa heshima."])],
  rev=("ul", "Unapaswa kuzingatia nini unaposikiliza na kujibu mazungumzo?", ["<b>Sikiliza</b> kwa makini bila kukatiza.", "Kumbuka <b>mambo makuu</b>.", "Jibu kwa <b>adabu</b> na sauti inayosikika."], True),
  ex=("Taja jambo moja la kuzingatia unaposikiliza. (alama 1)", "Kusikiliza kwa makini bila kukatiza."),
  quiz=[("m", "Unaposikiliza mazungumzo, unapaswa:", "kusikiliza kwa makini", ["kukatiza", "kunyamaza tu", "kuondoka"]), ("m", "Unapojibu, unatumia lugha ya:", "adabu", ["matusi", "kelele", "ghadhabu"]), ("t", "Tunapaswa kusubiri zamu yetu ya kuzungumza.", True)]),
 dict(name="Kusoma kwa Ufahamu: Kifungu cha Simulizi",
  beats=[("Kifungu cha simulizi husimulia matukio yanayofuatana. Soma kifungu chote kwanza kisha usome maswali. Dondoa habari mahususi kama nani, wapi, lini na nini kilitokea.", "Kupata habari", ["soma kifungu chote", "soma maswali", "dondoa nani, wapi, lini", "jibu kwa sentensi kamili"]),
         ("Panga matukio kwa mpangilio, tabiri kitakachofuata na ueleze maana ya maneno kulingana na kifungu. Mfano ni kifungu kuhusu Neema anayeoga, anapiga mswaki na kuosha mikono kabla ya kula.", "Matukio na msamiati", ["panga matukio", "tabiri kitakachofuata", "eleza maana ya maneno", "tunga sentensi"])],
  prac=[("order", "Panga matukio ya usafi wa Neema asubuhi", ["Neema aliamka mapema", "Alipiga mswaki", "Alioga kwa sabuni", "Alivaa sare safi", "Aliosha mikono kabla ya kula"]),
        ("match", "Unganisha neno na maana yake", [("Sabuni", "Kitu cha kuogea na kuondoa uchafu"), ("Mswaki", "Kifaa cha kusafishia meno"), ("Taulo", "Kitambaa cha kujifutia mwili"), ("Kutabiri", "Kusema kitakachotokea")])],
  rev=("ul", "Unafanya nini ili kuelewa kifungu cha simulizi?", ["Soma <b>kifungu chote</b> na maswali.", "<b>Dondoa</b> habari kuu.", "<b>Panga</b> matukio na ueleze maana ya maneno."], True),
  ex=("Taja hatua mbili za kusoma kifungu cha ufahamu. (alama 2)", "Kusoma kifungu chote na kusoma maswali."),
  quiz=[("m", "Kifungu cha simulizi husimulia:", "matukio yanayofuatana", ["hesabu", "ramani", "orodha ya majina"]), ("m", "Mswaki ni kifaa cha kusafishia:", "meno", ["viatu", "madirisha", "vyombo"]), ("t", "Tunajibu maswali ya ufahamu kwa sentensi kamili.", True)]),
 dict(name="Viakifishi: Herufi Kubwa na Kikomo",
  beats=[("Herufi kubwa huandikwa mwanzoni mwa sentensi, kwenye majina maalum ya watu na mahali, na mwanzoni mwa maneno ya mtu anayenukuliwa. Mfano: Amina anaoga kila siku. Nairobi ni mji mkubwa.", "Herufi kubwa", ["mwanzoni mwa sentensi", "majina ya watu: Amina", "majina ya mahali: Nairobi", "mwanzo wa nukuu"]),
         ("Kikomo ( . ) humaliza sentensi ya taarifa. Hutumiwa pia baada ya vifupisho kama Dkt. na Bw. Mfano: Mwalimu alisema, Osheni mikono. Kila sentensi huanza kwa herufi kubwa na kuisha kwa kikomo.", "Kikomo", ["humaliza sentensi", "baada ya vifupisho: Dkt.", "baada ya Bw. na Bi.", "sentensi huanza kwa herufi kubwa"])],
  prac=[("sort", "Je, neno hili huandikwa kwa herufi kubwa mwanzoni?", [("k", "Ndiyo"), ("h", "Hapana")], [("Mombasa", "k"), ("sabuni", "h"), ("Juma", "k"), ("mswaki", "h")]),
        ("act", "Sahihisha sentensi", "Andika upya sentensi hii kwa herufi kubwa na kikomo: juma anaoga kila asubuhi", ["Anza kwa herufi kubwa.", "Andika jina kwa herufi kubwa.", "Malizia kwa kikomo.", "Msomee mwenzako."])],
  rev=("tb", "Herufi kubwa na kikomo hutumiwaje?", ["Alama", "Matumizi"], [["Herufi kubwa", "Mwanzo wa sentensi na majina maalum"], ["Kikomo ( . )", "Mwisho wa sentensi na baada ya vifupisho"]], True),
  ex=("Andika sentensi moja yenye herufi kubwa na kikomo. (alama 2)", "Amina anaoga kila siku."),
  quiz=[("m", "Alama ( . ) huitwa:", "kikomo", ["koma", "mshangao", "ritifaa"]), ("m", "Jina lililoandikwa vizuri ni:", "Kisumu", ["kisumu", "kISUMU", "kisUmu"]), ("t", "Sentensi huanza kwa herufi kubwa.", True)]),
 dict(name="Aina za Nomino: Nomino za Makundi na za Dhahania",
  beats=[("Nomino za makundi hutaja kundi la watu, wanyama au vitu. Mifano ni jamii, familia, kikosi, msafara, kundi, darasa na timu. Mfano: Familia yetu hupenda usafi. Darasa letu ni safi.", "Nomino za makundi", ["jamii, familia", "kikosi, msafara", "kundi, darasa, timu", "Familia yetu hupenda usafi"]),
         ("Nomino za dhahania hutaja vitu visivyoweza kushikwa au kuonekana. Mifano ni usafi, afya, uchafu, uzuri na furaha. Mfano: Usafi huleta afya. Uchafu husababisha magonjwa.", "Nomino za dhahania", ["usafi, uchafu", "afya, uzuri", "furaha, upendo", "Usafi huleta afya"])],
  prac=[("sort", "Je, nomino hii ni ya kundi au ya dhahania?", [("k", "Ya kundi"), ("d", "Ya dhahania")], [("familia", "k"), ("usafi", "d"), ("timu", "k"), ("afya", "d"), ("msafara", "k"), ("uzuri", "d")]),
        ("match", "Unganisha nomino na maana yake", [("Familia", "Kundi la wazazi na watoto"), ("Usafi", "Hali ya kuwa bila uchafu"), ("Afya", "Hali nzuri ya mwili"), ("Darasa", "Kundi la wanafunzi")])],
  rev=("tb", "Nomino za makundi na za dhahania ni zipi?", ["Aina", "Mifano"], [["Nomino za makundi", "jamii, familia, kikosi, timu"], ["Nomino za dhahania", "usafi, afya, uchafu, furaha"]], True),
  ex=("Taja nomino mbili za dhahania. (alama 2)", "Usafi na afya."),
  quiz=[("m", "Nomino ya kundi ni:", "kikosi", ["usafi", "furaha", "afya"]), ("m", "Nomino ya dhahania ni:", "uzuri", ["timu", "familia", "darasa"]), ("t", "Nomino za dhahania hazishikiki.", True)]),
]
GAME = [("Kundi la wazazi na watoto", "familia"), ("Hali ya kuwa bila uchafu", "usafi"), ("Kifaa cha kusafishia meno", "mswaki"), ("Alama inayomalizia sentensi", "kikomo")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
