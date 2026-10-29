"""Mifano iliyotatuliwa ya Kiswahili Gredi ya 9 (swali, hatua pamoja na sababu, jibu la mfano). Lugha ni Kiswahili kote."""
K = 'grade9/kiswahili'
WORKED = {}

# ---- 1.1 Usafi wa mazingira
WORKED[(K, '1-1', 1)] = [
 ('Mjadala: "Wanafunzi wasafishe mazingira ya shule". Toa hoja moja kwa heshima.', [('Anza kwa salamu na heshima: "Mwenyekiti, wajumbe..."', 'Adabu ya mjadala.'), ('Toa hoja: "Usafi hupunguza magonjwa."', 'Hoja moja iliyo wazi.'), ('Toa mfano: "Shule safi haina mbu wengi."', 'Mfano huimarisha hoja.'), ('Hitimisha: "Kwa hivyo tushirikiane."', 'Kufunga hoja.')], 'Mwenyekiti, usafi hupunguza magonjwa; shule safi haina mbu wengi, kwa hivyo tushirikiane.'),
 ('Msikilizaji anafaa kufanya nini ili achangie mjadala vizuri?', [('Asikilize hoja za wengine bila kukatiza', 'Kusikiliza kwa makini.'), ('Aandike hoja kuu', 'Kuchukua vidokezo.'), ('Achangie baada ya kuruhusiwa', 'Kuzingatia utaratibu.')], 'Asikilize, aandike vidokezo na achangie kwa utaratibu.')]
WORKED[(K, '1-1', 2)] = [
 ('Kifungu: "Asubuhi Juma alichukua ufagio. Alifagia uwanja. Kisha akachoma takataka." Panga matukio.', [('Tukio la kwanza: alichukua ufagio', 'Neno "asubuhi" na kitendo cha kwanza.'), ('Tukio la pili: alifagia uwanja', 'Hufuata la kwanza.'), ('Tukio la tatu: akachoma takataka', 'Neno "kisha" linaonyesha mfuatano.')], '1) Alichukua ufagio, 2) alifagia uwanja, 3) akachoma takataka.'),
 ('Kutokana na kifungu hicho, Juma alifanya kazi gani?', [('Tafuta vitendo vyake', 'Alifagia, akachoma.'), ('Vitendo hivyo ni vya usafi', 'Hitimisho.')], 'Alifanya kazi ya usafi.')]
WORKED[(K, '1-1', 3)] = [
 ('Tumia koloni: "Tulinunua vitu hivi sabuni maji na ufagio."', [('Koloni (:) huanzisha orodha', 'Kanuni.'), ('Andika: Tulinunua vitu hivi: sabuni, maji na ufagio.', 'Koloni baada ya "hivi".'), ('Vitu vya orodha hutenganishwa kwa mkato', 'Mkato kati ya vitu.')], 'Tulinunua vitu hivi: sabuni, maji na ufagio.'),
 ('Tumia semi koloni: "Baba alifagia mama alipika dada alifua."', [('Semi koloni (;) hutenganisha sentensi zinazohusiana', 'Kanuni.'), ('Baba alifagia; mama alipika; dada alifua.', 'Kila tendo limetengwa.')], 'Baba alifagia; mama alipika; dada alifua.')]
WORKED[(K, '1-1', 4)] = [
 ('Chagua kihusishi cha mahali: "Kitabu kiko ___ meza." (juu ya / kabla ya)', [('Swali ni kuhusu mahali', 'Mahali.'), ('"juu ya" huonyesha mahali', 'Kihusishi cha mahali.'), ('"kabla ya" ni cha wakati', 'Si sahihi.')], 'juu ya'),
 ('Chagua cha wakati: "Tulifika ___ jua kuchomoza." (chini ya / kabla ya)', [('Swali ni kuhusu wakati', 'Wakati.'), ('"kabla ya" huonyesha wakati', 'Sahihi.')], 'kabla ya')]

# ---- 2.1 Mazoezi ya viungo
WORKED[(K, '2-1', 1)] = [
 ('Soma maneno kwa usahihi: baba, mbwa, mbegu, boga. Tenganisha /b/ na /mb/.', [('baba na boga yana /b/', 'Sauti ya mdomo mmoja.'), ('mbwa na mbegu yana /mb/', 'Anza kwa "m" kisha "b" kwa pamoja.'), ('Soma polepole kisha haraka', 'Mazoezi.')], '/b/: baba, boga; /mb/: mbwa, mbegu'),
 ('Tunga sentensi yenye /mb/: "Mbwa ___"', [('Chagua kitendo', 'Mbwa hubweka.'), ('Andika: Mbwa hubweka usiku.', 'Sentensi kamili.')], 'Mbwa hubweka usiku.')]
WORKED[(K, '2-1', 2)] = [
 ('Soma kifungu kifupi kuhusu mazoezi na useme ujumbe: "Mazoezi hujenga afya. Anayefanya mazoezi huwa na nguvu."', [('Soma mara mbili', 'Kuelewa.'), ('Tafuta wazo kuu: mazoezi hujenga afya', 'Sentensi ya kwanza.'), ('Ujumbe: tufanye mazoezi kila siku', 'Funzo.')], 'Ujumbe: mazoezi hujenga afya na nguvu.'),
 ('Andika sababu moja ya kufanya mazoezi kutoka kwenye kifungu.', [('Tafuta sababu', 'Anayefanya mazoezi huwa na nguvu.'), ('Andika kwa maneno yako', 'Mazoezi hutupa nguvu.')], 'Mazoezi hutupa nguvu.')]
WORKED[(K, '2-1', 3)] = [
 ('Andika sehemu za barua ya kirafiki kwa mpangilio.', [('Anwani ya mwandishi na tarehe juu kulia', 'Mahali pa kwanza.'), ('Salamu: Mpendwa Amina,', 'Salamu ya kirafiki.'), ('Utangulizi, mwili na hitimisho', 'Ujumbe wenyewe.'), ('Kimalizio: Rafiki yako, Neema', 'Maliza kwa jina.')], 'Anwani, tarehe, salamu, mwili, kimalizio.'),
 ('Andika utangulizi wa barua kwa rafiki: unamweleza kuhusu mazoezi shuleni.', [('Salimia', 'Hujambo Amina?'), ('Eleza sababu ya kuandika', 'Nakuandikia kukueleza kuhusu mazoezi yetu.')], 'Mpendwa Amina, hujambo? Nakuandikia kukueleza kuhusu mazoezi yetu shuleni.')]
WORKED[(K, '2-1', 4)] = [
 ('Jaza kwa kihusishi cha -a unganifu: "Kitabu ___ mwalimu." (cha)', [('Kitabu ni ngeli ya KI-VI', 'Ngeli.'), ('-a unganifu kwa KI ni "cha"', 'Kanuni.'), ('Kitabu cha mwalimu', 'Sentensi kamili.')], 'Kitabu cha mwalimu.'),
 ('Jaza kihusishi cha sababu: "Alikosa kuja ___ mvua." (kwa sababu ya)', [('Sababu ya kukosa kuja ni mvua', 'Sababu.'), ('Tumia "kwa sababu ya"', 'Kihusishi cha sababu.')], 'Alikosa kuja kwa sababu ya mvua.')]

# ---- 3.1 Utunzaji wa wanyama
WORKED[(K, '3-1', 1)] = [
 ('Tambua tashbihi: "Mbuzi ana mbio kama upepo".', [('Tashbihi hulinganisha kwa neno "kama"', 'Kanuni.'), ('"mbio kama upepo" inalinganisha kasi na upepo', 'Mlinganisho.')], 'Tashbihi: mbio kama upepo.'),
 ('Tambua sitiari: "Ng\'ombe wetu ni hazina."', [('Sitiari hailinganishi kwa "kama"', 'Kanuni.'), ('Ng\'ombe anasemwa moja kwa moja kuwa hazina', 'Sitiari.'), ('Maana: ng\'ombe ana thamani kubwa', 'Eleza.')], 'Sitiari: ng\'ombe ni hazina.')]
WORKED[(K, '3-1', 2)] = [
 ('Shairi lina mistari minne kila ubeti na beti tatu. Mistari yote ni mingapi?', [('Beti = 3', 'Idadi ya beti.'), ('Mistari kwa ubeti = 4', 'Kila ubeti.'), ('3 x 4 = 12', 'Zidisha.')], 'Mistari 12'),
 ('Eleza ujumbe wa shairi linalosema "Mnyama ni rafiki, mpe chakula na maji."', [('Soma mstari kwa makini', 'Mnyama apewe chakula na maji.'), ('Ujumbe: tuwatunze wanyama', 'Funzo.')], 'Tuwatunze wanyama.')]
WORKED[(K, '3-1', 3)] = [
 ('Panga insha ya masimulizi kuhusu "Siku niliyookoa ndama".', [('Utangulizi: wakati, mahali na wahusika', 'Siku ya Jumamosi shambani.'), ('Mwili: ndama alikwama kwenye matope; nilimsaidia', 'Matukio kwa mfuatano.'), ('Hitimisho: funzo lililopatikana', 'Tuwahurumie wanyama.')], 'Insha yenye utangulizi, mwili na hitimisho.'),
 ('Andika sentensi ya kwanza ya insha hiyo.', [('Taja wakati na mahali', 'Jumamosi, shambani.'), ('Andika', 'Jumamosi moja asubuhi nilikuwa shambani kwetu.')], 'Jumamosi moja asubuhi nilikuwa shambani kwetu.')]
WORKED[(K, '3-1', 4)] = [
 ('Jaza: "Mbuzi ___ mbwa ni wanyama wa nyumbani." (na)', [('Kihusishi "na" huunganisha vitu viwili', 'Kuunganisha.'), ('Mbuzi na mbwa', 'Sentensi kamili.')], 'na'),
 ('Linganisha kwa kihusishi cha ulinganisho: "Simba ana nguvu ___ paka." (kuliko)', [('Ulinganisho wa vitu viwili', 'Mlinganisho.'), ('Tumia "kuliko"', 'Kihusishi linganishi.')], 'Simba ana nguvu kuliko paka.')]

# ---- 4.1 Utunzaji wa mali asili
WORKED[(K, '4-1', 1)] = [
 ('Tegua kitendawili: "Nyumba yangu haina mlango." Jibu ni nini?', [('Fikiria kitu kisicho na mlango', 'Mayai.'), ('Kitu kimefungwa pande zote', 'Yai.')], 'Yai'),
 ('Eleza maana ya nahau "kupiga moyo konde".', [('Nahau ina maana tofauti na maneno yake', 'Kanuni.'), ('Maana: kuwa jasiri', 'Eleza.'), ('Tumia katika sentensi: Alipiga moyo konde akaingia.', 'Mfano.')], 'Kuwa jasiri.')]
WORKED[(K, '4-1', 2)] = [
 ('Soma sentensi kwa kiimbo: "Unakwenda wapi?" Eleza kiimbo.', [('Ni swali', 'Aina ya sentensi.'), ('Sauti hupanda mwishoni', 'Kiimbo cha swali.')], 'Sauti hupanda mwishoni.'),
 ('Soma kwa kasi inayofaa: kifungu cha mistari mitano. Dakika ngapi kwa mistari 5 ukisoma mstari mmoja kwa sekunde 12?', [('Sekunde kwa mistari 5: 5 x 12', 'Zidisha.'), ('= 60 sekunde', 'Hesabu.'), ('= dakika 1', '60 / 60.')], 'Dakika 1')]
WORKED[(K, '4-1', 3)] = [
 ('Andika utangulizi wa insha ya masimulizi kuhusu kupanda miti.', [('Taja wakati', 'Msimu wa mvua.'), ('Taja wahusika', 'Mimi na wanafunzi wenzangu.'), ('Taja tukio', 'Tulipanda miche mia moja.')], 'Msimu wa mvua mimi na wanafunzi wenzangu tulipanda miche mia moja shuleni.'),
 ('Miche mia moja ilipandwa katika safu 10. Miche mingapi katika kila safu?', [('Jumla 100, safu 10', 'Taarifa.'), ('100 / 10', 'Gawanya.'), ('= 10', 'Jibu.')], 'Miche 10 kila safu')]
WORKED[(K, '4-1', 4)] = [
 ('Tumia -ki- ya masharti: "Ukisoma ___ " (utafaulu)', [('-ki- huonyesha sharti', 'Kanuni.'), ('Sharti la kwanza: ukisoma', 'Sharti.'), ('Matokeo: utafaulu', 'Jibu.')], 'Ukisoma, utafaulu.'),
 ('Tumia -ka- ya kufuatana: "Aliamka, ___ akaenda shuleni." (akaoga)', [('-ka- huonyesha matendo yanayofuatana', 'Kanuni.'), ('Aliamka akaoga akaenda shuleni', 'Mfuatano.')], 'Aliamka akaoga akaenda shuleni.')]

# ---- 5.1 Mitazamo hasi ya kijinsia
WORKED[(K, '5-1', 1)] = [
 ('Msikilize: "Wasichana na wavulana wanaweza kuwa walimu." Hoja kuu ni ipi?', [('Sikiliza sentensi nzima', 'Kuelewa.'), ('Hoja: jinsia zote zina uwezo sawa', 'Ujumbe mkuu.')], 'Jinsia zote zina uwezo sawa.'),
 ('Andika mtazamo hasi mmoja na uukanushe.', [('Mtazamo: "Wasichana hawawezi kucheza mpira."', 'Mfano hasi.'), ('Ukanushe: wasichana wengi ni wachezaji hodari', 'Ukweli.')], 'Wasichana wanaweza kucheza mpira.')]
WORKED[(K, '5-1', 2)] = [
 ('Kifungu: "Neema na Kamau walijenga ua pamoja." Nani walijenga ua?', [('Soma kwa makini', 'Tafuta wahusika.'), ('Jibu: Neema na Kamau', 'Majina mawili.')], 'Neema na Kamau'),
 ('Mhusika gani anaonyesha ushirikiano?', [('Waliokuwa pamoja walifanya kazi', 'Ushahidi.'), ('Ushirikiano wa Neema na Kamau', 'Jibu.')], 'Neema na Kamau')]
WORKED[(K, '5-1', 3)] = [
 ('Andika shajara ya siku moja: kichwa, tarehe, maelezo.', [('Tarehe na siku juu', 'Kwa mfano: Jumatatu, 12 Machi.'), ('Anza na "Mpendwa shajara"', 'Mtindo wa shajara.'), ('Eleza ulichofanya na hisia zako', 'Nafsi ya kwanza.')], 'Jumatatu, 12 Machi. Mpendwa shajara, leo nilifurahi kucheza mpira na wavulana.'),
 ('Shajara hutumia nafsi gani?', [('Mwandishi anaandika kuhusu yeye mwenyewe', 'Nafsi.'), ('Nafsi ya kwanza', 'Mimi.')], 'Nafsi ya kwanza')]
WORKED[(K, '5-1', 4)] = [
 ('Tumia -nge-: "Ningekuwa na pesa ___" (ningenunua baiskeli)', [('-nge- huonyesha hali isiyotimia', 'Kanuni.'), ('Andika sharti', 'Ningekuwa na pesa.'), ('Matokeo', 'ningenunua baiskeli.')], 'Ningekuwa na pesa, ningenunua baiskeli.'),
 ('Tumia -ngali-: "Angalikuwepo, ___" (angalituongoza)', [('-ngali- hutumika kwa hali ya masharti', 'Kanuni.'), ('Angalikuwepo, angalituongoza', 'Sentensi kamili.')], 'Angalikuwepo, angalituongoza.')]

# ---- 6.1 Usalama barabarani
WORKED[(K, '6-1', 1)] = [
 ('Maana iliyofichika: "Mwendo wa pole ndio mwendo." Eleza.', [('Maana ya wazi: kutembea polepole', 'Maana ya kwanza.'), ('Maana iliyofichika: tahadhari huzuia ajali', 'Ujumbe wa ndani.')], 'Tahadhari huzuia ajali.'),
 ('Mtangazaji anasema "Dereva mwenye haraka hufika kaburini." Ujumbe ni nini?', [('Haraka ni hatari', 'Maana halisi.'), ('Tusiendeshe kwa kasi', 'Funzo.')], 'Tusiendeshe kwa kasi.')]
WORKED[(K, '6-1', 2)] = [
 ('Shairi lina mizani 8 kwa kila mstari na mistari 4. Mizani ni mingapi kwa ubeti?', [('Mizani kwa mstari = 8', 'Taarifa.'), ('Mistari = 4', 'Taarifa.'), ('8 x 4 = 32', 'Zidisha.')], 'Mizani 32'),
 ('Eleza ujumbe: "Vuka kwenye kivuko, usikimbie barabara."', [('Maelekezo mawili', 'Vuka kivukoni; usikimbie.'), ('Ujumbe: tuzingatie sheria za barabarani', 'Funzo.')], 'Tuzingatie sheria za barabarani.')]
WORKED[(K, '6-1', 3)] = [
 ('Maliza insha kwa methali: insha kuhusu ajali za barabarani.', [('Chagua methali yenye ujumbe', 'Haraka haraka haina baraka.'), ('Unganisha kwenye hitimisho', 'Kwa hivyo tukumbuke: haraka haraka haina baraka.')], 'Kwa hivyo tukumbuke: haraka haraka haina baraka.'),
 ('Chagua methali ya mwisho: insha kuhusu kutii sheria.', [('Ujumbe ni utii', 'Funzo.'), ('Methali: Mtu hutii sheria ya nchi', 'Au: Sikio la kufa halisikii dawa.')], 'Sikio la kufa halisikii dawa.')]
WORKED[(K, '6-1', 4)] = [
 ('Tumia kielezi cha namna: "Dereva aliendesha ___" (polepole)', [('Kielezi cha namna hujibu "vipi?"', 'Kanuni.'), ('Aliendesha polepole', 'Kielezi.')], 'polepole'),
 ('Tumia kielezi cha wakati: "Basi litafika ___" (kesho)', [('Kielezi cha wakati hujibu "lini?"', 'Kanuni.'), ('Basi litafika kesho', 'Sentensi.')], 'kesho')]

# ---- 7.1 Huduma katika asasi za kijamii
WORKED[(K, '7-1', 1)] = [
 ('Tathmini kauli: "Huduma za zahanati ndizo bora zaidi". Toa hoja moja.', [('Kauli ni maoni au ukweli?', 'Maoni.'), ('Hoja ya kuunga: zahanati ziko karibu na wananchi', 'Sababu.'), ('Hoja ya kupinga: huenda dawa hazipo', 'Upande wa pili.')], 'Zahanati ziko karibu na wananchi.'),
 ('Tofautisha ukweli na maoni: "Zahanati hufunguliwa saa mbili asubuhi."', [('Inaweza kuthibitishwa', 'Ndiyo.'), ('Ni ukweli', 'Jibu.')], 'Ukweli')]
WORKED[(K, '7-1', 2)] = [
 ('Fupisha: "Shule yetu ina walimu thelathini. Walimu hufundisha masomo mbalimbali. Mwalimu mkuu huongoza." Andika mambo muhimu.', [('Mambo muhimu: walimu thelathini, hufundisha, mwalimu mkuu huongoza', 'Dondoa.'), ('Ondoa maelezo yasiyo muhimu', 'Fupisha.'), ('Unganisha', 'Shule ina walimu thelathini wanaofundisha chini ya mwalimu mkuu.')], 'Shule ina walimu thelathini wanaofundisha chini ya mwalimu mkuu.'),
 ('Kifungu cha maneno 200 kifupishwe hadi theluthi moja. Maneno mangapi?', [('Theluthi ya 200', '200 / 3.'), ('= 66.7', 'Karibu 67.')], 'Maneno 67 hivi')]
WORKED[(K, '7-1', 3)] = [
 ('Andika utangulizi wa insha ya maelezo kuhusu hospitali.', [('Eleza hospitali ni nini', 'Mahali pa matibabu.'), ('Taja huduma', 'Madaktari, dawa, vipimo.')], 'Hospitali ni mahali pa matibabu penye madaktari, dawa na vipimo.'),
 ('Hospitali ina vitanda 80 na wagonjwa 72. Vitanda vingapi havina watu?', [('80 - 72', 'Toa.'), ('= 8', 'Jibu.')], 'Vitanda 8')]
WORKED[(K, '7-1', 4)] = [
 ('Tumia kielezi cha mahali: "Watoto wanacheza ___" (hapa)', [('Kielezi cha mahali hujibu "wapi?"', 'Kanuni.'), ('Wanacheza hapa', 'Sentensi.')], 'hapa'),
 ('Tumia kielezi cha idadi: "Alikula ___" (mara tatu)', [('Kielezi cha idadi hujibu "mara ngapi?"', 'Kanuni.'), ('Alikula mara tatu', 'Sentensi.')], 'mara tatu')]

# ---- 8.1 Misukosuko ya kijamii
WORKED[(K, '8-1', 1)] = [
 ('Shawishi: "Tuache kuvuta sigara." Toa mbinu mbili za ushawishi.', [('Tumia ukweli: sigara husababisha saratani', 'Mbinu ya ukweli.'), ('Tumia hisia: fikiria familia yako', 'Mbinu ya hisia.')], 'Ukweli na hisia'),
 ('Andika sentensi ya kuhitimisha ushawishi.', [('Rudia ujumbe mkuu', 'Sigara ni hatari.'), ('Mwite msikilizaji kutenda', 'Tuache leo!')], 'Sigara ni hatari; tuache leo!')]
WORKED[(K, '8-1', 2)] = [
 ('Shairi lina beti 5 na kila ubeti mistari 3. Mistari yote?', [('5 x 3', 'Zidisha.'), ('= 15', 'Jibu.')], 'Mistari 15'),
 ('Ujumbe wa shairi kuhusu uhalifu ni upi?', [('Soma mistari ya mwisho', 'Ujumbe hukaa mwishoni.'), ('Ujumbe: uhalifu hauna faida', 'Funzo.')], 'Uhalifu hauna faida.')]
WORKED[(K, '8-1', 3)] = [
 ('Tumia mabano: "Mji mkuu Nairobi una watu wengi."', [('Mabano huweka maelezo ya ziada', 'Kanuni.'), ('Mji mkuu (Nairobi) una watu wengi.', 'Jina limewekwa mabanoni.')], 'Mji mkuu (Nairobi) una watu wengi.'),
 ('Tumia kistari kifupi: "Mwanafunzi kiongozi".', [('Kistari kifupi huunganisha maneno', 'Kanuni.'), ('mwanafunzi-kiongozi', 'Sahihi.')], 'mwanafunzi-kiongozi')]
WORKED[(K, '8-1', 4)] = [
 ('Fanya upatanisho wa ngeli ya U-ZI: "Ukuta ___ mrefu" (ni)', [('Ukuta ni wa ngeli U-ZI', 'Ngeli.'), ('Kiwakilishi: u-', 'Upatanisho: Ukuta ni mrefu.')], 'Ukuta ni mrefu.'),
 ('YA-YA: "Maji ___ safi" (yaliyo)', [('Maji ni YA-YA', 'Ngeli.'), ('Maji yaliyo safi', 'Upatanisho.')], 'Maji yaliyo safi')]

# ---- 9.1 Matumizi ya vifaa vya kidijitali
WORKED[(K, '9-1', 1)] = [
 ('Tamka kwa usahihi: jua, njaa, njia, jicho. Tenganisha /j/ na /nj/.', [('jua na jicho yana /j/', 'Sauti moja.'), ('njaa na njia yana /nj/', 'Anza na n kisha j.'), ('Soma polepole', 'Mazoezi.')], '/j/: jua, jicho; /nj/: njaa, njia'),
 ('Tunga sentensi yenye /nj/.', [('Chagua neno lenye /nj/', 'njia.'), ('Andika', 'Njia ya shule ni safi.')], 'Njia ya shule ni safi.')]
WORKED[(K, '9-1', 2)] = [
 ('Tangazo: "Nunua simu leo upate zawadi." Mbinu gani ya ushawishi?', [('Inatoa zawadi', 'Ahadi.'), ('Mbinu: kutoa motisha', 'Jina la mbinu.')], 'Kutoa motisha'),
 ('Tangazo la kidijitali linasema "Wateja milioni wanatumia." Mbinu ni ipi?', [('Linatumia idadi kubwa ya watu', 'Ushahidi.'), ('Mbinu: kutumia takwimu', 'Jina.')], 'Kutumia takwimu')]
WORKED[(K, '9-1', 3)] = [
 ('Panga insha ya masimulizi kuhusu duka la mtandaoni.', [('Utangulizi: mwenye duka na wakati', 'Wahusika.'), ('Mwili: wateja walikuja; mauzo yalipanda', 'Matukio.'), ('Hitimisho: funzo', 'Bidii hulipa.')], 'Utangulizi, mwili, hitimisho.'),
 ('Duka liliuza bidhaa 20 kwa siku kwa siku 5. Bidhaa ngapi kwa siku 5?', [('20 x 5', 'Zidisha.'), ('= 100', 'Jibu.')], 'Bidhaa 100')]
WORKED[(K, '9-1', 4)] = [
 ('Tumia ngeli ya LI: "Jiwe ___ kubwa" (ni)', [('Jiwe ni LI-YA', 'Ngeli.'), ('Jiwe ni kubwa', 'Jibu.')], 'Jiwe ni kubwa.'),
 ('PA-KU-MU: "Mahali ___ pazuri" (hapa)', [('PA hurejelea mahali maalum', 'Kanuni.'), ('Hapa pazuri', 'Upatanisho.')], 'Hapa pazuri.')]

# ---- 10.1 Kukabiliana na hisia
WORKED[(K, '10-1', 1)] = [
 ('Utani: "Wewe una kasi kama konokono!" Je, ni wa adabu? Rekebisha.', [('Utani huu unamdhalilisha mtu', 'Si wa adabu.'), ('Badilisha kuwa wa heshima', 'Una kasi ya polepole lakini mwenye makini.')], 'Utani wa heshima: una kasi ya polepole lakini mwenye makini.'),
 ('Jibu utani kwa ucheshi: "Wewe hula sana!"', [('Cheka kwanza', 'Onyesha furaha.'), ('Jibu: "Ndiyo, nguvu za kusoma!"', 'Jibu la ucheshi.')], 'Ndiyo, nguvu za kusoma!')]
WORKED[(K, '10-1', 2)] = [
 ('Shairi la msongo wa mawazo: "Nikipumua, naona tumaini." Ujumbe ni upi?', [('Mstari unasema kupumua kunaleta tumaini', 'Maana.'), ('Ujumbe: tulishughulikie msongo kwa utulivu', 'Funzo.')], 'Tulishughulikie msongo kwa utulivu.'),
 ('Taja njia mbili za kupunguza msongo.', [('Mazoezi', 'Njia ya kwanza.'), ('Kuzungumza na rafiki', 'Njia ya pili.')], 'Mazoezi na kuzungumza na rafiki')]
WORKED[(K, '10-1', 3)] = [
 ('Andika sehemu za barua ya kuomba kazi.', [('Anwani yako na tarehe', 'Juu.'), ('Anwani ya mwandikiwa', 'Mkurugenzi.'), ('Salamu: Kwa Mkurugenzi,', 'Rasmi.'), ('Kichwa: YAH: KUOMBA KAZI YA UKARANI', 'Kichwa cha barua.')], 'Anwani, tarehe, anwani ya mwandikiwa, salamu, kichwa, mwili, kimalizio.'),
 ('Andika kimalizio cha barua rasmi.', [('Wasalaam', 'Maliza kwa heshima.'), ('Wako mwaminifu, jina na sahihi', 'Kimalizio.')], 'Wako mwaminifu, Faith Akinyi')]
WORKED[(K, '10-1', 4)] = [
 ('Toa kinyume cha kihusishi: "juu ya" -> ?', [('juu ya', 'Mahali pa juu.'), ('Kinyume: chini ya', 'Pande tofauti.')], 'chini ya'),
 ('Toa kinyume cha: "kabla ya", "ndani ya"', [('kabla ya', 'Wakati.'), ('Kinyume: baada ya', 'Baada.'), ('ndani ya, kinyume: nje ya', 'Mahali.')], 'baada ya; nje ya')]

# ---- 11.1 Haki za kibinadamu
WORKED[(K, '11-1', 1)] = [
 ('Toa hotuba fupi sherehe ya shule: salamu na shukrani.', [('Salamu: "Mgeni rasmi, walimu, wanafunzi..."', 'Adabu.'), ('Eleza lengo la sherehe', 'Tuko hapa kusherehekea haki za watoto.'), ('Shukrani', 'Asanteni kwa kuja.')], 'Mgeni rasmi, tuko hapa kusherehekea haki za watoto. Asanteni kwa kuja.'),
 ('Ni nani wa kuanza kusalimiwa katika sherehe?', [('Anayeheshimiwa zaidi', 'Mgeni rasmi.'), ('Kisha wengine kwa cheo', 'Mpangilio.')], 'Mgeni rasmi')]
WORKED[(K, '11-1', 2)] = [
 ('Taja haki mbili za mtoto.', [('Haki ya kusoma', 'Elimu.'), ('Haki ya kupata afya', 'Matibabu.')], 'Elimu na afya'),
 ('Ujumbe wa matini: "Kila mtoto ana haki ya kusoma." Eleza.', [('Kila mtoto ni sawa', 'Bila ubaguzi.'), ('Ujumbe: watoto wote wapewe elimu', 'Funzo.')], 'Watoto wote wapewe elimu.')]
WORKED[(K, '11-1', 3)] = [
 ('Panga insha ya maelezo "Haki za watoto".', [('Utangulizi: maana ya haki', 'Kitu anachostahili mtu.'), ('Mwili: elimu, afya, ulinzi', 'Aya tatu.'), ('Hitimisho: tuzitetee', 'Wito.')], 'Utangulizi, aya tatu na hitimisho.'),
 ('Andika aya moja kuhusu haki ya elimu.', [('Sentensi kuu', 'Kila mtoto ana haki ya kusoma.'), ('Sababu', 'Elimu hubadilisha maisha.')], 'Kila mtoto ana haki ya kusoma kwa sababu elimu hubadilisha maisha.')]
WORKED[(K, '11-1', 4)] = [
 ('Nyambua "piga" katika kutendana.', [('Kauli ya kutendana huishia -ana', 'Kanuni.'), ('piga -> pigana', 'Matokeo.')], 'pigana'),
 ('Nyambua "soma" katika kutendeana na kutendesha.', [('Kutendeana: somea + na = someana', 'Kwa niaba.'), ('Kutendesha: somesha', 'Kusababisha.')], 'someana; somesha')]

# ---- 12.1 Magonjwa yanayotokana na mienendo ya maisha
WORKED[(K, '12-1', 1)] = [
 ('Msikilizaji: "Kula mboga huzuia kisukari." Jibu: kitu gani huzuia kisukari?', [('Sikiliza maneno muhimu', 'Mboga.'), ('Jibu: kula mboga', 'Jibu.')], 'Kula mboga'),
 ('Taja ugonjwa mmoja unaosababishwa na mlo mbaya.', [('Mlo mbaya husababisha unene', 'Mfano.'), ('Jibu: unene au kisukari', 'Jibu.')], 'Unene')]
WORKED[(K, '12-1', 2)] = [
 ('Soma kwa ufasaha: "Mazoezi hupunguza hatari ya magonjwa." Zingatia nini?', [('Kasi ya wastani', 'Si haraka sana.'), ('Matamshi sahihi', 'Wazi.'), ('Kiimbo', 'Sauti inashuka mwishoni.')], 'Kasi, matamshi na kiimbo'),
 ('Maneno 120 husomwa kwa dakika 2. Maneno mangapi kwa dakika?', [('120 / 2', 'Gawanya.'), ('= 60', 'Jibu.')], 'Maneno 60 kwa dakika')]
WORKED[(K, '12-1', 3)] = [
 ('Andika hotuba ya kushawishi: "Tule mboga".', [('Salamu', 'Waheshimiwa...'), ('Hoja na ushahidi', 'Mboga huimarisha kinga.'), ('Wito', 'Tule mboga kila siku.')], 'Waheshimiwa, mboga huimarisha kinga. Tule mboga kila siku.'),
 ('Ni mbinu gani ya ushawishi: "Tule mboga kila siku!"?', [('Ni amri ya kirafiki', 'Wito.'), ('Mbinu: wito wa kutenda', 'Jina.')], 'Wito wa kutenda')]
WORKED[(K, '12-1', 4)] = [
 ('Tambua sentensi tata: "Mtoto aliyecheza amechoka."', [('Ina vitenzi viwili', 'Aliyecheza na amechoka.'), ('Kishazi tegemezi: aliyecheza', 'Sentensi tata.')], 'Sentensi tata'),
 ('Tunga sentensi tata kuhusu mazoezi.', [('Kishazi kikuu', 'Mwanafunzi amefaulu.'), ('Kishazi tegemezi', 'ambaye hufanya mazoezi.')], 'Mwanafunzi ambaye hufanya mazoezi amefaulu.')]

# ---- 13.1 Mshikamano wa kijamii
WORKED[(K, '13-1', 1)] = [
 ('Toa mawaidha kwa heshima kwa rafiki asiyesoma.', [('Anza kwa heshima', 'Rafiki yangu...'), ('Toa ushauri', 'Ni vyema usome kila siku.'), ('Eleza faida', 'Utafaulu mtihani.')], 'Rafiki yangu, ni vyema usome kila siku ili ufaulu mtihani.'),
 ('Pokea mawaidha kwa adabu.', [('Shukuru', 'Asante kwa ushauri.'), ('Ahidi', 'Nitajitahidi.')], 'Asante kwa ushauri; nitajitahidi.')]
WORKED[(K, '13-1', 2)] = [
 ('Shairi la mshikamano: "Umoja ni nguvu." Ujumbe ni upi?', [('Mstari mkuu', 'Umoja ni nguvu.'), ('Ujumbe: tushikamane', 'Funzo.')], 'Tushikamane.'),
 ('Tunga ubeti wa mistari miwili kuhusu umoja.', [('Chagua vina', 'nguvu / vitu.'), ('Andika', 'Tushirikiane kwa nguvu, tutafanikiwa mambo mengi.')], 'Tushirikiane kwa nguvu, tutafanikiwa mambo mengi.')]
WORKED[(K, '13-1', 3)] = [
 ('Panga insha ya maelezo kuhusu mshikamano.', [('Utangulizi', 'Maana ya mshikamano.'), ('Mwili', 'Faida: kusaidiana, amani.'), ('Hitimisho', 'Tushikamane.')], 'Utangulizi, mwili na hitimisho'),
 ('Andika sentensi ya ufunguzi.', [('Sema mshikamano ni nini', 'Kuishi pamoja kwa upendo.')], 'Mshikamano ni kuishi pamoja kwa upendo.')]
WORKED[(K, '13-1', 4)] = [
 ('Kanusha: "Angekuja, angeshinda."', [('Weka kikanusho -si- kwenye -nge-', 'Kanuni.'), ('Asingekuja, asingeshinda.', 'Kanusho.')], 'Asingekuja, asingeshinda.'),
 ('Kanusha: "Ukisoma utafaulu."', [('-ki- inakanusha kwa -sipo-', 'Kanuni.'), ('Usiposoma hutafaulu.', 'Kanusho.')], 'Usiposoma hutafaulu.')]

# ---- 14.1 Matumizi ya kodi
WORKED[(K, '14-1', 1)] = [
 ('Toa mawaidha kuhusu kulipa kodi.', [('Salamu', 'Ndugu raia...'), ('Ushauri', 'Lipa kodi kwa wakati.'), ('Sababu', 'Kodi hujenga shule na barabara.')], 'Ndugu raia, lipa kodi kwa wakati kwa sababu hujenga shule na barabara.'),
 ('Shukuru kwa mawaidha.', [('Asante', 'Heshima.'), ('Ahidi', 'Nitalipa kodi.')], 'Asante; nitalipa kodi.')]
WORKED[(K, '14-1', 2)] = [
 ('Kifungu: "Serikali hukusanya kodi na kujenga barabara." Serikali hufanya nini kwa kodi?', [('Tafuta kitendo', 'Hujenga barabara.'), ('Jibu', 'Hujenga barabara.')], 'Hujenga barabara'),
 ('Kodi ya Ksh 5,000 hutumika: 40% elimu. Kiasi cha elimu?', [('40 / 100 x 5,000', 'Asilimia ya kiasi.'), ('= 2,000', 'Hesabu.')], 'Ksh 2,000')]
WORKED[(K, '14-1', 3)] = [
 ('Andika shajara kuhusu kodi: tarehe na maelezo.', [('Tarehe', 'Alhamisi, 5 Juni.'), ('Maelezo', 'Leo nimejifunza kodi hujenga shule.')], 'Alhamisi, 5 Juni. Leo nimejifunza kuwa kodi hujenga shule.'),
 ('Mtindo wa shajara ni upi?', [('Nafsi ya kwanza', 'Mimi.'), ('Huandikwa kila siku', 'Tarehe kwanza.')], 'Nafsi ya kwanza na tarehe')]
WORKED[(K, '14-1', 4)] = [
 ('Unda nomino ya udogo: kitabu -> ?', [('Udogo huongeza ki- au ji-', 'Kanuni.'), ('kitabu -> kijitabu', 'Matokeo.')], 'kijitabu'),
 ('Unda ukubwa: mtoto -> ?', [('Ukubwa: jitu, joka', 'Kanuni.'), ('mtoto -> jitoto', 'Matokeo.')], 'jitoto')]

# ---- 15.1 Maadili ya kitaifa
WORKED[(K, '15-1', 1)] = [
 ('Hotuba inasema "Uadilifu ni nguzo ya taifa." Tathmini.', [('Je, ni ukweli au maoni?', 'Maoni.'), ('Thibitisha kwa mfano', 'Viongozi waadilifu huletwa maendeleo.')], 'Maoni yanayoungwa na mfano wa viongozi waadilifu.'),
 ('Maadili mawili ya kitaifa ni yapi?', [('Uzalendo', 'Kupenda nchi.'), ('Umoja', 'Kushirikiana.')], 'Uzalendo na umoja')]
WORKED[(K, '15-1', 2)] = [
 ('Fupisha: "Uadilifu ni kutenda mema. Mtu mwadilifu huheshimiwa. Taifa lenye watu waadilifu hustawi." ', [('Wazo kuu: uadilifu', 'Dondoa.'), ('Matokeo: heshima na kustawi', 'Muhimu.'), ('Fupisho', 'Uadilifu huleta heshima na kustawi kwa taifa.')], 'Uadilifu huleta heshima na kustawi kwa taifa.'),
 ('Ufupisho wa maneno 90 unakuwa theluthi. Maneno mangapi?', [('90 / 3', 'Gawanya.'), ('= 30', 'Jibu.')], 'Maneno 30')]
WORKED[(K, '15-1', 3)] = [
 ('Jibu baruapepe: "Tafadhali nijulishe tarehe ya mkutano."', [('Salamu: Ndugu,', 'Adabu.'), ('Jibu: Mkutano ni tarehe 10 Mei.', 'Jibu kamili.'), ('Kimalizio: Wako, Amani', 'Jina.')], 'Ndugu, mkutano ni tarehe 10 Mei. Wako, Amani'),
 ('Sehemu muhimu ya baruapepe ni ipi mbali na mwili?', [('Kichwa cha habari', 'Subject.'), ('Anwani ya mpokeaji', 'To.')], 'Kichwa cha habari na anwani ya mpokeaji')]
WORKED[(K, '15-1', 4)] = [
 ('Badilisha kuwa usemi wa taarifa: Alisema, "Nitakuja kesho."', [('Ondoa alama za nukuu', 'Ondoa.'), ('Badilisha nafsi na wakati', 'Nitakuja -> atakuja.'), ('Andika', 'Alisema kwamba atakuja kesho.')], 'Alisema kwamba atakuja kesho.'),
 ('Badilisha kuwa usemi halisi: Mwalimu alisema kwamba tusome vizuri.', [('Rudisha maneno ya mwalimu', 'Mwalimu alisema, "Someni vizuri."'), ('Weka nukuu na koma', 'Alama sahihi.')], 'Mwalimu alisema, "Someni vizuri."')]
