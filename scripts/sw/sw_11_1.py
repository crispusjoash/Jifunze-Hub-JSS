"""Kiswahili Gredi ya 9: Mada 11 Haki za Kibinadamu"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "11-1", "Haki za Kibinadamu"
KIQ = ["Ni mambo gani ya kuzingatia unapozungumza katika sherehe?", "Unazingatia nini unaposoma matini kuhusu haki za binadamu?", "Ni mambo gani hufanya insha ya maelezo kuwa bora?", "Kwa nini ni muhimu kunyambua vitenzi katika kauli mbalimbali?"]
OUT = [("a", "Kuzungumza katika sherehe kwa kuzingatia adabu na muktadha"), ("b", "Kusoma kwa mapana matini kuhusu haki za binadamu na kueleza ujumbe wake"), ("c", "Kuandika insha ya maelezo kuhusu haki za kibinadamu"), ("d", "Kunyambua vitenzi katika kauli ya kutendana, kutendeana na kutendesha")]
GLOSS = [("Haki za binadamu", "Stahili za msingi za kila mtu, kama haki ya kuishi, kusoma na kuwa huru."), ("Sherehe", "Hafla ya kusherehekea tukio, kama harusi au kuhitimu."), ("Hotuba", "Mazungumzo rasmi ya mtu kwa hadhira."), ("Kauli", "Njia ya kunyambua kitenzi kuonyesha uhusiano wa kitendo."), ("Kutendana", "Kauli inayoonyesha kitendo cha pande mbili kinachofanyika kwa pamoja, kama pendana."),
         ("Kutendeana", "Kauli inayoonyesha pande mbili kufanyiana kitu, kama andikiana."), ("Kutendesha", "Kauli inayoonyesha kusababisha mtu atende, kama somesha."), ("Mnyambuliko", "Kubadilisha kitenzi kwa kuongeza viambishi.")]

T = [
 dict(name="Uzungumzaji katika Sherehe",
  beats=[("Katika sherehe kama harusi, mahafali au sikukuu ya kitaifa, watu huzungumza ili kusherehekea. Mzungumzaji huzingatia lugha ya adabu, sauti wazi, muda mfupi na ujumbe unaofaa. Mfano: kuwakaribisha wageni, kutoa shukrani na kutoa pongezi.", "Kuzungumza katika sherehe", ["lugha ya adabu na sauti wazi", "muda mfupi", "ujumbe unaofaa", "karibisha, shukuru, pongeza"]),
         ("Mzungumzaji katika sherehe ya haki za binadamu anaweza kusema: Waheshimiwa wageni, tunasherehekea siku ya haki za mtoto. Kila mtoto ana haki ya kusoma, kucheza na kuishi salama. Asanteni kwa kuja. Tumia salamu, ujumbe mkuu na shukrani.", "Mfano wa hotuba fupi", ["salamu kwa wageni", "ujumbe mkuu wa siku", "haki za mtoto", "shukrani mwishoni"])],
  prac=[("order", "Panga hotuba fupi ya sherehe", ["Salamu kwa wageni", "Utambulisho wa tukio", "Ujumbe mkuu", "Shukrani"]),
        ("act", "Hotuba ya sherehe", "Toa hotuba fupi kwenye sherehe ya shule.", ["Andika salamu.", "Eleza ujumbe mkuu.", "Shukuru wageni.", "Isome kwa sauti wazi."])],
  rev=("ul", "Ni mambo gani ya kuzingatia unapozungumza katika sherehe?", ["Lugha ya <b>adabu</b> na sauti wazi.", "Muda <b>mfupi</b> na ujumbe unaofaa.", "<b>Kukaribisha</b>, kushukuru na kupongeza.", "Kuzingatia hadhira na tukio."], True),
  ex=("Taja mambo mawili ya kuzingatia katika hotuba ya sherehe. (alama 2)", "Lugha ya adabu na muda mfupi."),
  quiz=[("m", "Hotuba ya sherehe huanza kwa:", "salamu", ["kuondoka", "hitimisho", "matusi"]), ("m", "Mzungumzaji sherehini hutumia lugha ya:", "adabu", ["matusi", "ghadhabu", "kejeli"]), ("t", "Shukrani huwa sehemu ya hotuba ya sherehe.", True)]),
 dict(name="Kusoma kwa Mapana: Matini ya Kujichagulia",
  beats=[("Chagua matini kuhusu haki za binadamu, kama tamko la haki za mtoto, hadithi kuhusu mtoto aliyepigania haki ya kusoma, au makala ya gazeti. Isome kwa makini, andika mambo muhimu na maneno mapya, na utafute ujumbe wa mwandishi.", "Kuchagua na kusoma", ["chagua matini kuhusu haki", "soma kwa makini", "andika maneno mapya", "tafuta ujumbe wa mwandishi"]),
         ("Baada ya kusoma, jadili: Ni haki gani zinatajwa? Ni nani anazikiuka? Jamii inawezaje kuzilinda? Eleza ulichojifunza kwa wenzako na uwapendekezee matini hiyo. Orodha ya haki: kuishi, kusoma, afya, uhuru na usalama.", "Kuchambua", ["ni haki gani zinatajwa?", "nani anazikiuka?", "jamii inazilindaje?", "pendekeza kwa wenzako"])],
  prac=[("match", "Unganisha haki na maana yake", [("Haki ya kusoma", "Kupata elimu"), ("Haki ya kuishi", "Kulindwa maisha"), ("Haki ya afya", "Kupata matibabu"), ("Uhuru", "Kuwa huru kutoa maoni")]),
        ("act", "Ripoti ya kusoma", "Soma makala kuhusu haki za binadamu na utoe ripoti.", ["Andika jina la makala.", "Taja haki mbili.", "Eleza ujumbe mkuu.", "Wasilishe darasani."])],
  rev=("ul", "Unazingatia nini unaposoma matini kuhusu haki za binadamu?", ["<b>Haki</b> zinazotajwa.", "Nani anazikiuka na jamii inazilindaje.", "Maneno mapya na <b>ujumbe</b> wa mwandishi.", "Kushirikisha wenzako."], True),
  ex=("Taja haki mbili za binadamu. (alama 2)", "Haki ya kusoma na haki ya kuishi."),
  quiz=[("m", "Haki ya kusoma ni haki ya:", "kupata elimu", ["kucheza tu", "kuimba tu", "kulala"]), ("m", "Haki za binadamu ni za:", "kila mtu", ["watu wachache", "watawala tu", "watu wazima tu"]), ("t", "Jamii inapaswa kulinda haki za watu.", True)]),
 dict(name="Insha za Kubuni: Maelezo",
  beats=[("Insha ya maelezo kuhusu haki za binadamu inaweza kueleza siku ya kuadhimisha haki za mtoto shuleni. Eleza mahali, watu waliokuwepo, shughuli zilizofanyika na hisia zako. Tumia vivumishi, vielezi na lugha inayochora picha.", "Maelezo ya tukio", ["eleza mahali", "eleza watu waliokuwepo", "eleza shughuli", "eleza hisia zako"]),
         ("Panga kwa utangulizi unaotambulisha tukio, kiini chenye sehemu za tukio kwa utaratibu, na hitimisho lenye maoni. Sifa ya insha bora: lugha fasaha, mpangilio, aya zinazoeleweka, msamiati sahihi na uakifishaji mzuri.", "Kupanga insha", ["utangulizi: tambulisha tukio", "kiini: sehemu kwa utaratibu", "hitimisho: maoni yako", "lugha fasaha, uakifishaji"])],
  prac=[("order", "Panga insha ya maelezo", ["Kichwa", "Utangulizi", "Maelezo ya mahali na watu", "Maelezo ya shughuli", "Hitimisho"]),
        ("act", "Eleza siku ya haki", "Eleza siku ya kuadhimisha haki za mtoto shuleni.", ["Eleza mahali.", "Eleza watu na shughuli.", "Eleza hisia zako.", "Maliza kwa maoni."])],
  rev=("ul", "Ni mambo gani hufanya insha ya maelezo kuwa bora?", ["<b>Utangulizi</b>, <b>kiini</b> na <b>hitimisho</b>.", "Maelezo ya <b>undani</b> kwa mpangilio.", "Lugha fasaha na <b>vivumishi</b>.", "Uakifishaji sahihi."]),
  ex=("Taja sehemu tatu za insha ya maelezo. (alama 3)", "Utangulizi, kiini na hitimisho."),
  quiz=[("m", "Insha ya maelezo:", "hueleza kwa undani", ["husimulia pekee", "hutaja jina tu", "huuliza maswali"]), ("m", "Sehemu ya mwisho ya insha ni:", "hitimisho", ["kichwa", "utangulizi", "anwani"]), ("t", "Insha bora ina uakifishaji sahihi.", True)]),
 dict(name="Mnyambuliko wa Vitenzi: Kutendana, Kutendeana na Kutendesha",
  beats=[("Kauli ya kutendana huonyesha pande mbili zikitenda kitu kwa pamoja: -ana. Mifano: pend-a → pendana; saidi-a → saidiana; sikia → sikilizana. Mfano: Watoto wanasaidiana kusoma. Kauli ya kutendeana huonyesha kufanyiana: -iana au -eana: andika → andikiana, pika → pikiana.", "Kutendana na kutendeana", ["pendana, saidiana", "-ana: pande mbili kwa pamoja", "andikiana, pikiana", "-iana/-eana: kufanyiana"]),
         ("Kauli ya kutendesha huonyesha kusababisha mtu atende: -esha au -isha. Mifano: soma → somesha, cheka → chekesha, lala → lalisha, andika → andikisha. Mfano: Mwalimu anawasomesha wanafunzi. Kunyambua vitenzi huongeza maana na kuifanya lugha iwe tajiri.", "Kutendesha", ["somesha, chekesha", "lalisha, andikisha", "-esha/-isha: kusababisha", "huongeza maana"])],
  prac=[("sort", "Je, kitenzi hiki ni cha kutendana au kutendesha?", [("a", "Kutendana"), ("s", "Kutendesha")], [("Pendana", "a"), ("Somesha", "s"), ("Saidiana", "a"), ("Chekesha", "s"), ("Sikilizana", "a"), ("Lalisha", "s")]),
        ("match", "Nyambua vitenzi", [("soma (kutendesha)", "somesha"), ("pika (kutendeana)", "pikiana"), ("saidia (kutendana)", "saidiana"), ("lala (kutendesha)", "lalisha")])],
  rev=("tb", "Kwa nini ni muhimu kunyambua vitenzi katika kauli mbalimbali?", ["Kauli", "Mfano"], [["Kutendana (-ana)", "pendana, saidiana"], ["Kutendeana (-iana)", "andikiana, pikiana"], ["Kutendesha (-esha, -isha)", "somesha, lalisha"]], True),
  ex=("Nyambua kitenzi soma katika kauli ya kutendesha. (alama 1)", "Somesha."),
  quiz=[("m", "Kutendana ni kauli ya:", "pande mbili kutenda kwa pamoja", ["kukataza", "kuuliza", "kuita"]), ("m", "Kutendesha ni:", "kusababisha mtu atende", ["kukataa", "kukimbia", "kulala"]), ("t", "Somesha ni kauli ya kutendesha.", True)]),
]
GAME = [("Stahili za msingi za kila mtu", "haki za binadamu"), ("Hafla ya kusherehekea", "sherehe"), ("Kubadilisha kitenzi kwa viambishi", "mnyambuliko"), ("Kauli ya kusababisha", "kutendesha")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
