"""Kiswahili Gredi ya 7: Mada 3 Uhuru wa Wanyama"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "3-1", "Uhuru wa Wanyama"
KIQ = ["Fasihi andishi na fasihi simulizi hutofautianaje?", "Novela ni nini na ina sifa zipi?", "Unaandikaje insha ya kubuni kwa kutumia vidokezo?", "Nomino za wingi na za vitenzi-jina ni zipi?"]
OUT = [("a", "Kueleza maana ya fasihi na kutofautisha fasihi simulizi na andishi"), ("b", "Kueleza maana na sifa za novela kama utanzu wa fasihi andishi"), ("c", "Kuandaa vidokezo na kuandika insha ya kubuni"), ("d", "Kutambua na kutumia nomino za wingi na za vitenzi-jina")]
GLOSS = [("Fasihi", "Sanaa inayotumia lugha kuwasilisha ujumbe."), ("Fasihi simulizi", "Fasihi inayopitishwa kwa mdomo, kama hadithi na methali."), ("Fasihi andishi", "Fasihi iliyoandikwa, kama novela na mashairi."), ("Novela", "Kitabu cha kubuni kilicho kirefu kuliko hadithi fupi lakini kifupi kuliko riwaya."), ("Kidokezo", "Wazo fupi linalokumbusha jambo la kuandika."), ("Kitenzi-jina", "Kitenzi kinachotumiwa kama nomino, kama kulinda.")]

T = [
 dict(name="Tanzu za Fasihi: Fasihi Andishi na Simulizi",
  beats=[("Fasihi ni sanaa inayotumia lugha kuwasilisha ujumbe kwa njia ya kuvutia. Ina tanzu mbili kuu: fasihi simulizi na fasihi andishi. Fasihi simulizi hupitishwa kwa mdomo na kusimuliwa kutoka kizazi hadi kizazi.", "Maana ya fasihi", ["sanaa ya lugha", "tanzu mbili kuu", "simulizi: kwa mdomo", "andishi: kwa maandishi"]),
         ("Mifano ya fasihi simulizi ni hadithi, methali, vitendawili na nyimbo. Mifano ya fasihi andishi ni novela, riwaya, tamthilia na mashairi. Hadithi ya Sungura na Fisi kuhusu wanyama ni fasihi simulizi iwapo husimuliwa kwa mdomo.", "Mifano", ["hadithi, methali", "vitendawili, nyimbo", "novela, riwaya", "tamthilia, mashairi"])],
  prac=[("sort", "Je, utungo huu ni wa fasihi simulizi au andishi?", [("s", "Simulizi"), ("a", "Andishi")], [("Methali", "s"), ("Novela", "a"), ("Kitendawili", "s"), ("Riwaya", "a"), ("Wimbo wa kienyeji", "s"), ("Tamthilia", "a")]),
        ("act", "Wasilisha utungo", "Wasilisha kwa wenzako hadithi fupi ya wanyama unayoijua.", ["Chagua hadithi.", "Isimulie darasani.", "Taja ujumbe wake.", "Sema ni simulizi au andishi."])],
  rev=("tb", "Fasihi andishi na fasihi simulizi hutofautianaje?", ["Utanzu", "Mifano"], [["Fasihi simulizi", "hadithi, methali, vitendawili, nyimbo"], ["Fasihi andishi", "novela, riwaya, tamthilia, mashairi"]], True),
  ex=("Taja tanzu mbili kuu za fasihi. (alama 2)", "Fasihi simulizi na fasihi andishi."),
  quiz=[("m", "Methali ni fasihi:", "simulizi", ["andishi tu", "ya kidijitali tu", "ya kigeni tu"]), ("m", "Utungo wa fasihi andishi ni:", "novela", ["kitendawili", "methali", "wimbo wa kienyeji"]), ("t", "Fasihi ni sanaa inayotumia lugha.", True)]),
 dict(name="Kusoma kwa Kina: Novela",
  beats=[("Novela ni kitabu cha kubuni kilicho kirefu kuliko hadithi fupi lakini kifupi kuliko riwaya. Ni utanzu wa fasihi andishi. Novela husimulia kisa kimoja kikuu, kama kisa cha mnyama aliyeokolewa na wanafunzi.", "Maana ya novela", ["kitabu cha kubuni", "kirefu kuliko hadithi fupi", "kifupi kuliko riwaya", "fasihi andishi"]),
         ("Sifa za novela ni wahusika wachache, mandhari machache, kisa kimoja kikuu na ujumbe wazi. Tafiti maktabani au mtandaoni kuhusu sifa za novela na uwaelezee wenzako. Kusoma novela hukuza stadi ya kusoma.", "Sifa za novela", ["wahusika wachache", "mandhari machache", "kisa kimoja kikuu", "ujumbe wazi"])],
  prac=[("sort", "Je, sifa hii ni ya novela au si ya novela?", [("n", "Ya novela"), ("h", "Si ya novela")], [("Wahusika wachache", "n"), ("Hukaririwa kwa mdomo bila kuandikwa", "h"), ("Kisa kimoja kikuu", "n"), ("Ni kirefu mno kuliko riwaya", "h")]),
        ("act", "Tafiti novela", "Tafiti sifa za novela na uziwasilishe darasani.", ["Tafuta maana ya novela.", "Andika sifa nne.", "Wasilisha kwa wenzako.", "Pokea maoni yao."])],
  rev=("ul", "Novela ni nini na ina sifa zipi?", ["Ni kitabu cha <b>kubuni</b> cha fasihi andishi.", "Kina <b>wahusika</b> na mandhari machache.", "Husimulia <b>kisa kimoja</b> kikuu chenye ujumbe."], True),
  ex=("Taja sifa mbili za novela. (alama 2)", "Wahusika wachache na kisa kimoja kikuu."),
  quiz=[("m", "Novela ni utanzu wa fasihi:", "andishi", ["simulizi", "ya mdomo tu", "ya vitendawili"]), ("m", "Novela husimulia kisa:", "kimoja kikuu", ["kisichokuwa na mwisho", "mamia ya visa", "bila wahusika"]), ("t", "Kusoma novela hukuza stadi ya kusoma.", True)]),
 dict(name="Insha za Kubuni",
  beats=[("Insha ya kubuni ni insha ya kisa kinachotungwa. Anza kwa kuteua mada, kama Siku niliyomwokoa mnyama. Kisha teua ujumbe unaolingana na mada, kwa mfano wanyama wana haki ya kuishi huru.", "Mada na ujumbe", ["teua mada", "teua ujumbe unaolingana", "mada: Siku niliyomwokoa mnyama", "ujumbe: wanyama wana haki"]),
         ("Vidokezo ni mawazo mafupi ya kukuongoza. Jadiliana na wenzako, kisha uandike vidokezo kama kukutana na mnyama, kumsaidia, kumwachia huru na kufurahi. Tumia vidokezo hivyo kuandika insha nzima kwa aya.", "Vidokezo", ["jadiliana na wenzako", "andika vidokezo", "kutana, saidia, achilia", "andika insha nzima"])],
  prac=[("order", "Panga hatua za kuandika insha ya kubuni", ["Teua mada", "Teua ujumbe", "Jadili vidokezo", "Andika vidokezo", "Andika insha kamili"]),
        ("act", "Andika vidokezo", "Andika vidokezo vitano vya insha: Siku niliyomwokoa mnyama.", ["Andika mada.", "Andika vidokezo vitano.", "Vilinganishe na mada.", "Andika aya ya kwanza."])],
  rev=("ol", "Unaandikaje insha ya kubuni kwa kutumia vidokezo?", ["Teua mada na ujumbe", "Jadili vidokezo", "Andika vidokezo", "Andika insha kwa aya"]),
  ex=("Vidokezo ni nini? (alama 2)", "Mawazo mafupi yanayokuongoza kuandika insha."),
  quiz=[("m", "Hatua ya kwanza ya kuandika insha ni kuteua:", "mada", ["jalada", "bei", "mwandishi"]), ("m", "Vidokezo ni:", "mawazo mafupi", ["insha nzima", "majina ya watu", "alama za mwisho"]), ("t", "Vidokezo vinapaswa kulingana na mada.", True)]),
 dict(name="Nomino za Wingi na za Vitenzi-jina",
  beats=[("Nomino za wingi huonyesha zaidi ya kitu kimoja. Mifano: mnyama - wanyama, mtoto - watoto, kitabu - vitabu, mti - miti, ndege - ndege. Mfano: Wanyama wana haki ya kuishi huru.", "Nomino za wingi", ["mnyama - wanyama", "mtoto - watoto", "kitabu - vitabu", "mti - miti"]),
         ("Nomino za vitenzi-jina hutumia kitenzi kama nomino kwa kuongeza ku-. Mifano ni kulinda, kulisha, kuwinda na kucheza. Mfano: Kulinda wanyama ni wajibu wetu. Kuwinda ovyo ni kosa.", "Vitenzi-jina", ["kulinda, kulisha", "kuwinda, kucheza", "kitenzi kama nomino", "Kulinda wanyama ni wajibu"])],
  prac=[("match", "Unganisha umoja na wingi", [("Mnyama", "Wanyama"), ("Mtoto", "Watoto"), ("Kitabu", "Vitabu"), ("Mti", "Miti")]),
        ("sort", "Je, neno hili ni nomino ya wingi au kitenzi-jina?", [("w", "Nomino ya wingi"), ("k", "Kitenzi-jina")], [("watoto", "w"), ("kulinda", "k"), ("vitabu", "w"), ("kulisha", "k")])],
  rev=("tb", "Nomino za wingi na za vitenzi-jina ni zipi?", ["Aina", "Mifano"], [["Nomino za wingi", "wanyama, watoto, vitabu, miti"], ["Vitenzi-jina", "kulinda, kulisha, kuwinda"]], True),
  ex=("Andika wingi wa: mnyama, mti. (alama 2)", "Wanyama, miti."),
  quiz=[("m", "Wingi wa kitabu ni:", "vitabu", ["kitabus", "mitabu", "watabu"]), ("m", "Kitenzi-jina ni:", "kulisha", ["wanyama", "vitabu", "miti"]), ("t", "Kulinda wanyama ni kitenzi-jina kinachotumiwa kama nomino.", True)]),
]
GAME = [("Sanaa inayotumia lugha", "fasihi"), ("Kitabu cha kubuni kifupi kuliko riwaya", "novela"), ("Wazo fupi la kukuongoza kuandika", "kidokezo"), ("Wingi wa mnyama", "wanyama")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
