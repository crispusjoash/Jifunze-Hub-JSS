"""Mifano iliyotatuliwa ya Kiswahili Gredi ya 8 (Kiswahili kote). Faili za baadaye hushinda za awali."""
K = 'grade8/kiswahili'
WORKED = {}

# ---- 1.1 Usafi wa sehemu za umma
WORKED[(K, '1-1', 1)] = [
 ('Mahojiano: wewe ni mhoji, mhojiwa ni mhudumu wa soko. Andika maswali matatu.', [('Salimia kwanza: "Hujambo mama?"', 'Adabu ya mahojiano.'), ('Swali la 1: "Soko hili husafishwa mara ngapi?"', 'Swali la wazi.'), ('Swali la 2: "Takataka huenda wapi?"', 'Swali la pili.'), ('Shukuru mwishoni: "Asante kwa muda wako."', 'Kufunga kwa heshima.')], 'Hujambo mama? Soko hili husafishwa mara ngapi? Takataka huenda wapi? Asante kwa muda wako.'),
 ('Mhojiwa anafaa kujibu vipi swali "Soko husafishwa mara ngapi?"', [('Jibu moja kwa moja', 'Mara mbili kwa wiki.'), ('Ongeza maelezo mafupi', 'Siku za Jumatatu na Ijumaa.'), ('Tumia lugha ya heshima', 'Asante kwa swali.')], 'Husafishwa mara mbili kwa wiki, Jumatatu na Ijumaa.')]
WORKED[(K, '1-1', 2)] = [
 ('Kifungu: "Juma alipita sokoni akaona takataka nyingi. Alichukua fagio akazifagia. Wafanyabiashara walimshukuru." Nani alifagia takataka?', [('Soma kifungu', 'Tafuta mtendaji.'), ('Aliyechukua fagio ni Juma', 'Kitendo cha kufagia.'), ('Jibu: Juma', 'Jibu.')], 'Juma'),
 ('Wafanyabiashara walifanya nini baada ya Juma kufagia?', [('Tafuta sentensi ya mwisho', 'Walimshukuru.'), ('Jibu', 'Walimshukuru.')], 'Walimshukuru Juma.')]
WORKED[(K, '1-1', 3)] = [
 ('Tumia alama ya hisi: "Lo nimekanyaga kinyesi" Sahihisha.', [('Hisi huonyesha mshangao au hasira', 'Maana ya alama.'), ('Weka alama (!) baada ya neno la mshangao', 'Alama ya hisi.'), ('Andika: Lo! Nimekanyaga kinyesi.', 'Sentensi kamili.')], 'Lo! Nimekanyaga kinyesi.'),
 ('Tumia ritifaa: "Ng ombe wa Juma wamefika." Rekebisha.', [('Ritifaa (\') huonyesha herufi iliyoachwa', 'Maana.'), ('Weka kwenye ng\'ombe', 'ng\'ombe')], 'Ng\'ombe wa Juma wamefika.')]
WORKED[(K, '1-1', 4)] = [
 ('Jaza kiwakilishi cha nafsi: "___ nimefagia uwanja." (Mimi)', [('"nimefagia" ina "ni-" ya nafsi ya kwanza', 'Kiambishi.'), ('Kiwakilishi: mimi', 'Jibu.')], 'Mimi nimefagia uwanja.'),
 ('Chagua kionyeshi: "___ kikapu ni changu." (hiki / hicho)', [('Kikapu kiko karibu nami', 'Karibu: hiki.'), ('Hiki kikapu ni changu', 'Sentensi.')], 'Hiki kikapu ni changu.'),
 ('Kiwakilishi cha idadi: "___ wawili wamefika." (Wao)', [('Wao ni nafsi ya tatu wingi', 'Wawili wanaelezwa.'), ('Wao wawili wamefika', 'Sentensi.')], 'Wao wawili wamefika.')]

# ---- 2.1 Matumizi yafaayo ya burudani / mazoezi (sauti /g/ na /gh/)
WORKED[(K, '2-1', 1)] = [
 ('Tamka kwa usahihi na tenganisha /g/ na /gh/: gari, goma, ghali, ghorofa.', [('gari na goma yana /g/', 'Sauti ya koo kwa nguvu.'), ('ghali na ghorofa yana /gh/', 'Sauti ya msuguo kooni.'), ('Soma kila neno polepole', 'Mazoezi.')], '/g/: gari, goma; /gh/: ghali, ghorofa'),
 ('Tunga sentensi yenye /gh/.', [('Chagua neno lenye /gh/', 'ghali.'), ('Andika', 'Kitabu hiki ni ghali.')], 'Kitabu hiki ni ghali.')]
WORKED[(K, '2-1', 2)] = [
 ('Soma matini kwa mapana: eleza ujumbe wa kifungu "Burudani nzuri hujenga afya na urafiki."', [('Soma mara mbili', 'Kuelewa.'), ('Tafuta wazo kuu', 'Burudani hujenga afya na urafiki.'), ('Andika ujumbe', 'Tuchague burudani nzuri.')], 'Tuchague burudani nzuri.'),
 ('Andika funzo moja kutoka kifungu hicho.', [('Funzo linatoka katika wazo kuu', 'Burudani nzuri hujenga urafiki.'), ('Andika kwa maneno yako', 'Michezo hutuunganisha.')], 'Michezo hutuunganisha.')]
WORKED[(K, '2-1', 3)] = [
 ('Andika barua ya kutoa shukrani kwa rafiki aliyekupa zawadi. Andika sehemu zote.', [('Anwani yako na tarehe juu kulia', 'Mahali pa kwanza.'), ('Salamu: Mpendwa Hawa,', 'Barua ya kirafiki.'), ('Mwili: "Nakushukuru kwa kitabu ulichonipa."', 'Shukrani.'), ('Kimalizio: Rafiki yako, Zawadi', 'Maliza kwa jina.')], 'Mpendwa Hawa, nakushukuru kwa kitabu ulichonipa. Rafiki yako, Zawadi.'),
 ('Ongeza sentensi ya pili ya mwili inayoeleza faida ya zawadi.', [('Taja zawadi', 'Kitabu.'), ('Taja faida', 'Kitanisaidia kusoma.')], 'Kitabu hicho kitanisaidia kusoma.')]
WORKED[(K, '2-1', 4)] = [
 ('Jaza kiwakilishi cha sifa: "Mtoto ___ ni mrefu." (yule mrefu)', [('Kiwakilishi huchukua nafasi ya nomino', 'Maana.'), ('Yule ni mrefu', 'Sentensi.')], 'Yule ni mrefu.'),
 ('Tumia kiulizi: "___ amekuja?" (Nani)', [('Swali kuhusu mtu', 'Nani.'), ('Nani amekuja?', 'Sentensi.')], 'Nani amekuja?'),
 ('Kiwakilishi cha pekee: "___ yake ndiyo bora." (Pekee)', [('Pekee humaanisha moja tu', 'Maana.'), ('Kazi yake pekee ndiyo bora', 'Sentensi.')], 'Kazi yake pekee ndiyo bora.')]

# ---- 3.1 Dhiki zinazokumba wanyama
WORKED[(K, '3-1', 1)] = [
 ('Taja sifa tatu za mighani na uzihusishe na shujaa wa kisa.', [('Mhusika mkuu ni shujaa mwenye nguvu za kipekee', 'Sifa 1.'), ('Hupigana na adui hatari', 'Sifa 2.'), ('Hushinda na kuokoa jamii', 'Sifa 3.')], 'Shujaa mwenye nguvu, hupigana na adui, huokoa jamii'),
 ('Simulia mighani kwa sentensi tatu kuhusu shujaa Fumo Liyongo.', [('Mwanzo: Fumo Liyongo alikuwa mwenye nguvu', 'Utangulizi.'), ('Kati: alipigana na maadui', 'Tukio.'), ('Mwisho: watu walimkumbuka daima', 'Hitimisho.')], 'Fumo Liyongo alikuwa mwenye nguvu; alipigana na maadui; watu walimkumbuka daima.')]
WORKED[(K, '3-1', 2)] = [
 ('Kutoka tamthilia: "NYANI: Ninakufa njaa!" Eleza ujumbe.', [('Mnyama anaonyesha dhiki', 'Njaa.'), ('Dhiki husababishwa na uhaba wa chakula', 'Sababu.'), ('Ujumbe: tuwasaidie wanyama', 'Funzo.')], 'Tuwasaidie wanyama wenye njaa.'),
 ('Taja kitu kinachoonyesha kuwa maneno ni ya tamthilia.', [('Jina la mhusika kabla ya nukta mbili', 'NYANI:'), ('Maelezo ya jukwaani kwenye mabano', 'Dalili.')], 'Majina ya wahusika na maelekezo ya jukwaani.')]
WORKED[(K, '3-1', 3)] = [
 ('Panga insha ya masimulizi kuhusu "Mbwa aliyepotea".', [('Utangulizi: wahusika na mahali', 'Mimi na mbwa wangu Simba.'), ('Mwili: mbwa alipotea; tulimtafuta; tukampata', 'Matukio kwa mfuatano.'), ('Hitimisho: funzo', 'Tuwatunze wanyama.')], 'Utangulizi, mwili na hitimisho'),
 ('Andika sentensi ya kwanza ya insha hiyo.', [('Taja wakati', 'Jumapili moja.'), ('Taja tukio', 'mbwa wangu alipotea.')], 'Jumapili moja mbwa wangu Simba alipotea.')]
WORKED[(K, '3-1', 4)] = [
 ('Jaza kimilikishi: "Mbuzi ___ ni mweupe." (wangu)', [('Mbuzi ni wa ngeli ya I-ZI/ A-WA', 'Ngeli.'), ('Kimilikishi cha "mimi": wangu', 'Upatanisho.')], 'Mbuzi wangu ni mweupe.'),
 ('Tumia kisisitizi: "Mbwa ___ ndiye aliyebweka." (yule yule)', [('Kisisitizi husisitiza mtu au kitu hicho hicho', 'Maana.'), ('Mbwa yule yule ndiye aliyebweka', 'Sentensi.')], 'Mbwa yule yule ndiye aliyebweka.')]

# ---- 4.1 Matumizi bora ya maliasili
WORKED[(K, '4-1', 1)] = [
 ('Taja sifa mbili za visasili.', [('Husimulia asili ya jambo', 'Sifa 1.'), ('Huhusisha nguvu zisizo za kawaida', 'Sifa 2.')], 'Husimulia asili na huhusisha nguvu zisizo za kawaida'),
 ('Simulia kisasili "Kwa nini kobe ana gamba" kwa sentensi tatu.', [('Mwanzo: kobe alijiona mjanja', 'Kisa.'), ('Kati: aliruka kutoka juu akaanguka', 'Tukio.'), ('Mwisho: gamba lilipasuka akaliunga, hivyo ana gamba lenye nyufa', 'Asili.')], 'Kobe alijiona mjanja; aliruka akaanguka; ndiyo sababu gamba lake lina nyufa.')]
WORKED[(K, '4-1', 2)] = [
 ('Soma kwa ufasaha: "Misitu hutupa hewa safi na mvua." Pumzika wapi?', [('Pumzika baada ya "Misitu"?', 'Hapana, sentensi ni fupi.'), ('Soma bila kukwama', 'Kasi ya wastani.'), ('Shusha sauti mwishoni', 'Kiimbo.')], 'Soma sentensi kwa mkupuo na ushushe sauti mwishoni.'),
 ('Maneno 90 husomwa kwa sekunde 45. Maneno mangapi kwa dakika?', [('90 / 45 = 2 kwa sekunde', 'Gawanya.'), ('2 x 60 = 120', 'Dakika.')], 'Maneno 120 kwa dakika')]
WORKED[(K, '4-1', 3)] = [
 ('Andika utangulizi wa insha kuhusu maliasili.', [('Eleza maliasili ni nini', 'Vitu vya asili vyenye faida.'), ('Taja mifano', 'Misitu, maji na ardhi.')], 'Maliasili ni vitu vya asili vyenye faida kama misitu, maji na ardhi.'),
 ('Mti mmoja hutoa hewa kwa watu 4. Miti 25 hutoa kwa watu wangapi?', [('25 x 4', 'Zidisha.'), ('= 100', 'Jibu.')], 'Watu 100')]
WORKED[(K, '4-1', 4)] = [
 ('Tumia hali ya mazoea: "Mama ___ kuni kila siku." (hukusanya)', [('Hali ya mazoea hutumia hu-', 'Kanuni.'), ('Mama hukusanya kuni kila siku', 'Sentensi.')], 'Mama hukusanya kuni kila siku.'),
 ('Tumia hali timilifu: "Wao ___ miti." (wamepanda)', [('Hali timilifu hutumia -me-', 'Kanuni.'), ('Wao wamepanda miti', 'Sentensi.')], 'Wao wamepanda miti.')]

# ---- 5.1 Majukumu ya kijinsia
WORKED[(K, '5-1', 1)] = [
 ('Sikiliza maagizo: "Chukua ufagio, fagia darasa, kisha tupa takataka." Yatekeleze kwa mpangilio.', [('Hatua ya 1: chukua ufagio', 'Agizo la kwanza.'), ('Hatua ya 2: fagia darasa', 'Agizo la pili.'), ('Hatua ya 3: tupa takataka', 'Agizo la mwisho.')], 'Ufagio, kufagia, kutupa takataka'),
 ('Agizo lilianza na nini?', [('Sikiliza neno la kwanza', 'Chukua.')], 'Kuchukua ufagio')]
WORKED[(K, '5-1', 2)] = [
 ('Kifungu: "Mama Amina ni mhandisi. Baba yake hupika." Mama Amina ni nani kikazi?', [('Soma sentensi ya kwanza', 'Mhandisi.')], 'Mhandisi'),
 ('Kifungu kinaondoa mtazamo gani?', [('Wanawake huwa wahandisi, wanaume hupika', 'Kinakanusha.'), ('Mtazamo: kazi ni za jinsia moja', 'Mtazamo hasi.')], 'Kwamba kazi fulani ni za jinsia moja tu')]
WORKED[(K, '5-1', 3)] = [
 ('Andika insha ya maelekezo ya kupika ugali kwa mpangilio.', [('Hatua 1: chemsha maji', 'Kwanza.'), ('Hatua 2: weka unga polepole', 'Kisha.'), ('Hatua 3: koroga hadi uive', 'Mwishowe.')], 'Chemsha maji, weka unga, koroga hadi uive.'),
 ('Tumia maneno ya mfuatano katika sentensi.', [('Kwanza, kisha, mwishowe', 'Maneno ya mpangilio.'), ('Kwanza chemsha maji, kisha weka unga.', 'Sentensi.')], 'Kwanza chemsha maji, kisha weka unga.')]
WORKED[(K, '5-1', 4)] = [
 ('Tumia wakati uliopita hali timilifu: "Alikuwa ___ kabla ya kuja." (amepika)', [('Hali timilifu huonyesha tendo lililokamilika', 'Maana.'), ('Alikuwa amepika', 'Sentensi.')], 'Alikuwa amepika kabla ya kuja.'),
 ('Andika: "Walikuwa wamelala wakati wa mvua."', [('wa- kiambishi cha wingi', 'Walikuwa wamelala')], 'Walikuwa wamelala.')]

# ---- 6.1 Usalama nyumbani
WORKED[(K, '6-1', 1)] = [
 ('Maana iliyofichika: "Usicheze na moto." Eleza.', [('Maana ya wazi: usiguse moto', 'Ya kwanza.'), ('Maana iliyofichika: tahadhari huzuia madhara', 'Ya ndani.')], 'Tahadhari huzuia madhara.'),
 ('Msimulizi: "Mtoto aliyeachwa peke yake jikoni alipata funzo." Funzo ni nini?', [('Hatari jikoni', 'Wazi.'), ('Funzo: watoto wasiachwe jikoni peke yao', 'Ujumbe.')], 'Watoto wasiachwe jikoni peke yao.')]
WORKED[(K, '6-1', 2)] = [
 ('Maudhui ya hadithi: moto ulichoma nyumba. Dhamira ni nini?', [('Maudhui ni kinachosimuliwa', 'Moto na nyumba.'), ('Dhamira ni ujumbe wa mwandishi', 'Tahadhari ya moto.')], 'Dhamira: tuchukue tahadhari ya moto.'),
 ('Taja dhamira nyingine mbili.', [('Usalama', 'Kwanza.'), ('Uangalifu', 'Pili.')], 'Usalama na uangalifu')]
WORKED[(K, '6-1', 3)] = [
 ('Andika insha ya mdokezo kwa kuanza na: "Nilipowasha jiko, ghafla..."', [('Anza na mdokezo', 'Sentensi isiyokamilika.'), ('Endelea kwa kueleza tukio', 'Kelele zilisikika.'), ('Maliza kwa funzo', 'Tahadhari ni muhimu.')], 'Nilipowasha jiko, ghafla moto ukapanda; nilikimbia; tahadhari ni muhimu.'),
 ('Mdokezo ni nini?', [('Mwanzo wa sentensi unaotolewa', 'Huamsha hadithi.'), ('Mwandishi huendeleza', 'Insha.')], 'Mwanzo wa insha unaotolewa')]
WORKED[(K, '6-1', 4)] = [
 ('Tumia kivumishi cha sifa: "Kikapu ___ kimeanguka." (kikubwa)', [('Kivumishi hueleza nomino', 'Maana.'), ('Kikapu kikubwa kimeanguka', 'Sentensi.')], 'Kikapu kikubwa kimeanguka.'),
 ('Kivumishi kiashiria: "___ meza ni yetu." (Hii)', [('Meza iko karibu', 'Karibu: hii.'), ('Hii meza ni yetu', 'Sentensi.')], 'Hii meza ni yetu.')]

# ---- 7.1 Kuhudumia wenye mahitaji maalum
WORKED[(K, '7-1', 1)] = [
 ('Sikiliza: "Mwalimu alimsaidia mwanafunzi kuvuka barabara." Husisha na maisha halisi.', [('Tukio: kusaidia mwenye mahitaji', 'Tendo.'), ('Maisha halisi: tunafaa kuwasaidia walemavu', 'Uhusiano.')], 'Tuwasaidie wenye mahitaji maalum.'),
 ('Taja njia moja ya kumsaidia mtu asiyeona.', [('Mshike mkono kwa upole', 'Njia.')], 'Kumshika mkono kwa upole')]
WORKED[(K, '7-1', 2)] = [
 ('Fupisha kifungu kuhusu watu wenye mahitaji maalum: wazo kuu na mambo mawili.', [('Wazo kuu: wanahitaji msaada', 'Dondoa.'), ('Mambo: elimu na heshima', 'Muhimu.'), ('Unganisha', 'Wenye mahitaji maalum wanahitaji msaada, elimu na heshima.')], 'Wenye mahitaji maalum wanahitaji msaada, elimu na heshima.'),
 ('Maneno 180 yapunguzwe hadi theluthi. Maneno mangapi?', [('180 / 3', 'Gawanya.'), ('= 60', 'Jibu.')], 'Maneno 60')]
WORKED[(K, '7-1', 3)] = [
 ('Panga insha ya maelezo kuhusu mtu mwenye mahitaji maalum.', [('Utangulizi: yeye ni nani', 'Jina na umri.'), ('Mwili: changamoto na mafanikio', 'Maelezo.'), ('Hitimisho: funzo', 'Tuwaheshimu.')], 'Utangulizi, mwili, hitimisho'),
 ('Andika sentensi ya utangulizi.', [('Taja jina', 'Amina ana umri wa miaka kumi na mbili.'), ('Taja hali', 'Hawezi kuona.')], 'Amina ana umri wa miaka kumi na mbili na hawezi kuona.')]
WORKED[(K, '7-1', 4)] = [
 ('Tumia kivumishi kimilikishi: "Kitabu ___ ni kipya." (changu)', [('Kitabu kina ngeli KI-VI', 'Ngeli.'), ('Kimilikishi: changu', 'Upatanisho.')], 'Kitabu changu ni kipya.'),
 ('Kivumishi cha idadi: "Wanafunzi ___ wamefika." (watatu)', [('Idadi ya watu: watatu', 'Wa- kwa watu.'), ('Wanafunzi watatu wamefika', 'Sentensi.')], 'Wanafunzi watatu wamefika.')]

# ---- 8.1 Uhalifu wa mtandaoni
WORKED[(K, '8-1', 1)] = [
 ('Hotuba ya papo kwa hapo ya sentensi tatu kuhusu uhalifu wa mtandaoni.', [('Sentensi 1: Uhalifu wa mtandaoni ni hatari.', 'Wazo kuu.'), ('Sentensi 2: Usiweke nywila yako hadharani.', 'Ushauri.'), ('Sentensi 3: Tuwe waangalifu.', 'Hitimisho.')], 'Uhalifu wa mtandaoni ni hatari. Usiweke nywila yako hadharani. Tuwe waangalifu.'),
 ('Ushauri wa nywila bora ni upi?', [('Mchanganyiko wa herufi na namba', 'Kanuni.'), ('Isiyoeleweka kirahisi', 'Usalama.')], 'Nywila yenye herufi na namba isiyoeleweka kirahisi')]
WORKED[(K, '8-1', 2)] = [
 ('Tambua mandhari na ploti: "Usiku mmoja mjini, mdukuzi alimwibia Aisha pesa mtandaoni. Alipoteza na kuripoti polisi." ', [('Mandhari: mjini usiku', 'Mahali na wakati.'), ('Ploti: wizi, hasara, kuripoti', 'Mfuatano.')], 'Mandhari: mjini usiku; ploti: wizi, hasara, kuripoti'),
 ('Tukio la kilele ni lipi?', [('Tukio kubwa zaidi', 'Wizi wa pesa.')], 'Wizi wa pesa mtandaoni')]
WORKED[(K, '8-1', 3)] = [
 ('Tumia mtajo: "Mwalimu alisema Mtandao ni silaha." Weka nukuu.', [('Mtajo (" ") hutumika kwa maneno ya mtu', 'Kanuni.'), ('Andika: Mwalimu alisema, "Mtandao ni silaha."', 'Sentensi.')], 'Mwalimu alisema, "Mtandao ni silaha."'),
 ('Tumia mshazari: "Mwanamume au mwanamke".', [('Mshazari (/) hutenganisha machaguo', 'Kanuni.'), ('mwanamume/mwanamke', 'Andika.')], 'mwanamume/mwanamke')]
WORKED[(K, '8-1', 4)] = [
 ('Ngeli ya I-ZI: "Barua ___ imefika." (yangu)', [('Barua ni I-ZI', 'Ngeli.'), ('Kiambishi: y- kwa umoja', 'Upatanisho.')], 'Barua yangu imefika.'),
 ('Wingi: "Barua ___ zimefika." (zangu)', [('Wingi wa I-ZI: z-', 'Kanuni.'), ('Barua zangu zimefika', 'Sentensi.')], 'Barua zangu zimefika.')]

# ---- 9.1 Majukumu ya mnunuzi
WORKED[(K, '9-1', 1)] = [
 ('Tamka kwa usahihi: chai, chungwa, shati, shilingi. Tenganisha /ch/ na /sh/.', [('chai, chungwa: /ch/', 'Sauti ya kuzuia kisha kuachia.'), ('shati, shilingi: /sh/', 'Sauti ya mvuvumo.')], '/ch/: chai, chungwa; /sh/: shati, shilingi'),
 ('Tunga sentensi yenye /sh/ na /ch/.', [('Chagua maneno', 'shati na chai.'), ('Andika', 'Nilivaa shati nikanywa chai.')], 'Nilivaa shati nikanywa chai.')]
WORKED[(K, '9-1', 2)] = [
 ('Tangazo: "Ofa ya leo tu, nunua mbili upate moja bure!" Mbinu ya ushawishi ni ipi?', [('Inatoa zawadi', 'Ahadi.'), ('Inaweka kikomo cha wakati', 'Leo tu.'), ('Mbinu: ofa na haraka', 'Jina.')], 'Ofa na haraka'),
 ('Ofa: mbili kwa bei ya moja kwa Ksh 50. Bei ya kila moja?', [('Mbili ni Ksh 50', 'Bei.'), ('Moja = 50 / 2', 'Gawanya.'), ('= 25', 'Jibu.')], 'Ksh 25')]
WORKED[(K, '9-1', 3)] = [
 ('Panga insha ya masimulizi: "Nilipoenda dukani kununua mkate".', [('Utangulizi: nilienda dukani', 'Mwanzo.'), ('Mwili: nililipa na kupata chenji', 'Tukio.'), ('Hitimisho: nilihakikisha chenji yangu', 'Funzo.')], 'Utangulizi, mwili na hitimisho'),
 ('Mkate ni Ksh 60. Alilipa Ksh 100. Chenji?', [('100 - 60', 'Toa.'), ('= 40', 'Jibu.')], 'Ksh 40')]
WORKED[(K, '9-1', 4)] = [
 ('Ngeli ya U-U: "Uji ___ ni moto." (wangu)', [('Uji ni U-U', 'Ngeli.'), ('Kimilikishi: wangu', 'Upatanisho.')], 'Uji wangu ni moto.'),
 ('U-YA: "Ugonjwa ___" (yake)', [('Wingi wa ugonjwa ni magonjwa (YA-YA)', 'U-YA.'), ('Magonjwa yake yametibiwa', 'Sentensi.')], 'Magonjwa yake yametibiwa.')]

# ---- 10.1 Kukabiliana na ...
WORKED[(K, '10-1', 1)] = [
 ('Taja sifa mbili za hurafa na hekaya.', [('Hurafa: wahusika ni wanyama wanaosema', 'Sifa.'), ('Hekaya: hadithi za kubuni zenye funzo', 'Sifa.')], 'Hurafa: wanyama wanaosema; hekaya: hadithi za kubuni'),
 ('Simulia hurafa kwa sentensi tatu: sungura na fisi.', [('Sungura alimdanganya fisi', 'Tukio.'), ('Fisi alipata hasara', 'Matokeo.'), ('Funzo: usiwe mchoyo', 'Funzo.')], 'Sungura alimdanganya fisi; fisi alipata hasara; usiwe mchoyo.')]
WORKED[(K, '10-1', 2)] = [
 ('Kutambua wahusika: "Baba Chao alikataa msaada. Mama Sauti alisaidia." Nani ni mwema?', [('Anayesaidia ni mwema', 'Kigezo.'), ('Mama Sauti', 'Jibu.')], 'Mama Sauti'),
 ('Taja sifa ya Baba Chao.', [('Alikataa msaada', 'Tendo.'), ('Sifa: ubinafsi', 'Jibu.')], 'Ubinafsi')]
WORKED[(K, '10-1', 3)] = [
 ('Andika sehemu za barua ya kuomba msaada.', [('Anwani na tarehe', 'Juu.'), ('Salamu: Kwa Mkuu wa Shule,', 'Rasmi.'), ('Mwili: eleza hitaji', 'Naomba msaada wa karo.'), ('Kimalizio: Wako mtiifu, jina', 'Mwisho.')], 'Anwani, tarehe, salamu, mwili, kimalizio'),
 ('Andika sentensi ya kuomba kwa heshima.', [('Anza kwa "Naomba"', 'Heshima.'), ('Toa sababu', 'Familia yangu ina shida.')], 'Naomba msaada wa karo kwa sababu familia yangu ina shida.')]
WORKED[(K, '10-1', 4)] = [
 ('Toa kinyume cha kitenzi: "fungua" -> ?', [('Kinyume huanza na -a', 'Kanuni.'), ('funga', 'Jibu.')], 'funga'),
 ('Kinyume cha kielezi: "polepole" ->', [('Mwendo wa kasi', 'Maana.'), ('haraka', 'Jibu.')], 'haraka')]

# ---- 11.1 Haki za watoto
WORKED[(K, '11-1', 1)] = [
 ('Zungumza kwa kutumia vidokezo: haki ya elimu; haki ya afya; haki ya ulinzi. Tumia sentensi tatu.', [('Haki ya elimu: kila mtoto asome', 'Sentensi 1.'), ('Haki ya afya: apate matibabu', 'Sentensi 2.'), ('Haki ya ulinzi: asinyanyaswe', 'Sentensi 3.')], 'Kila mtoto asome, apate matibabu na asinyanyaswe.'),
 ('Kidokezo ni nini?', [('Neno au kifungu cha kukumbusha hoja', 'Maana.')], 'Neno la kukumbusha hoja')]
WORKED[(K, '11-1', 2)] = [
 ('Soma: "Mtoto ana haki ya jina." Jina hutolewa na nani?', [('Wazazi hutoa jina', 'Kutoka kifungu.')], 'Wazazi'),
 ('Ujumbe wa kifungu ni nini?', [('Haki za mtoto zinaanza tangu kuzaliwa', 'Wazo.')], 'Mtoto ana haki tangu kuzaliwa.')]
WORKED[(K, '11-1', 3)] = [
 ('Panga insha ya maelezo "Haki ya mtoto kusoma".', [('Utangulizi: elimu ni nini', 'Maana.'), ('Mwili: faida na changamoto', 'Aya mbili.'), ('Hitimisho: wito', 'Tuwasomeshe watoto.')], 'Utangulizi, mwili, hitimisho'),
 ('Andika aya ya mwili.', [('Sentensi kuu', 'Elimu humsaidia mtoto kuwa mwerevu.'), ('Mfano', 'Anayesoma hupata kazi.')], 'Elimu humsaidia mtoto kuwa mwerevu; anayesoma hupata kazi.')]
WORKED[(K, '11-1', 4)] = [
 ('Nyambua "vunja" katika kutendeka.', [('Kutendeka huishia -ika', 'Kanuni.'), ('vunja -> vunjika', 'Matokeo.')], 'vunjika'),
 ('Nyambua "piga" katika kutendewa.', [('Kutendewa huishia -iwa/-ewa', 'Kanuni.'), ('piga -> pigwa', 'Matokeo.')], 'pigwa')]

# ---- 12.1 Magonjwa yasiyoambukizwa
WORKED[(K, '12-1', 1)] = [
 ('Sikiliza: "Kisukari husababishwa na mlo mbaya." Sababu ni nini?', [('Sikiliza maneno muhimu', 'Mlo mbaya.')], 'Mlo mbaya'),
 ('Taja ugonjwa mmoja usioambukizwa.', [('Magonjwa yasiyoambukizwa', 'Kisukari au shinikizo la damu.')], 'Kisukari')]
WORKED[(K, '12-1', 2)] = [
 ('Soma kwa ufasaha: "Mboga huimarisha kinga ya mwili." Taja kinachofanya usomaji kuwa fasaha.', [('Kasi ifaayo', 'Si haraka.'), ('Matamshi sahihi', 'Wazi.'), ('Kiimbo', 'Sauti inashuka mwishoni.')], 'Kasi, matamshi na kiimbo'),
 ('Maneno 100 kwa dakika 2. Maneno kwa dakika?', [('100 / 2', 'Gawanya.'), ('= 50', 'Jibu.')], 'Maneno 50 kwa dakika')]
WORKED[(K, '12-1', 3)] = [
 ('Andika hotuba ya kufafanua kisukari: sehemu tatu.', [('Salamu', 'Mheshimiwa mgeni rasmi...'), ('Ufafanuzi', 'Kisukari ni ugonjwa wa sukari mwilini.'), ('Hitimisho', 'Tule vyakula bora.')], 'Salamu, ufafanuzi na hitimisho'),
 ('Andika sentensi ya kufafanua.', [('Neno: kisukari', 'Lengo.'), ('Maana', 'Ni ugonjwa unaotokana na sukari nyingi.')], 'Kisukari ni ugonjwa unaotokana na sukari nyingi mwilini.')]
WORKED[(K, '12-1', 4)] = [
 ('Tambua sentensi changamano: "Mtoto aliyecheza amechoka kwa sababu mchezo ulikuwa mrefu."', [('Ina vishazi vingi', 'Tegemezi na kikuu.'), ('Kishazi tegemezi: aliyecheza', 'Changamano.')], 'Sentensi changamano'),
 ('Tunga sentensi changamano kuhusu afya.', [('Kishazi kikuu', 'Anakua vizuri.'), ('Tegemezi', 'anayekula mboga.')], 'Mtoto anayekula mboga anakua vizuri.')]

# ---- 13.1 Heshima kwa tamaduni
WORKED[(K, '13-1', 1)] = [
 ('Tambua mhusika na sifa yake: "Mzee Juma husalimia kila mtu kwa heshima."', [('Mhusika: Mzee Juma', 'Nani.'), ('Tendo: husalimia kwa heshima', 'Ushahidi.'), ('Sifa: mwenye heshima', 'Hitimisho.')], 'Mzee Juma ni mwenye heshima.'),
 ('Taja sifa nyingine mbili za mhusika mwema.', [('Ukarimu', 'Sifa.'), ('Uaminifu', 'Sifa.')], 'Ukarimu na uaminifu')]
WORKED[(K, '13-1', 2)] = [
 ('Tambua tashbihi: "Mweupe mithili ya theluji."', [('"mithili ya" linganisha', 'Neno la tashbihi.'), ('Tashbihi', 'Jibu.')], 'Tashbihi'),
 ('Tambua sitiari: "Mwalimu ni taa ya jamii."', [('Hakuna "kama"', 'Moja kwa moja.'), ('Sitiari', 'Jibu.')], 'Sitiari')]
WORKED[(K, '13-1', 3)] = [
 ('Panga insha ya maelezo kuhusu utamaduni wa jamii yako.', [('Utangulizi: jina la jamii', 'Maelezo.'), ('Mwili: chakula, mavazi na sherehe', 'Aya tatu.'), ('Hitimisho: tuuthamini', 'Wito.')], 'Utangulizi, mwili na hitimisho'),
 ('Andika sentensi kuhusu mavazi.', [('Taja vazi', 'Kikoi.'), ('Eleza', 'Kikoi huvaliwa pwani.')], 'Kikoi huvaliwa pwani.')]
WORKED[(K, '13-1', 4)] = [
 ('Kanusha hali ya mazoea: "Hula ugali kila siku."', [('Mazoea hukanushwa na ha-', 'Kanuni.'), ('Kitenzi hula kinakuwa hali', 'Mazoea hukanushwa kwa ha- + kitenzi bila hu-.'), ('Andika: Hali ugali kila siku.', 'Kanusho.')], 'Hali ugali kila siku.'),
 ('Kanusha: "Wao huimba."', [('Wingi: hawa-', 'Kanuni.'), ('Wao haimbi', 'Kanusho.')], 'Wao hawaimbi.')]

# ---- 14.1 Kuweka akiba
WORKED[(K, '14-1', 1)] = [
 ('Tambua matumizi ya lugha: "Pesa ni maji." Eleza.', [('Methali', 'Aina ya lugha.'), ('Maana: pesa huisha haraka', 'Ujumbe.')], 'Pesa huisha haraka.'),
 ('Taja matumizi ya lugha katika hadithi.', [('Methali, nahau, tashbihi', 'Mifano.')], 'Methali, nahau na tashbihi')]
WORKED[(K, '14-1', 2)] = [
 ('Kifungu: "Neema huweka Ksh 20 kila siku." Atakuwa na ngapi baada ya siku 10?', [('20 x 10', 'Zidisha.'), ('= 200', 'Jibu.')], 'Ksh 200'),
 ('Atakuwa na ngapi baada ya siku 30?', [('20 x 30', 'Zidisha.'), ('= 600', 'Jibu.')], 'Ksh 600')]
WORKED[(K, '14-1', 3)] = [
 ('Andika maelekezo ya kufungua akaunti ya akiba kwa hatua tatu.', [('Hatua 1: tembelea benki', 'Kwanza.'), ('Hatua 2: jaza fomu', 'Kisha.'), ('Hatua 3: weka amana ya kwanza', 'Mwishowe.')], 'Tembelea benki, jaza fomu, weka amana'),
 ('Amana ni Ksh 500, riba 10% kwa mwaka. Riba ya mwaka mmoja?', [('10/100 x 500', 'Asilimia.'), ('= 50', 'Jibu.')], 'Ksh 50')]
WORKED[(K, '14-1', 4)] = [
 ('Unda nomino ya udogo: kitabu.', [('Udogo huongeza ki- au ji-', 'Kanuni.'), ('kijitabu', 'Matokeo.')], 'kijitabu'),
 ('Udogo wa "nyumba".', [('Nomino ya N hubadilika', 'Kinyumba.'), ('kijumba', 'Matokeo.')], 'kijumba')]

# ---- 15.1 Maadili ya kijamii
WORKED[(K, '15-1', 1)] = [
 ('Sikiliza: "Mwanafunzi alirudisha pochi aliyoiokota." Husisha na maadili.', [('Tendo: kurudisha pochi', 'Ukweli.'), ('Maadili: uaminifu', 'Jibu.')], 'Uaminifu'),
 ('Taja maadili mawili ya kijamii.', [('Ukarimu', 'Maadili.'), ('Heshima', 'Maadili.')], 'Ukarimu na heshima')]
WORKED[(K, '15-1', 2)] = [
 ('Fupisha: "Uaminifu ni msingi wa urafiki. Rafiki mwaminifu hukusaidia wakati wa shida. Tuwe waaminifu." ', [('Wazo kuu: uaminifu ni msingi wa urafiki', 'Dondoa.'), ('Mambo muhimu: usaidizi wakati wa shida', 'Muhimu.'), ('Fupisho', 'Uaminifu ni msingi wa urafiki na hutusaidia wakati wa shida.')], 'Uaminifu ni msingi wa urafiki na hutusaidia wakati wa shida.'),
 ('Maneno 150 yafupishwe hadi theluthi. Maneno mangapi?', [('150 / 3', 'Gawanya.'), ('= 50', 'Jibu.')], 'Maneno 50')]
WORKED[(K, '15-1', 3)] = [
 ('Andika sehemu za baruapepe ya kiofisi.', [('Kwa: anwani ya mpokeaji', 'To.'), ('Kichwa cha habari: Ombi la ruhusa', 'Subject.'), ('Salamu: Mheshimiwa,', 'Rasmi.'), ('Kimalizio: Wako mtiifu, jina', 'Mwisho.')], 'Kwa, kichwa, salamu, mwili, kimalizio'),
 ('Andika mwili wa baruapepe ya kuomba ruhusa ya siku mbili.', [('Eleza ombi', 'Naomba ruhusa ya siku mbili.'), ('Toa sababu', 'Ninaugua.')], 'Naomba ruhusa ya siku mbili kwa sababu ninaugua.')]
WORKED[(K, '15-1', 4)] = [
 ('Badilisha kuwa usemi wa taarifa: Alisema, "Nitakuja kesho."', [('Ondoa nukuu', 'Hatua 1.'), ('Nitakuja -> atakuja', 'Nafsi ya tatu.'), ('Andika', 'Alisema kwamba atakuja kesho.')], 'Alisema kwamba atakuja kesho.'),
 ('Badilisha kuwa usemi halisi: Alisema kwamba amechoka.', [('Rudisha maneno yake', 'Nafsi ya kwanza.'), ('Andika', 'Alisema, "Nimechoka."')], 'Alisema, "Nimechoka."')]
