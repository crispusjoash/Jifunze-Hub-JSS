"""Kiswahili Gredi ya 9: Mada 14 Matumizi ya Kodi"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "14-1", "Matumizi ya Kodi"
KIQ = ["Unazingatia nini katika kutoa na kupokea mawaidha?", "Unazingatia nini unaposoma kwa ufahamu?", "Unazingatia nini unapoandika shajara?", "Nomino za udogo na ukubwa huundwaje?"]
OUT = [("a", "Kutoa na kupokea mawaidha kuhusu matumizi mazuri ya kodi"), ("b", "Kusoma kifungu kuhusu kodi kwa ufahamu na kujibu maswali"), ("c", "Kuandika shajara kuhusu kodi na maendeleo"), ("d", "Kuunda nomino za udogo na ukubwa kwa usahihi")]
GLOSS = [("Kodi", "Pesa ambazo wananchi na wafanyabiashara hulipa kwa serikali."), ("Mlipa kodi", "Mtu au kampuni inayolipa kodi."), ("Mamlaka ya Mapato", "Taasisi ya serikali inayokusanya kodi, kama KRA."), ("Maendeleo", "Mabadiliko mazuri katika jamii, kama barabara, shule na hospitali."), ("Udogo", "Hali ya nomino kuwa ndogo, kama kijiti au kitoto."),
         ("Ukubwa", "Hali ya nomino kuwa kubwa, kama jitu au jibwa."), ("Shajara", "Kitabu cha kuandika matukio na hisia za kila siku."), ("Uwajibikaji", "Kutimiza wajibu wako.")]

T = [
 dict(name="Mazungumzo: Mawaidha",
  beats=[("Kodi ni pesa ambazo wananchi hulipa kwa serikali. Serikali huzitumia kujenga shule, hospitali, barabara na kulipa walimu. Mawaidha kuhusu kodi huwakumbusha wananchi kulipa kodi kwa uaminifu na kuhakikisha pesa zinatumika vizuri.", "Kodi na mawaidha", ["wananchi hulipa kodi", "shule, hospitali, barabara", "lipa kwa uaminifu", "pesa zitumike vizuri"]),
         ("Mtoa mawaidha anasema: Lipeni kodi kwa wakati, kwani maendeleo yetu yanategemea. Pia tuulize matumizi ya kodi. Mpokeaji husikiliza, huuliza kwa adabu na hutumia ushauri. Methali husema: Haba na haba hujaza kibaba.", "Kutoa na kupokea", ["lipa kodi kwa wakati", "uliza kuhusu matumizi", "sikiliza na uulize kwa adabu", "haba na haba hujaza kibaba"])],
  prac=[("sort", "Je, ni matumizi mazuri ya kodi?", [("m", "Mazuri"), ("h", "Mabaya")], [("Kujenga shule", "m"), ("Kuiba pesa za umma", "h"), ("Kujenga barabara", "m"), ("Kutumia pesa kwa anasa", "h"), ("Kununua dawa za hospitali", "m")]),
        ("act", "Toa mawaidha", "Toa mawaidha kuhusu kulipa kodi.", ["Eleza kwa nini kodi ni muhimu.", "Tumia methali moja.", "Toa mfano wa maendeleo.", "Wenzako watoe maoni."])],
  rev=("ul", "Unazingatia nini katika kutoa na kupokea mawaidha?", ["Kuzungumza kwa <b>heshima</b> na utulivu.", "Kutoa <b>mifano</b> na methali.", "Kusikiliza kwa makini na kuuliza kwa adabu.", "Kuweka mawaidha katika vitendo."], True),
  ex=("Taja matumizi mawili ya kodi. (alama 2)", "Kujenga shule na barabara."),
  quiz=[("m", "Kodi hulipwa kwa:", "serikali", ["jirani", "rafiki", "mwalimu"]), ("m", "Kodi hutumika kujenga:", "shule na hospitali", ["nyumba za mtu binafsi tu", "sinema tu", "bustani ya mtu"]), ("t", "Wananchi wanapaswa kulipa kodi kwa uaminifu.", True)]),
 dict(name="Kusoma kwa Ufahamu",
  beats=[("Kifungu cha ufahamu kuhusu kodi kinaweza kueleza aina za kodi kama kodi ya mapato, ya ongezeko la thamani (VAT) na ya forodha. Soma kifungu mara mbili, ukizingatia wazo kuu, habari mahususi na maana ya msamiati.", "Kusoma kifungu", ["soma mara mbili", "wazo kuu", "habari mahususi", "maana ya msamiati"]),
         ("Jibu maswali kwa kutumia habari katika kifungu na kwa maneno yako. Unapoona neno gumu kama mlipa kodi au mamlaka, tazama muktadha. Tambua funzo: kodi ni mchango wa kila mtu kwa maendeleo ya nchi, na tunapaswa kuhakikisha inatumika vyema.", "Kujibu maswali", ["tumia habari katika kifungu", "maneno yako mwenyewe", "tazama muktadha wa neno", "funzo la kifungu"])],
  prac=[("match", "Unganisha neno na maana yake", [("Kodi", "Pesa za kulipa serikali"), ("Mlipa kodi", "Anayelipa kodi"), ("Maendeleo", "Mabadiliko mazuri ya jamii"), ("Mamlaka", "Taasisi yenye uwezo wa kusimamia")]),
        ("order", "Panga hatua za kusoma kwa ufahamu", ["Soma kichwa na kifungu", "Soma tena kwa makini", "Soma maswali", "Tafuta majibu", "Andika majibu kamili"])],
  rev=("ul", "Unazingatia nini unaposoma kwa ufahamu?", ["Soma <b>mara mbili</b>.", "Tambua <b>wazo kuu</b> na habari mahususi.", "Eleza maana ya msamiati <b>kimuktadha</b>.", "Jibu kwa majibu kamili."], True),
  ex=("Taja hatua mbili za kusoma kwa ufahamu. (alama 2)", "Kusoma mara mbili na kutafuta majibu."),
  quiz=[("m", "Mlipa kodi ni:", "anayelipa kodi", ["anayepokea kodi", "anayekataa", "mgeni"]), ("m", "Maana ya neno gumu hupatikana katika:", "muktadha", ["jina la mwandishi", "tarehe", "picha"]), ("t", "Kodi huchangia maendeleo ya nchi.", True)]),
 dict(name="Insha za Kiuamilifu: Shajara",
  beats=[("Shajara ni rekodi ya matukio ya siku na hisia za mwandishi. Huandikwa kwa nafsi ya kwanza na wakati uliopita, ikiwa na tarehe. Shajara kuhusu kodi inaweza kueleza safari ya kulipa kodi, au siku uliyoona barabara mpya iliyojengwa kwa kodi.", "Shajara ya siku", ["tarehe na siku", "nafsi ya kwanza", "wakati uliopita", "matukio na hisia"]),
         ("Mfano: Jumanne, 12 Machi. Leo nilienda na baba kulipa kodi. Nilijifunza kuwa kodi inajenga shule yetu. Nilifurahi sana. Nitawaambia wenzangu wajue umuhimu wa kodi. Shajara iwe fupi, ya kweli na ya siri, ikionyesha hisia zako.", "Mfano wa shajara", ["Jumanne, 12 Machi", "leo nilienda na baba", "nilijifunza na nilifurahi", "nitawaambia wenzangu"])],
  prac=[("sort", "Je, ni sifa ya shajara?", [("y", "Ni sifa"), ("n", "Si sifa")], [("Tarehe na siku", "y"), ("Nafsi ya kwanza", "y"), ("Salamu ya barua rasmi", "n"), ("Hisia za mwandishi", "y"), ("Anwani ya mwandikiwa", "n")]),
        ("act", "Andika shajara", "Andika shajara ya siku uliyojifunza kuhusu kodi.", ["Andika siku na tarehe.", "Simulia tukio.", "Eleza hisia zako.", "Andika ulichojifunza."])],
  rev=("ul", "Unazingatia nini unapoandika shajara?", ["<b>Tarehe</b> na siku.", "<b>Nafsi ya kwanza</b> na wakati uliopita.", "<b>Matukio</b> ya siku na <b>hisia</b> zako.", "Funzo ulilopata."]),
  ex=("Taja sifa mbili za shajara. (alama 2)", "Tarehe na nafsi ya kwanza."),
  quiz=[("m", "Shajara huandikwa kwa:", "nafsi ya kwanza", ["nafsi ya pili", "nafsi ya nne", "nafsi ya tano"]), ("m", "Shajara ina:", "tarehe", ["anwani ya posta", "kimalizio cha barua", "nembo ya ofisi"]), ("t", "Shajara huonyesha hisia za mwandishi.", True)]),
 dict(name="Udogo na Ukubwa wa Nomino",
  beats=[("Udogo wa nomino huonyesha kitu kidogo au cha kuhurumia. Hutumia viambishi ki- na vi-, kama kijiti, kitoto, kikapu kidogo, kitabu-kitabu. Ngeli ya KI-VI. Mfano: mtoto → kitoto; mti → kijiti; mtu → kijitu; jiwe → kijiwe.", "Udogo", ["mtoto → kitoto", "mti → kijiti", "jiwe → kijiwe", "ngeli ya KI-VI"]),
         ("Ukubwa wa nomino huonyesha kitu kikubwa, kwa kutumia ji- na ma-: jitu, jibwa, jumba, joka. Ngeli ya LI-YA. Mfano: mtu → jitu; mbwa → jibwa; nyumba → jumba; mti → jiti. Zingatia upatanisho: Jitu hilo limekuja.", "Ukubwa", ["mtu → jitu", "mbwa → jibwa", "nyumba → jumba", "ngeli ya LI-YA"])],
  prac=[("match", "Unda udogo na ukubwa", [("Mtoto (udogo)", "kitoto"), ("Mti (udogo)", "kijiti"), ("Mtu (ukubwa)", "jitu"), ("Nyumba (ukubwa)", "jumba")]),
        ("sort", "Je, nomino hii ni ya udogo au ukubwa?", [("d", "Udogo"), ("k", "Ukubwa")], [("Kijiti", "d"), ("Jitu", "k"), ("Kitoto", "d"), ("Jumba", "k"), ("Kijiwe", "d"), ("Jibwa", "k")])],
  rev=("tb", "Nomino za udogo na ukubwa huundwaje?", ["Hali", "Mifano"], [["Udogo (ki-, vi-)", "mtoto → kitoto; mti → kijiti"], ["Ukubwa (ji-, ma-)", "mtu → jitu; nyumba → jumba"]], True),
  ex=("Andika udogo wa mti. (alama 1)", "Kijiti."),
  quiz=[("m", "Udogo wa mtoto ni:", "kitoto", ["jitoto", "mtoto", "toto"]), ("m", "Ukubwa wa nyumba ni:", "jumba", ["kinyumba", "nyumba", "numba"]), ("t", "Ukubwa wa mtu ni jitu.", True)]),
]
GAME = [("Pesa wanazolipa wananchi kwa serikali", "kodi"), ("Anayelipa kodi", "mlipa kodi"), ("Hali ya kuwa kidogo", "udogo"), ("Mabadiliko mazuri ya jamii", "maendeleo")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
