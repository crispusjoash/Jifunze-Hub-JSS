"""Kiswahili Gredi ya 7: Mada 10 Kijithamini"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from swmod import *

ID, TITLE = "10-1", "Kijithamini"
KIQ = ["Nyimbo za kazi na za dini zina tofauti gani?", "Wahusika katika novela hutambulikanaje?", "Barua ya kuomba msamaha ina sehemu zipi?", "Vinyume vya nomino na vivumishi ni vipi?"]
OUT = [("a", "Kueleza sifa na maudhui ya nyimbo za kazi na nyimbo za dini"), ("b", "Kutambua wahusika na sifa zao katika novela"), ("c", "Kuandika barua rasmi ya kuomba msamaha kwa muundo na lugha ifaayo"), ("d", "Kutambua na kutumia vinyume vya nomino na vivumishi")]
GLOSS = [("Kijithamini", "Kujiona una thamani na kujiamini."), ("Wimbo wa kazi", "Wimbo unaoimbwa wakati wa kufanya kazi."), ("Mhusika", "Mtu au mnyama anayetenda katika kisa."), ("Barua rasmi", "Barua ya kikazi au ya heshima kwa mtu mkubwa au ofisi."), ("Kinyume", "Neno lenye maana kinyume cha neno lingine."), ("Msamaha", "Kuondolewa kosa au kusahewa.")]

T = [
 dict(name="Nyimbo: Nyimbo za Kazi na Nyimbo za Dini",
  beats=[("Nyimbo za kazi huimbwa wakati wa kufanya kazi, kama kulima, kuvua samaki na kubeba mizigo. Hupunguza uchovu, huleta ushirikiano na kuhimiza bidii. Mfano ni nyimbo za wakulima wakilima pamoja na kujithamini kazi yao.", "Nyimbo za kazi", ["huimbwa wakati wa kazi", "hupunguza uchovu", "huleta ushirikiano", "huhimiza bidii"]),
         ("Nyimbo za dini huimbwa ibadani kusifu Mungu, kuomba na kushukuru. Zina lugha ya heshima, huleta amani na hufundisha maadili. Linganisha nyimbo za kazi na za dini kwa maudhui, wakati wa kuimbwa na mdundo.", "Nyimbo za dini", ["huimbwa ibadani", "kusifu na kuomba", "kushukuru Mungu", "hufundisha maadili"])],
  prac=[("sort", "Je, huu ni wimbo wa kazi au wa dini?", [("k", "Wa kazi"), ("d", "Wa dini")], [("Wimbo wa wakulima shambani", "k"), ("Wimbo wa kusifu Mungu", "d"), ("Wimbo wa wavuvi mashuani", "k"), ("Wimbo wa kushukuru kanisani au msikitini", "d")]),
        ("act", "Imba na ujadili", "Imba wimbo wa kazi na wimbo wa dini kisha ujadili tofauti zake.", ["Imba wimbo wa kazi.", "Imba wimbo wa dini.", "Taja tofauti mbili.", "Wasilisha darasani."])],
  rev=("tb", "Nyimbo za kazi na za dini zina tofauti gani?", ["Aina", "Sifa"], [["Nyimbo za kazi", "Huimbwa kazini, hupunguza uchovu"], ["Nyimbo za dini", "Huimbwa ibadani, husifu na kuomba"]], True),
  ex=("Taja kazi moja ya wimbo wa kazi. (alama 1)", "Kupunguza uchovu."),
  quiz=[("m", "Wimbo wa kazi huimbwa:", "wakati wa kazi", ["ibadani", "wakati wa usingizi", "darasani tu"]), ("m", "Wimbo wa dini hutumiwa kwa:", "kusifu Mungu", ["kulima", "kuvua", "kucheza mpira"]), ("t", "Nyimbo za kazi huleta ushirikiano.", True)]),
 dict(name="Kusoma kwa Kina: Wahusika",
  beats=[("Wahusika ni watu au wanyama wanaotenda katika kisa. Wahusika wakuu hubeba kisa chote, kama Neema anayejiamini. Wahusika wasaidizi huwasaidia wakuu, kama rafiki, mwalimu au mzazi. Tambua wahusika katika novela uliyoteuliwa.", "Aina za wahusika", ["wakuu hubeba kisa", "wasaidizi huwasaidia", "rafiki, mwalimu, mzazi", "tambua wahusika"]),
         ("Sifa za wahusika hujulikana kupitia matendo, maneno, mavazi na maoni ya wengine. Mfano: mhusika anayesaidia wengine ni mkarimu, anayesema ukweli ni mwaminifu na anayeogopa kila kitu ni mwoga. Eleza sifa za wahusika wawili.", "Sifa za wahusika", ["kupitia matendo", "kupitia maneno", "mkarimu, mwaminifu", "mwoga, jasiri"])],
  prac=[("match", "Unganisha tabia na maana yake", [("Mkarimu", "Anayependa kusaidia wengine"), ("Mwaminifu", "Anayesema ukweli"), ("Jasiri", "Asiyeogopa hatari"), ("Mwoga", "Anayeogopa kwa urahisi")]),
        ("sort", "Je, mhusika huyu ni mkuu au msaidizi?", [("m", "Mkuu"), ("s", "Msaidizi")], [("Neema anayebeba kisa chote", "m"), ("Rafiki yake anayemsaidia", "s"), ("Mwalimu anayemshauri", "s"), ("Mvulana anayeongoza kisa", "m")])],
  rev=("ul", "Wahusika katika novela hutambulikanaje?", ["Kupitia <b>matendo</b> yao.", "Kupitia <b>maneno</b> wanayosema.", "Wapo <b>wakuu</b> na <b>wasaidizi</b>."], True),
  ex=("Taja njia mbili za kutambua sifa za mhusika. (alama 2)", "Matendo na maneno yake."),
  quiz=[("m", "Mhusika mkarimu ni yule anayependa:", "kusaidia", ["kuiba", "kugombana", "kudanganya"]), ("m", "Wahusika wakuu:", "hubeba kisa chote", ["hawapo", "hutokea mwishoni tu", "ni wanyama tu"]), ("t", "Sifa za mhusika huonekana kupitia matendo yake.", True)]),
 dict(name="Barua ya Kuomba Msamaha",
  beats=[("Barua rasmi ya kuomba msamaha huandikwa kwa mtu mkubwa, kama mwalimu mkuu, ukiomba kusamehewa kosa. Ni muhimu kwa sababu inaonyesha unyenyekevu, uwajibikaji na kujithamini kwa kujirekebisha.", "Umuhimu na ujumbe", ["kwa mtu mkubwa", "kuomba kusamehewa", "unyenyekevu", "kujirekebisha"]),
         ("Muundo wake: anwani ya mwandishi, tarehe, anwani ya mwandikiwa, salamu (Bw. au Bi.), kichwa kama YAH: KUOMBA MSAMAHA, mwili wenye kosa na ahadi ya kujirekebisha, kimalizio (Wako mtiifu) na jina. Lugha ni ya heshima.", "Muundo", ["anwani na tarehe", "salamu na kichwa", "mwili wenye ahadi", "Wako mtiifu na jina"])],
  prac=[("order", "Panga sehemu za barua ya kuomba msamaha", ["Anwani ya mwandishi na tarehe", "Anwani ya mwandikiwa", "Salamu na kichwa", "Mwili wa barua", "Kimalizio na jina"]),
        ("act", "Andika barua", "Andika barua fupi kwa mwalimu mkuu ukiomba msamaha kwa kuchelewa shuleni.", ["Andika anwani na tarehe.", "Andika kichwa cha barua.", "Kiri kosa na uahidi kujirekebisha.", "Malizia kwa Wako mtiifu."])],
  rev=("ol", "Barua ya kuomba msamaha ina sehemu zipi?", ["Anwani na tarehe", "Salamu na kichwa", "Mwili wenye kosa na ahadi", "Kimalizio na jina"]),
  ex=("Kimalizio cha barua rasmi ni kipi? (alama 1)", "Wako mtiifu."),
  quiz=[("m", "Barua ya kuomba msamaha ni barua:", "rasmi", ["ya kirafiki", "ya mapenzi", "ya utani"]), ("m", "Kimalizio cha barua rasmi ni:", "Wako mtiifu", ["Rafiki yako", "Kwaheri rafiki", "Wako mpenzi"]), ("t", "Barua ya kuomba msamaha hutumia lugha ya heshima.", True)]),
 dict(name="Vinyume vya Maneno",
  beats=[("Kinyume cha neno ni neno lenye maana kinyume chake. Vinyume vya nomino: furaha - huzuni, mwanga - giza, siku - usiku, urefu - ufupi, ukarimu - ubahili. Kujithamini ni kinyume cha kujidharau.", "Vinyume vya nomino", ["furaha - huzuni", "mwanga - giza", "siku - usiku", "ukarimu - ubahili"]),
         ("Vinyume vya vivumishi: refu - fupi, safi - chafu, jasiri - mwoga, mwema - mwovu, kubwa - dogo. Mfano: Mtoto jasiri hajidharau, lakini mwoga hujidharau. Tumia vinyume katika sentensi zako.", "Vinyume vya vivumishi", ["refu - fupi", "safi - chafu", "jasiri - mwoga", "mwema - mwovu"])],
  prac=[("match", "Unganisha neno na kinyume chake", [("Furaha", "Huzuni"), ("Mwanga", "Giza"), ("Jasiri", "Mwoga"), ("Safi", "Chafu")]),
        ("sort", "Je, neno hili ni nomino au kivumishi?", [("n", "Nomino"), ("v", "Kivumishi")], [("furaha", "n"), ("jasiri", "v"), ("giza", "n"), ("mwema", "v")])],
  rev=("tb", "Vinyume vya nomino na vivumishi ni vipi?", ["Neno", "Kinyume"], [["furaha", "huzuni"], ["mwanga", "giza"], ["jasiri", "mwoga"], ["refu", "fupi"]], True),
  ex=("Andika kinyume cha: safi, furaha. (alama 2)", "Chafu, huzuni."),
  quiz=[("m", "Kinyume cha mwanga ni:", "giza", ["furaha", "siku", "urefu"]), ("m", "Kinyume cha jasiri ni:", "mwoga", ["mwema", "safi", "mrefu"]), ("t", "Huzuni ni kinyume cha furaha.", True)]),
]
GAME = [("Kujiona una thamani", "kijithamini"), ("Mtu anayetenda katika kisa", "mhusika"), ("Neno lenye maana kinyume", "kinyume"), ("Wimbo wa wakulima wakilima", "kazi")]

def module():
    return build(ID, TITLE, KIQ, OUT, GLOSS, T, GAME)
