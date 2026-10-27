"""Kiswahili Gredi ya 9: Mada 2 Mazoezi ya Viungo vya Mwili"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "2-1", "Mazoezi ya Viungo vya Mwili"
KIQ = ["Kutamka maneno yenye sauti /b/ na /mb/ kwa usahihi kunasaidiaje mawasiliano?", "Unazingatia nini unaposoma matini uliyojichagulia?", "Unazingatia nini unapoandika barua ya kirafiki?", "Vihusishi vya -a unganifu na vya sababu hutumiwaje?"]
OUT = [("a", "Kutamka kwa usahihi sauti /b/ na /mb/ katika maneno na sentensi"), ("b", "Kusoma kwa mapana matini ya kujichagulia na kueleza ujumbe wake"), ("c", "Kuandika barua ya kirafiki kwa kuzingatia sehemu zake"), ("d", "Kutumia vihusishi vya -a unganifu na vya sababu ipasavyo")]
GLOSS = [("Mazoezi", "Shughuli za mwili zinazoimarisha afya, kama kukimbia na kuruka."), ("Sauti", "Kitamkwa kidogo kabisa katika lugha, kama /b/ na /mb/."), ("Kusoma kwa mapana", "Kusoma matini nyingi ulizojichagulia kwa starehe na maarifa."), ("Barua ya kirafiki", "Barua inayoandikiwa rafiki au jamaa kwa lugha isiyo rasmi."), ("Anwani", "Mahali pa mwandishi wa barua, hupatikana juu kulia."),
         ("Salamu", "Maneno ya mwanzo ya barua, kama Mpendwa rafiki."), ("-a unganifu", "Kihusishi kinachounganisha nomino mbili, kama wa, la, cha."), ("Kihusishi cha sababu", "Kihusishi kinachoonyesha sababu, kama kwa sababu ya.")]

T = [
 dict(name="Kusikiliza kwa Kina: Sauti /b/ na /mb/",
  beats=[("Sauti /b/ hutamkwa kwa midomo miwili kukutana kisha kufunguka kwa ghafla, kama katika baba, bata, boga na bahati. Sauti /mb/ huanza na mdomo kufungwa kisha pua ihusike, kama katika mbwa, mbuzi, mbegu na mbele.", "Sauti /b/ na /mb/", ["/b/: baba, bata, boga, bahati", "/mb/: mbwa, mbuzi, mbegu, mbele", "/b/ hulipuka kwa midomo", "/mb/ huanza kwa mdomo uliofungwa"]),
         ("Kutamka vibaya kunaweza kubadilisha maana. Fanya mazoezi ya viungo vya mwili na maneno: bega, mbega, buni, mbuni, boga, mboga. Sikiliza kwa makini, rudia kwa sauti na utunge sentensi kuhusu mazoezi, kama Mbuzi anaruka mbele.", "Mazoezi ya matamshi", ["sikiliza kwa makini", "rudia kwa sauti", "linganisha: boga na mboga", "tunga sentensi kuhusu mazoezi"])],
  prac=[("sort", "Je, neno hili lina sauti /b/ au /mb/?", [("b", "/b/"), ("m", "/mb/")], [("Baba", "b"), ("Mbwa", "m"), ("Boga", "b"), ("Mbuzi", "m"), ("Bata", "b"), ("Mbegu", "m")]),
        ("act", "Mazoezi ya matamshi", "Tamka maneno yenye /b/ na /mb/.", ["Soma orodha: baba, mbwa, bata, mbuzi.", "Rudia mara tatu kwa sauti.", "Tunga sentensi mbili.", "Msomee mwenzako."])],
  rev=("tb", "Kutamka maneno yenye sauti /b/ na /mb/ kwa usahihi kunasaidiaje mawasiliano?", ["Sauti", "Mifano"], [["/b/", "baba, bata, boga, bahati"], ["/mb/", "mbwa, mbuzi, mbegu, mbele"]]),
  ex=("Andika maneno mawili yenye sauti /mb/. (alama 2)", "Mbwa na mbuzi."),
  quiz=[("m", "Neno lenye sauti /mb/ ni:", "mbwa", ["baba", "bata", "boga"]), ("m", "Neno lenye sauti /b/ ni:", "bata", ["mbuzi", "mbegu", "mbele"]), ("t", "Kutamka vibaya kunaweza kubadilisha maana ya neno.", True)]),
 dict(name="Kusoma kwa Mapana: Matini ya Kujichagulia",
  beats=[("Kusoma kwa mapana ni kusoma matini nyingi ulizojichagulia, kama vitabu, magazeti na makala za mtandaoni, kwa starehe na maarifa. Chagua matini inayokuvutia, kwa mfano kuhusu michezo na mazoezi, na uisome kwa utulivu.", "Kusoma kwa mapana", ["chagua matini inayokuvutia", "soma kwa utulivu", "andika maneno mapya", "eleza ujumbe wa matini"]),
         ("Baada ya kusoma, eleza ujumbe mkuu, wahusika au mambo muhimu, na maneno mapya uliyojifunza. Pendekeza matini hiyo kwa wenzako na uwaeleze sababu. Kusoma kwa mapana kunakuza msamiati, ufahamu na mazoea ya kusoma.", "Baada ya kusoma", ["ujumbe mkuu", "wahusika na mambo muhimu", "msamiati mpya", "pendekeza kwa wenzako"])],
  prac=[("order", "Panga hatua za kusoma kwa mapana", ["Chagua matini unayopenda", "Isome kwa utulivu", "Andika maneno mapya", "Eleza ujumbe wake", "Pendekeza kwa wenzako"]),
        ("act", "Ripoti ya kusoma", "Soma matini uliyojichagulia na utoe ripoti.", ["Andika jina la matini.", "Eleza ujumbe mkuu.", "Andika maneno mapya matatu.", "Wasilisha darasani."])],
  rev=("ul", "Unazingatia nini unaposoma matini uliyojichagulia?", ["Chagua matini inayokuvutia.", "Soma kwa utulivu na uandike <b>maneno mapya</b>.", "Eleza <b>ujumbe mkuu</b> wa matini.", "Pendekeza matini kwa wenzako."], True),
  ex=("Eleza faida mbili za kusoma kwa mapana. (alama 2)", "Hukuza msamiati na ufahamu."),
  quiz=[("m", "Kusoma kwa mapana ni kusoma:", "matini ulizojichagulia", ["kitabu kimoja tu", "mtihani pekee", "ubaoni tu"]), ("m", "Baada ya kusoma tunaeleza:", "ujumbe mkuu", ["rangi ya kitabu", "bei", "jina la duka"]), ("t", "Kusoma kwa mapana kunakuza msamiati.", True)]),
 dict(name="Insha za Kiuamilifu: Barua ya Kirafiki",
  beats=[("Barua ya kirafiki huandikiwa rafiki au jamaa kwa lugha ya kawaida. Ina sehemu hizi: anwani ya mwandishi juu kulia, tarehe, salamu, utangulizi, kiini cha barua, hitimisho, kimalizio na jina la mwandishi.", "Sehemu za barua", ["anwani ya mwandishi na tarehe", "salamu: Mpendwa rafiki", "utangulizi na kiini", "hitimisho, kimalizio, jina"]),
         ("Katika kiini, andika ujumbe wako, kwa mfano kuhusu mazoezi uliyofanya. Tumia lugha ya urafiki, sentensi fupi na wazi, na viakifishi sahihi. Maliza kwa maneno kama Wako akupendaye, kisha jina lako.", "Kuandika barua", ["lugha ya urafiki", "sentensi fupi na wazi", "viakifishi sahihi", "kimalizio: Wako akupendaye"])],
  prac=[("order", "Panga sehemu za barua ya kirafiki", ["Anwani ya mwandishi na tarehe", "Salamu", "Utangulizi", "Kiini cha barua", "Hitimisho", "Kimalizio na jina"]),
        ("act", "Andika barua", "Mwandikie rafiki barua kuhusu mazoezi unayofanya.", ["Anza kwa anwani na tarehe.", "Andika salamu na utangulizi.", "Eleza mazoezi unayofanya.", "Maliza kwa kimalizio na jina."])],
  rev=("ul", "Unazingatia nini unapoandika barua ya kirafiki?", ["<b>Anwani</b> na <b>tarehe</b> juu kulia.", "<b>Salamu</b> na utangulizi.", "<b>Kiini</b> chenye ujumbe.", "<b>Hitimisho</b>, kimalizio na jina la mwandishi.", "Lugha ya urafiki na viakifishi sahihi."]),
  ex=("Taja sehemu tatu za barua ya kirafiki. (alama 3)", "Anwani, salamu na kimalizio."),
  quiz=[("m", "Barua ya kirafiki huandikiwa:", "rafiki au jamaa", ["waziri pekee", "mwalimu mkuu pekee", "benki"]), ("m", "Salamu ya barua ya kirafiki ni:", "Mpendwa rafiki", ["Kwa mkurugenzi", "Mheshimiwa Spika", "Bwana mkubwa"]), ("t", "Anwani ya mwandishi huandikwa juu kulia.", True)]),
 dict(name="Vihusishi vya -a Unganifu na vya Sababu",
  beats=[("Kihusishi cha -a unganifu huunganisha nomino mbili na hubadilika kulingana na ngeli: wa, la, ya, cha, vya, za, pa, kwa. Mfano: mchezo wa mpira, shindano la riadha, kocha wa timu, viatu vya michezo, mazoezi ya mwili.", "-a unganifu", ["wa: mchezo wa mpira", "la: shindano la riadha", "vya: viatu vya michezo", "ya: mazoezi ya mwili"]),
         ("Vihusishi vya sababu huonyesha kwa nini jambo lilifanyika: kwa sababu ya, kwa ajili ya, kutokana na, kwa kuwa. Mfano: Tunafanya mazoezi kwa ajili ya afya. Alichoka kutokana na mbio ndefu.", "Vihusishi vya sababu", ["kwa sababu ya", "kwa ajili ya", "kutokana na", "kwa kuwa"])],
  prac=[("match", "Unganisha nomino na -a unganifu sahihi", [("mchezo ___ mpira", "wa"), ("shindano ___ riadha", "la"), ("viatu ___ michezo", "vya"), ("mazoezi ___ mwili", "ya")]),
        ("sort", "Je, ni kihusishi cha sababu au -a unganifu?", [("s", "Sababu"), ("u", "-a unganifu")], [("Kwa sababu ya", "s"), ("Wa", "u"), ("Kwa ajili ya", "s"), ("Cha", "u"), ("Kutokana na", "s")])],
  rev=("tb", "Vihusishi vya -a unganifu na vya sababu hutumiwaje?", ["Kihusishi", "Mfano"], [["-a unganifu", "mchezo wa mpira, shindano la riadha, viatu vya michezo"], ["Sababu", "kwa sababu ya, kwa ajili ya, kutokana na, kwa kuwa"]], True),
  ex=("Andika kihusishi cha sababu kimoja. (alama 1)", "Kwa ajili ya."),
  quiz=[("m", "Kihusishi cha sababu ni:", "kwa ajili ya", ["wa", "la", "cha"]), ("m", "Kamilisha: kiatu ___ mwanariadha", "cha", ["wa", "la", "vya"]), ("t", "-a unganifu hubadilika kulingana na ngeli.", True)]),
]
GAME = [("Kitamkwa kidogo katika lugha", "sauti"), ("Barua kwa rafiki", "barua ya kirafiki"), ("Kihusishi kinachounganisha nomino mbili", "-a unganifu"), ("Shughuli za mwili za kuimarisha afya", "mazoezi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
