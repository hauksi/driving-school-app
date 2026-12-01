# -*- coding: utf-8 -*-
"""Byggir spurningabanka (questions.json) úr rannsóknarniðurstöðum (task 0) og
merkjagagnagrunni (task 1). Keyrt:  python3 build_questions.py

Snið hverrar spurningar: { id, flokkur, spurning, valkostir[], rétturIndex,
skýring, heimild }  auk valkvæðs 'merkiId' (tilvísun í id úr task 1) fyrir
mynd-/merkjaspurningar. Valkostir eru skrifaðir með rétta svarið fyrst og
stokkaðir síðan með föstum sæði, svo staðsetning svars er ekki fyrirsjáanleg.
"""
import json
import random

DB = json.load(open('/opt/data/home/git/driving-db/islensk-umferdarmerki-og-reglur.json'))
BY = {x['id']: x for x in DB['faerslur']}

# Heimildir
REGT = "Reglugerð nr. 250/2024 um umferðarmerki og notkun þeirra (sótt á island.is/reglugerdir/nr/0250-2024)"
PROF = "Ísland.is – Ökupróf, fyrsta bílprófið (island.is/oekuprof-fyrsta-bilprofid)"
NAMS = "Samgöngustofa – Námskrá fyrir almenn ökuréttindi, flokk B (samgongustofa.is/media/umferd/okurettindi/Namskra-B.pdf)"
HAND = "Ísland.is – Handbók ökuprófa (island.is/handbaekur/handbok-oekuprofa)"
SKIRT = "Reglugerð um ökuskírteini nr. 830/2011 (island.is/reglugerdir/nr/0830-2011)"


def H(i):
    """Heimild sótt úr task-1 gagnagrunni eftir id."""
    return BY[i]['heimild']


Q = []


def s(flokkur, spurning, valkostir, skyring, merkiId):
    """Mynd-/merkjaspurning: heimild sótt úr gagnagrunni task 1."""
    Q.append({'flokkur': flokkur, 'spurning': spurning, 'valkostir': valkostir,
              'skýring': skyring, 'heimild': H(merkiId), 'merkiId': merkiId})


def t(flokkur, spurning, valkostir, skyring, heimild):
    """Textaspurning með heimild sem gefin er beint."""
    Q.append({'flokkur': flokkur, 'spurning': spurning, 'valkostir': valkostir,
              'skýring': skyring, 'heimild': heimild})


C1 = "Umferðarmerki og yfirborðsmerkingar"
C2 = "Forgangur í umferð"
C3 = "Stöðvun og lagning"
C4 = "Gangbrautir og óvarðir vegfarendur"
C5 = "Hraði, stöðvunarvegalengd og aðstæður"
C6 = "Ljós- og merkjanotkun"
C7 = "Ökutækið og umhverfisþættir"
C8 = "Ökuskírteini, réttindi og opinber umsýsla"
C9 = "Mannlegir þættir, almennt aksturslag og skyndihjálp"

# =========================================================================
# C1 — Umferðarmerki og yfirborðsmerkingar (72: 50 mynd + 22 texti)
# =========================================================================
# Viðvörunarmerki (24)
s(C1, "Á myndinni er þríhyrningslaga skilti með rauðum ramma og svarta beygjuör sem vísar til hægri. Við hvað varar merkið?",
  ["Hættulega beygju til hægri", "Hættulega beygju til vinstri", "Vegur mjókkar fram undan"],
  "Þríhyrningsmerkið 100.1 varar við stakri, hættulegri beygju til hægri. Draga skal úr hraða fyrir beygjuna.", "100.1")
s(C1, "Á myndinni er þríhyrningsmerki þar sem beygjuör vísar til vinstri. Við hvað varar merkið?",
  ["Hættulega beygju til vinstri", "Hættulega beygju til hægri", "Beygju sem er bönnuð"],
  "Merkið 100.2 varar við hættulegri beygju til vinstri; sambærilegt 100.1 en öfug átt.", "100.2")
s(C1, "Á myndinni er merki með krókaðri ör sem sýnir tvo eða fleiri hlykki í röð. Hvað varar það við?",
  ["Hættulegar beygjur í röð", "Eina hættulega beygju", "Vegur mjókkar"],
  "102 varar við tveimur eða fleiri hættulegum beygjum í röð.", "102")
s(C1, "Á myndinni er þríhyrningsmerki með hallaprósentu. Við hvað varar það?",
  ["Bratta brekku fram undan", "Hraðahindrun", "Jarðgöng"],
  "104 varar við brattri brekku; hallinn er sýndur í prósentum, upp eða niður.", "104")
s(C1, "Á myndinni eru tvær lóðréttar línur sem dragast saman. Hvað merkir það?",
  ["Vegur mjókkar fram undan", "Vegur breikkar", "Tvöföld akrein byrjar"],
  "106 varar við því að vegur mjókki verulega fram undan.", "106")
s(C1, "Á myndinni er merki með tákn holu í vegyfirborði. Við hvað varar það?",
  ["Holur í vegyfirborðinu", "Ósléttan veg", "Steinkast"],
  "108.2 varar við kafla þar sem holur hafa eða geta skyndilega myndast í bundnu slitlagi.", "108.2")
s(C1, "Á myndinni er merki með boga eða hrygg. Hvað er fram undan?",
  ["Hraðahindrun á akbraut", "Brött brekka", "Vegheflun"],
  "109 varar við hraðahindrun á akbraut.", "109")
s(C1, "Á myndinni er merki með manni með skóflu. Við hvað varar það?",
  ["Vegavinnu fram undan", "Vegheflun", "Vélavinnu"],
  "110 varar við framkvæmdum á eða við veg.", "110")
s(C1, "Á myndinni er merki þar sem steinar stökkva frá hjóli. Við hvað varar það?",
  ["Steinkast", "Grjóthrun", "Sviptivind"],
  "112 varar við kafla þar sem hætta er á steinkasti.", "112")
s(C1, "Á myndinni er merki þar sem klettur eða grjót hrynur niður. Við hvað varar það?",
  ["Grjóthrun eða snjóflóð", "Steinkast", "Ósléttan veg"],
  "114 varar við grjóthruni eða snjóflóði; stefna tákns sýnir hrunátt.", "114")
s(C1, "Á myndinni er þokutákn. Við hvað varar merkið?",
  ["Skerta sýn vegna veðurs", "Ísingu á vegi", "Sviptivind"],
  "115 varar við kafla þar sem líkur á skertri vegsýn vegna veðurs eru meiri en almennt.", "115")
s(C1, "Á myndinni er bíll með skriðfar. Við hvað varar merkið?",
  ["Sleipan veg", "Ísingu á vegi", "Háa slitlagsbrún"],
  "116.1 varar við kafla þar sem sérstök hætta er á að vegur sé mjög sleipur.", "116.1")
s(C1, "Á myndinni er merki með snjókorni eða frosti. Við hvað varar það?",
  ["Ísingu á vegi", "Sleipan veg", "Snjó á vegi"],
  "116.2 varar við hættu á óvæntri ísingu á vegi.", "116.2")
s(C1, "Á myndinni er merki með bát eða bryggju. Við hvað varar það?",
  ["Bryggjusvæði eða hafnarkant", "Ferju sem er bönnuð", "Gönguleið"],
  "120 varar við bryggjusvæði, hafnarkanti eða ferjulægi.", "120")
s(C1, "Á myndinni er merki með göngmunn. Við hvað varar það?",
  ["Jarðgöng fram undan", "Einbreiða brú", "Hringtorg"],
  "122 varar við jarðgöngum fram undan.", "122")
s(C1, "Á myndinni er merki með fótgangandi á gönguleið. Við hvað varar það?",
  ["Gangbraut fram undan", "Göngustíg", "Börn á ferð"],
  "140 varar við gangbraut fram undan; auka skal aðgát.", "140")
s(C1, "Á myndinni er merki með tveimur börnum á ferð. Við hvað varar það?",
  ["Börn á eða við veginn", "Gangandi vegfarendur", "Vélavinnu"],
  "142 varar við börnum við veg; sérstakrar aðgætlu er þörf.", "142")
s(C1, "Á myndinni er merki með hjóli. Við hvað varar það?",
  ["Hjólandi vegfarendur", "Reiðmenn", "Vélavinna"],
  "144 varar við mikilli umferð reiðhjóla og léttra bifhjóla.", "144")
s(C1, "Á myndinni er merki með skissu af dýri. Við hvað varar það?",
  ["Dýr á eða við veginn", "Reiðmenn", "Börn"],
  "146 varar við dýrum á eða við veg; sýnt er það dýr sem varað er við.", "146")
s(C1, "Á myndinni eru tvær örvar í gagnstæðar áttir. Við hvað varar merkið?",
  ["Tvístefnuakstur", "Einstefnuakstur", "Vegur mjókkar"],
  "148 varar við því að umferð sé í báðar áttir eftir veginum.", "148")
s(C1, "Á myndinni er röð bíla. Við hvað varar merkið?",
  ["Umferðartafir fram undan", "Slys", "Vegavinnu"],
  "149 varar við því að vænta megi tafa vegna umferðar.", "149")
s(C1, "Á myndinni er merki með vindpípu eða bylgju. Við hvað varar það?",
  ["Sviptivind", "Lágflug", "Skerta sýn"],
  "152 varar við svæði þar sem miklir sviptivindar eru tíðir.", "152")
s(C1, "Á myndinni er merki með hesti og knapa. Við hvað varar það?",
  ["Reiðmenn á eða við veginn", "Hjólandi vegfarendur", "Dýr"],
  "155 varar við umferð reiðmanna eða að reiðstígur þveri veg.", "155")
s(C1, "Á myndinni er merki með upphrópunarmerki (!). Hvað merkir það?",
  ["Aðra hættu sem nánar er skýrð á undirmerki", "Almenna hættu sem ekki er hægt að skýra", "Brotinn veg"],
  "156 er notað ásamt undirmerki sem tilgreinir hættuna nánar.", "156")

# Bannmerki (10)
s(C1, "Á myndinni er rauður hringur með hvítum láréttum röndum. Hvað merkir hann?",
  ["Innakstur allra ökutækja bannaður", "Einstefnuakstur", "Allur akstur í báðar áttir bannaður"],
  "302 bannar innakstur allra ökutækja, þar með talin reiðhjól og létt bifhjól.", "302")
s(C1, "Á myndinni er rauður hringur með svörtum bíl. Hvað er bannað?",
  ["Akstur vélknúinna ökutækja", "Allur akstur", "Akstur vörubifreiða"],
  "306.1 bannar akstur vélknúinna ökutækja.", "306.1")
s(C1, "Á myndinni er rauður hringur með hjóli. Hvað er bannað?",
  ["Hjólreiðar", "Hjólastígur", "Hjólarein"],
  "306.6 bannar hjólreiðar.", "306.6")
s(C1, "Á myndinni er rauður hringur með tveimur lóðréttum örvum og tölustaf. Hvað takmarkar merkið?",
  ["Mesta leyfilega breidd ökutækja", "Mesta leyfilega hæð", "Minnsta bil milli ökutækja"],
  "312 takmarkar breidd ökutækja í metrum.", "312")
s(C1, "Á myndinni er rauður hringur með tölustaf sem táknar þyngd. Hvað takmarkar merkið?",
  ["Mesta leyfilega heildarþyngd ökutækja", "Mesta leyfilega lengd", "Takmarkaðan ásþunga"],
  "318.1 takmarkar heildarþyngd ökutækja í heilum tonnum.", "318.1")
s(C1, "Á myndinni er rauður hringur með yfirstrikaðri beygjuör. Hvað er bannað?",
  ["Beygja í þá átt sem tilgreind er", "U-beygja", "Framúrakstur"],
  "330 bannar beygju í tilgreinda átt, þar með talið að snúa við.", "330")
s(C1, "Á myndinni er rauður hringur með tveimur bílum þar sem sá vinstri er rauður. Hvað er bannað?",
  ["Framúrakstur vélknúinna ökutækja", "Framúrakstur vörubifreiða", "Allur framúrakstur er afnuminn"],
  "334 bannar framúrakstur annarra vélknúinna ökutækja en tvíhjóla.", "334")
s(C1, "Á myndinni er rauður hringur með tölustaf í miðju. Hvað merkir hann?",
  ["Sérstaka takmörkun hámarkshraða", "Lágmarkshraða", "Leiðbeinandi hámarkshraða"],
  "362 sýnir hámarkshraða í km/klst. sem gildir þar til annað er merkt.", "362")
s(C1, "Á myndinni er blár hringur með rauðum ramma og tveimur skálínum. Hvað er bannað?",
  ["Að stöðva ökutæki", "Að leggja ökutæki", "Allur akstur"],
  "370 bannar að stöðva ökutæki þeim megin vegar sem merkið stendur.", "370")
s(C1, "Á myndinni er blár hringur með rauðum ramma og einni skálínu. Hvað er bannað?",
  ["Að leggja ökutæki", "Að stöðva ökutæki", "Innakstur"],
  "372 bannar lagningu en leyfir stutta stöðvun.", "372")

# Boðmerki (4)
s(C1, "Á myndinni er blár hringur með hvítri ör. Hvað merkir hann?",
  ["Skylt að aka í þá stefnu sem örin vísar", "Bannað að aka í aðra stefnu, án skyldu", "Leiðbeinandi stefna"],
  "402 er boðmerki; skylt er að aka í stefnu örvarinnar.", "402")
s(C1, "Á myndinni er blár hringur með hjóli. Hvað merkir hann?",
  ["Stíg eingöngu ætlaður reiðhjólum og léttum bifhjólum", "Stígur fyrir alla umferð", "Göngustígur"],
  "410 merkir hjólastíg eingöngu ætlaðan reiðhjólum og léttum bifhjólum.", "410")
s(C1, "Á myndinni er blár hringur með fótgangandi. Hvað merkir hann?",
  ["Göngustíg aðallega ætlaðan gangandi vegfarendum", "Hjólastíg", "Gangbraut yfir akbraut"],
  "412 merkir göngustíg.", "412")
s(C1, "Á myndinni er blár hringur með tölustaf (ekki í rauðum ramma). Hvað merkir hann?",
  ["Lágmarkshraða á akrein", "Hámarkshraða", "Leiðbeinandi hraða"],
  "455 sýnir lágmarkshraða í km/klst. sem ekki má fara undir.", "455")

# Sérreglumerki (3)
s(C1, "Á myndinni er blár ferningur með hvítri ör. Hvað merkir hann?",
  ["Einstefnuakstur í þá átt sem örin vísar", "Tvístefnuakstur", "Botngata"],
  "526 merkir einstefnuakstur.", "526")
s(C1, "Á myndinni er blár ferningur með húsi og barni. Hvað merkir hann?",
  ["Vistgötu – aka skal mjög hægt og víkja fyrir gangandi", "Göngugötu – akstur bannaður", "Hraðahindrun"],
  "540 markar vistgötu; hámarkshraði er 15 km/klst. og víkja skal fyrir gangandi.", "540")
s(C1, "Á myndinni er blár ferningur með gangandi fólki. Hvað merkir hann?",
  ["Göngugötu – vélknúinn akstur almennt óheimill", "Vistgötu", "Þéttbýli"],
  "548 markar göngugötu; akstur vélknúinna ökutækja er almennt óheimill.", "548")

# Upplýsingamerki (2)
s(C1, "Á myndinni er blár ferningur með 'T'. Hvað merkir hann?",
  ["Botngötu – vegur liggur ekki í gegn", "Einbreiða brú", "Göngugötu"],
  "652.7 merkir botngötu.", "652.7")
s(C1, "Á myndinni er merki með myndavélartákni. Hvað varar það við?",
  ["Löggæslumyndavél sem getur myndað hraðabrot", "Rafrænni gjaldtöku", "Neyðarsíma"],
  "655.61 varar við sjálfvirkri hraðamyndavél.", "655.61")

# Vegvísar og þjónustumerki (1)
s(C1, "Á myndinni er gul örtafla með staðarheiti. Hvað er þetta?",
  ["Vegvísir sem vísar á áfangastað í þá átt sem sýnd er", "Staðarheiti", "Fjarlægðartafla"],
  "713 er vegvísir með staðarheiti.", "713")

# Undirmerki (2)
s(C1, "Á myndinni er hvítur ferhyrningur með tölustaf undir aðalmerki. Hvað sýnir hann?",
  ["Fjarlægð að þeim stað sem aðalmerkið á við", "Lengd gildissvæðis", "Gildistíma"],
  "802 sýnir fjarlægð að stað aðalmerkis.", "802")
s(C1, "Á myndinni er undirmerki með brú. Við hvað varar það?",
  ["Einbreiða brú fram undan", "Jarðgöng", "Vegur mjókkar"],
  "854.2 varar við einbreiðri brú.", "854.2")

# Yfirborðsmerkingar (4)
s(C1, "Á myndinni er hálfbrotin lína (langar línur, stutt bil). Hvað merkir hún?",
  ["Hálfbrotin lína – sýn fram á við of stutt fyrir hefðbundinn framúrakstur", "Brotin miðlína – frjáls framúrakstur", "Óbrotin miðlína"],
  "1002 er varúðarlína; framúrakstur er aðeins heimill með mikilli varúð.", "1002")
s(C1, "Á myndinni er óbrotin hvít miðlína. Hvað merkir hún?",
  ["Óbrotin miðlína – óheimilt og hættulegt að aka yfir hana", "Brotin miðlína – má aka yfir hana", "Gul brotin kantlína"],
  "1004 er óbrotin lína; yfirferð er óheimil nema brýn nauðsyn beri til (sbr. 25. gr. umferðarlaga).", "1004")
s(C1, "Á myndinni er gul óbrotin lína við brún akbrautar. Hvað merkir hún?",
  ["Gula óbrotna kantlínu – bannað að stöðva eða leggja", "Gula brotna kantlínu – bannað að leggja", "Hvíta óbrotna kantlínu"],
  "1013.2 er gul óbrotin kantlína; hún bannar bæði stöðvun og lagningu.", "1013.2")
s(C1, "Á myndinni eru samhliða hvítar rendur þvert á akbraut. Hvað er þetta?",
  ["Gangbrautarmerking – gangandi hefur forgang nema ljós stýri", "Hjólaþverun", "Bannsvæði"],
  "1024 er gangbrautarmerking; gangandi hefur forgang nema umferðarljós stýri.", "1024")

# C1 texti (22)
t(C1, "Hvað einkennir viðvörunarmerki að jafnaði?",
  ["Þríhyrningslaga skilti með rauðum ramma og gulum grunni", "Rauðan hring á hvítum grunni", "Bláan hring með hvítu tákni"],
  "Viðvörunarmerki vara við hættu og eru þríhyrningslaga með rauðum ramma og gulum grunni.", REGT)
t(C1, "Hvað einkennir bannmerki að jafnaði?",
  ["Hringlaga skilti, venjulega með rauðum ramma á hvítum grunni", "Þríhyrning með gulum grunni", "Bláan ferning"],
  "Bannmerki banna tiltekna háttsemi og eru hringlaga, oftast með rauðum ramma.", REGT)
t(C1, "Hvað einkennir boðmerki að jafnaði?",
  ["Bláan hring með hvítu tákni", "Rauðan hring", "Gulan þríhyrning"],
  "Boðmerki skylda ákveðna háttsemi og eru bláir hringir með hvítu tákn.", REGT)
t(C1, "Hvað merkir rauð skálína yfir tákn á merki?",
  ["Að háttsemin sem táknið sýnir sé bönnuð", "Að háttsemin sé skyldubundin", "Að merkið eigi aðeins við vörubifreiðar"],
  "Rauð skálína yfir tákni táknar bann.", REGT)
t(C1, "Hvert er hlutverk undirmerkja (800-flokks)?",
  ["Að skýrgreina nánar gildissvið, tíma eða tegund umferðar fyrir aðalmerkið", "Að koma í stað aðalmerkis", "Að gefa eingöngu hámarkshraða"],
  "Undirmerki skýra nánar hvenær, hvar eða fyrir hverja aðalmerkið gildir.", REGT)
t(C1, "Hvað merkir blátt boðmerki með fótgangandi á gönguleið (412)?",
  ["Göngustíg sem er aðallega ætlaður gangandi vegfarendum", "Bann við göngu", "Gangbraut yfir akbraut"],
  "412 er boðmerki og merkir göngustíg.", H("412"))
t(C1, "Hvað er yfirborðsmerking?",
  ["Málning á vegyfirborði (lína, ör, letur) sem stýrir umferð", "Skilti sem stendur við veginn", "Ljós sem stýrir umferð"],
  "Yfirborðsmerkingar eru málning á veginum sjálfum.", REGT)
t(C1, "Hvað merkir brotin miðlína (1000)?",
  ["Skilur akreinar og má aka yfir hana sé gætt varúðar", "Bannar alla umferð", "Merkir kant akbrautar"],
  "Brotin miðlína skilur akreinar; yfirferð er heimil með varúð.", H("1000"))
t(C1, "Hvað merkir óbrotin miðlína (1004)?",
  ["Óheimilt og hættulegt er að aka yfir hana", "Heimilt að aka yfir hana hvenær sem er", "Hún merkir stöðvunarlínu"],
  "Óbrotin miðlína má ekki aka yfir nema brýn nauðsyn beri til (frávik 25. gr. umferðarlaga).", H("1004"))
t(C1, "Hvað merkir gul brotin kantlína (1013.1)?",
  ["Óheimilt að leggja ökutæki (má stöðva stutta stund)", "Bannað að stöðva og leggja", "Hún markar akrein fyrir hjól"],
  "Gul brotin kantlína bannar lagningu en leyfir stöðvun.", H("1013.1"))
t(C1, "Hvað er bannsvæði á vegi (1014)?",
  ["Svæði þar sem öll umferð ökutækja er bönnuð", "Svæði ætlað bílastæði", "Svæði fyrir hópbifreiðar"],
  "Bannsvæði er afmarkað með óbrotnum línum og skálínum; öll umferð er bönnuð.", H("1014"))
t(C1, "Hvað merkir stöðvunarlína (1020)?",
  ["Skylt er að stöðva áður en komið er að línunni, ef merki eða ljós krefst þess", "Heimilt er að stöðva, en ekki skylt", "Hún merkir gangbraut"],
  "Stöðvunarlína verkar ásamt merki 204 eða umferðarljósum.", H("1020"))
t(C1, "Hvað merkir biðskyldumerking (1022)?",
  ["Ökumanni ber að veita öðrum vegfarendum forgang; notuð með merki 202", "Að vegurinn sé lokaður", "Að skylt sé að stöðva algjörlega"],
  "Biðskyldumerking er röð þríhyrninga og er notuð ásamt biðskyldumerkinu 202.", H("1022"))
t(C1, "Hvað merkir stefnuör á akrein (1034.1)?",
  ["Akreinina á að nota til aksturs í þá átt sem örin vísar", "Að akreinin sé lokuð", "Að akreinin endi"],
  "Stefnuör stýrir því í hvaða átt akreinin er notuð.", H("1034.1"))
t(C1, "Hvað merkir hvinrönd (1027.2)?",
  ["Hljóðframkallandi merking sem varar vegfaranda, t.d. um lækkun hámarkshraða", "Máluð hraðahindrun", "Gangbrautarmerking"],
  "Hvinrönd gefur hljóðmerki sem vekur athygli vegfarandans.", H("1027.2"))
t(C1, "Hvað merkir tvöföld miðlína (1006)?",
  ["Tvær miðlínur samhliða; sömu reglur gilda um hvora línu og einstakar línur", "Tvær aðskildar akbrautir", "Bannsvæði"],
  "Tvöföld miðlína samanstendur af tveimur línum; hvora um sig má túlka eftir því hvort hún er brotin eða óbrotin.", H("1006"))
t(C1, "Hvað merkir stýrilína (1010)?",
  ["Afmarkar akstursleið umferðar sem beygir á vegamótum", "Merkir miðju akbrautar", "Hún er gangbrautarmerking"],
  "Stýrilína afmarkar akstursleið beygjandi umferðar.", H("1010"))
t(C1, "Hvað merkir óbrotin kantlína (1012.2)?",
  ["Markar hluta akbrautar ætlaðan ökutækjum; óheimilt að aka yfir nema nauðsyn beri til", "Bannað að leggja", "Gangbraut"],
  "Óbrotin kantlína markar akbrautina; yfirferð er óheimil nema nauðsyn beri til.", H("1012.2"))
t(C1, "Hvað merkir merkið um rafræna gjaldtöku (659)?",
  ["Ekið er inn á veg eða svæði þar sem gjald er innheimt rafrænt", "Vegur er lokaður", "Bannað er að stöðva"],
  "659 er upplýsingamerki um rafræna gjaldtöku.", H("659"))
t(C1, "Hvað merkir merkið 'Þéttbýli' (544)?",
  ["Ekið er inn á svæði þar sem almennur hámarkshraði er 50 km/klst.", "Ekið er inn á göngugötu", "Ekið er inn á vistgötu"],
  "544 markar þéttbýli; almennur hámarkshraði þar er 50 km/klst.", H("544"))
t(C1, "Hvað einkennir vegvísa (t.d. 711, 713)?",
  ["Þeir gefa leiðbeinandi upplýsingar um áfangastaði og vegi", "Þeir banna tiltekna háttsemi", "Þeir skylda tiltekna háttsemi"],
  "Vegvísar og þjónustumerki gefa leiðbeinandi upplýsingar.", REGT)
t(C1, "Hvað er í 'Önnur merki' (900-flokki)?",
  ["Merki eins og gátskjöldar, hindrunarslár og vegstikur", "Aðeins viðvörunarmerki", "Aðeins bannmerki"],
  "900-flokkurinn nær yfir gátskjöld, hindrunarslá, gátstaur og vegstiku.", REGT)

# =========================================================================
# C2 — Forgangur í umferð (32: 10 mynd + 22 texti)
# =========================================================================
s(C2, "Á myndinni er öfugur þríhyrningur með rauðum ramma og hvítum grunni. Hvað merkir hann?",
  ["Biðskyldu – ég skal veita umferð á veginum forgang", "Stöðvunarskyldu – ég skal nema staðar", "Aðalbraut – ég hef forgang"],
  "202 er biðskyldumerki; veita skal forgang en ekki endilega nema staðar.", "202")
s(C2, "Á myndinni er átthyrningur með rauðum grunni og hvítum texta (STOP). Hvað merkir hann?",
  ["Stöðvunarskyldu – nema skal staðar og veita forgang", "Biðskyldu – nægir að hægja á", "Aðalbraut"],
  "204 er stöðvunarskyldumerki; skilyrðislaust skal nema staðar og veita forgang.", "204")
s(C2, "Á myndinni er tígull með hvítum ramma og gulum grunni. Hvað merkir hann?",
  ["Aðalbraut – umferð á veginum hefur forgang", "Aðalbraut endar", "Biðskyldu"],
  "206 táknar aðalbraut; umferð á veginum hefur forgang gagnvart hliðarvegum.", "206")
s(C2, "Á myndinni er tígull með gulum grunni og svartri rönd. Hvað merkir hann?",
  ["Aðalbraut endar – forgangur gagnvart hliðarvegum fellur niður", "Aðalbraut hefst", "Hringtorg"],
  "208 markar enda aðalbrautar.", "208")
s(C2, "Á myndinni er hringur með rauðum ramma, hvítum grunni og tveimur örvum. Hvað merkir hann?",
  ["Skylt að veita umferð sem kemur á móti forgang, t.d. við þrengingu", "Ég hef forgang", "Vegurinn er lokaður"],
  "212 skyldar til að veita mótandi umferð forgang.", "212")
s(C2, "Á myndinni er blár ferningur með hvítum örvum. Hvað merkir hann?",
  ["Umferð á móti veitir mér forgang", "Ég skal veita mótandi umferð forgang", "Einstefnuakstur"],
  "214 gefur mér forgang; mótandi umferð veitir.", "214")
s(C2, "Á myndinni er blár ferningur með fléttutákni. Hvað merkir hann?",
  ["Fléttuakstur – akreinar renna saman og ökutæki fara á víxl", "Hringtorg fram undan", "Vegur mjókkar"],
  "216 táknar fléttuakstur þar sem tvær akreinar renna saman í eina.", "216")
s(C2, "Á myndinni er þríhyrningsmerki með þremur punktum í ljósi. Við hvað varar það?",
  ["Umferðarljós fram undan", "Bannað að aka", "Hringtorg"],
  "132 varar við umferðarljósum fram undan.", "132")
s(C2, "Á myndinni er þríhyrningsmerki með krossi þar sem þykk lína er lárétt. Við hvað varar það?",
  ["Hættuleg vegamót þar sem umferð frá hægri hefur forgang", "Vegamót þar sem ég hef forgang", "Vegamót sem eru lokuð"],
  "124 varar við hættulegum vegamótum þar sem umferð frá hægri hefur forgang.", "124")
s(C2, "Á myndinni er þríhyrningsmerki með þremur örvum í hring. Við hvað varar það?",
  ["Hringtorg fram undan", "Vegamót með fjórum vegum", "Umferðarljós"],
  "126 varar við hringtorgi fram undan.", "126")

t(C2, "Hvað segir hægri reglan á vegamótum?",
  ["Sá sem hefur hinn á hægri hönd hefur forgang, nema sérreglur gildi", "Sá sem kemur fyrst hefur alltaf forgang", "Sá sem ekur hraðar hefur forgang"],
  "Hægri reglan er almenn forgangsregla á vegamótum margra vega.", H("REG-01"))
t(C2, "Tveir bílar koma úr gagnstæðum áttum og beygja báðir til vinstri. Hvernig skal aka fram hjá hvor öðrum?",
  ["Vinstra megin hvor fram hjá öðrum", "Hægra megin hvor fram hjá öðrum", "Sá sem er á stærri veginum fer fyrst"],
  "Þegar báðir beygja til vinstri aka þeir vinstra megin hvor fram hjá öðrum.", H("REG-02"))
t(C2, "Hver hefur forgang við hringtorg?",
  ["Umferð sem er þegar í hringtorginu", "Umferð sem er að koma inn í hringtorgið", "Sá sem kemur fyrst að torginu"],
  "Ökumaður sem ekur að hringtorgi veitir þeim sem eru í torginu forgang.", H("REG-03"))
t(C2, "Hvað á að gera þegar komið er að stöðvunarskyldumerki (STOP)?",
  ["Nema staðar og veita umferð forgang", "Hægja á og veita forgang ef þörf krefur", "Aka áfram ef ekkert sést"],
  "STOP krefst algjörrar stöðvunar áður en forgangur er veittur.", H("204"))
t(C2, "Hver hefur forgang á gatnamótum þar sem biðskyldumerki (202) stendur?",
  ["Umferð á veginum sem ekið er inn á eða yfir", "Ég sem nálgast merkið", "Sá sem kemur frá vinstri"],
  "Biðskylda þýðir að veita skal umferð á veginum forgang.", H("202"))
t(C2, "Hvað gildir um aðalbraut (206)?",
  ["Umferð á veginum hefur forgang gagnvart hliðarvegum", "Umferð á hliðarvegum hefur forgang", "Enginn hefur forgang"],
  "206 táknar aðalbraut með forgangi gagnvart hliðarvegum.", H("206"))
t(C2, "Þegar aðalbraut endar (208), hvað breytist?",
  ["Forgangur gagnvart hliðarvegum fellur niður", "Hámarkshraði hækkar", "Bann við framúrakstri hefst"],
  "208 markar enda aðalbrautar; almenna hægri reglan tekur þá við.", H("208"))
t(C2, "Hvað þýðir að umferð á móti veiti mér forgang (214)?",
  ["Mótandi umferð lætur mig fara fyrst, t.d. við þrengingu", "Ég skal veita mótandi umferð forgang", "Umferð er bönnuð"],
  "214 gefur mér forgang; mótandi umferð veitir.", H("214"))
t(C2, "Hvað á að gera við merki 212 (skylt að veita mótandi umferð forgang)?",
  ["Víkja fyrir umferð sem kemur á móti", "Halda áfram fyrst", "Stöðva í tíu sekúndur"],
  "212 skyldar mig til að veita mótandi umferð forgang.", H("212"))
t(C2, "Hvernig er umferð stýrt á gatnamótum þar sem umferðarljós eru óvirk?",
  ["Farið er eftir almennum forgangsreglum, svo sem hægri reglu", "Allir mega aka óhindrað", "Fyrsti bíllinn hefur alltaf forgang"],
  "Séu ljós óvirk gilda almennar forgangsreglur.", H("REG-01"))
t(C2, "Hvað þýðir rautt umferðarljós?",
  ["Óheimilt er að aka gegn rauðu ljósi; stöðva skal fyrir stöðvunarlínu", "Aka má ef ekkert sést", "Hægja á og aka áfram"],
  "Rautt ljós bannar akstur.", H("REG-29"))
t(C2, "Hvað á að gera þegar umferðarljós verður gult?",
  ["Stöðva ef það er öruggt, annars ljúka yfirferð með varúð", "Aka áfram á fullum hraða", "Bakka til baka"],
  "Gult ljós varar við að rautt taki við; stöðva skal ef það er öruggt.", H("REG-29"))
t(C2, "Grænt ljós er kveikt en gangandi er á gangbrautinni. Hvað gildir?",
  ["Víkja skal fyrir gangandi á gangbrautinni", "Gangandi skal víkja fyrir bílnum", "Aka má áfram án aðgæslu"],
  "Grænt gefur akstur heimilan en víkja skal fyrir gangandi.", H("REG-30"))
t(C2, "Hvað á að gera þegar lögreglumaður stýrir umferð á gatnamótum?",
  ["Fylgja fyrirmælum lögreglumanns umfram merki og ljós", "Fylgja umferðarljósum umfram löggu", "Stöðva og bíða án fyrirmæla"],
  "Fyrirmæli lögreglu ganga framar merkjum og ljósum.", "Umferðarlög nr. 77/2019, 7. og 8. gr. (sótt á althingi.is/lagas/nuna/2019077.html)")
t(C2, "Hver hefur forgang á ómerktum gatnamótum tveggja vega?",
  ["Sá sem hefur hinn á hægri hönd", "Sá sem er á breiðari veginum", "Sá sem kemur fyrst"],
  "Hægri reglan gildir.", H("REG-01"))
t(C2, "Bíll kemur úr hliðarvegi að þjóðvegi með aðalbraut (206). Hver hefur forgang?",
  ["Bíllinn á þjóðveginum", "Bíllinn úr hliðarveginum", "Sá sem kemur fyrst"],
  "Aðalbraut hefur forgang gagnvart hliðarvegum.", H("206"))
t(C2, "Hvað á að gera á gatnamótum þar sem ekkert merki né ljós er og tveir bílar mætast?",
  ["Beita hægri reglu og veita þeim forgang sem kemur frá hægri", "Aka áfram hraðar", "Stöðva báðir"],
  "Hægri regla gildir.", H("REG-01"))
t(C2, "Hvenær á að víkja fyrir neyðarökutæki í forgangsakstri?",
  ["Þegar það notar sérstök ljós- eða hljóðmerki og nauðsyn ber", "Aðeins ef það er fyrir aftan mig", "Aldrei"],
  "Vegfarendur skulu víkja úr vegi fyrir neyðarökutækjum í forgangsakstri.", H("REG-24"))
t(C2, "Hvað gildir um forgang gangandi við gönguþverun sem ekki er stýrt með ljósum?",
  ["Ökumaður skal víkja fyrir gangandi", "Gangandi skal alltaf víkja", "Sá sem er fyrr á staðnum hefur forgang"],
  "Ökumaður sem nálgast gönguþverun skal aka þannig að hann valdi gangandi ekki hættu.", H("REG-30"))
t(C2, "Hvað merkir fléttuakstur (216)?",
  ["Tvær akreinar renna saman og ökutæki fara á víxl", "Eitt ökutæki hefur alltaf forgang", "Akrein er lokuð"],
  "Við fléttuakstur fara ökutæki á víxl af hvorri akrein.", H("216"))
t(C2, "Hvað á að gera við merki 125 (vegamót þar sem ég hef forgang)?",
  ["Halda áfram með varúð en ég hef forgang gagnvart hliðarvegum", "Veita öllum forgang", "Stöðva alltaf"],
  "125 gefur forgang á veginum gagnvart hliðarvegum.", H("125"))
t(C2, "Í hringtorgi með tveimur akreinum, hvað á að gera?",
  ["Velja akrein eftir því hvar á að fara út og víkja fyrir umferð í torginu", "Velja alltaf vinstri akrein", "Aka í gegn án aðgæslu"],
  "Í tveggja akreina hringtorgi skal velja akrein eftir útkeyrslu og víkja fyrir umferð í torginu.", H("REG-03"))

# =========================================================================
# C3 — Stöðvun og lagning (8 texti)
# =========================================================================
t(C3, "Hvar má ekki stöðva ökutæki?",
  ["Á gangbraut, á vegamótum og innan 5 m frá þeim", "Á bílastæði", "Við vegkant"],
  "Bönn um stöðvun eru í 29. gr. umferðarlaga, m.a. á gangbraut og vegamótum.", H("REG-22"))
t(C3, "Hver er munurinn á að stöðva og að leggja ökutæki?",
  ["Stöðvun er stutt hlé með ökumann við stjórn; lagning er að skilja bílinn eftir", "Enginn munur", "Stöðvun er alltaf lengri en lagning"],
  "Lagning felur í sér að yfirgefa ökutækið; stöðvun er skammvinn.", H("REG-22"))
t(C3, "Hvað merkir merki 370 (blár hringur með rauðum ramma og tveimur skálínum)?",
  ["Bannað er að stöðva þeim megin vegar sem merkið stendur", "Aðeins bannað að leggja", "Bifreiðastæði"],
  "370 bannar alla stöðvun nema hún sé nauðsynleg.", H("370"))
t(C3, "Hvað merkir merki 372 (blár hringur með einni skálínu)?",
  ["Bannað að leggja en leyfilegt að stöðva stutta stund", "Bannað að stöðva", "Má leggja ótakmarkað"],
  "372 bannar lagningu en leyfir stöðvun.", H("372"))
t(C3, "Má stöðva á gangbraut?",
  ["Nei, ökumaður skal ekki nema staðar á gangbraut", "Já, ef það er stutt", "Já, ef enginn gangandi er"],
  "Stöðvun á gangbraut er bönnuð.", H("REG-23"))
t(C3, "Hvar er bannað að leggja bíl í þéttbýli?",
  ["Á gangbraut og innan 5 m frá henni, á vegamótum og fyrir framan innkeyrslur", "Á bílastæðum", "Við hlið vegar"],
  "Bönn um lagningu koma fram í 29. gr. umferðarlaga.", H("REG-22"))
t(C3, "Hvað merkir merkið 552.1 (blár ferhyrningur með P)?",
  ["Bifreiðastæði – heimilt að leggja nema annað sé tekið fram", "Stöðvunarbann", "Neyðarútskot"],
  "552.1 markar bifreiðastæði.", H("552.1"))
t(C3, "Má leggja bíl fyrir framan útkeyrslu annars aðila?",
  ["Nei, það er bannað", "Já, ef stutt er", "Já, ef engin umferð er"],
  "Lagning fyrir framan útkeyrslu er bönnuð.", H("REG-22"))

# =========================================================================
# C4 — Gangbrautir og óvarðir vegfarendur (8: 2 mynd + 6 texti)
# =========================================================================
s(C4, "Á myndinni er blár ferningur með fótgangandi á gönguleið (sérreglumerki). Hvað merkir hann?",
  ["Gangbraut ætluð gangandi vegfarendum til að komast yfir akbraut", "Göngustíg", "Hjólaþverun"],
  "516 markar gangbraut og er notuð ásamt yfirborðsmerkingu 1024.", "516")
s(C4, "Á myndinni er þríhyrningsmerki með fótgangandi á ferð. Við hvað varar það?",
  ["Gangandi vegfarendur á ferð – auka skal aðgát", "Börn á ferð", "Vélavinna"],
  "141 varar við gangandi vegfarendum.", "141")
t(C4, "Hvað skal gera þegar gangandi vegfarandi er á eða við gangbraut?",
  ["Víkja fyrir gangandi og aka þannig að hann verði ekki fyrir hættu", "Aka áfram ef maðurinn er ekki á minni akrein", "Flauta og halda áfram"],
  "Ökumaður skal víkja fyrir gangandi á gangbraut.", H("REG-30"))
t(C4, "Hvað á að gera við skólabíl með blikkandi gulum ljósum?",
  ["Víkja og stöðva ef börn eru að fara út eða inn", "Aka fram úr", "Halda áfram óhindrað"],
  "Sérstakrar aðgætlu er þörf við börn nálægt skólum.", H("REG-12"))
t(C4, "Hvað merkir gangbrautarmerking (zebra)?",
  ["Gangandi hefur forgang yfir akbrautina nema umferðarljós stýri", "Aðeins viðvörun, engin forgangsregla", "Bannsvæði"],
  "Gangbrautarmerking veitir gangandi forgang.", H("1024"))
t(C4, "Hvernig á að haga akstri nálægt hópi barna við veg?",
  ["Auka aðgát og draga úr hraða; börn eru ófyrirsjáanleg", "Halda jöfnum hraða", "Flauta og halda áfram"],
  "Ökuhraði skal miðast við aðstæður; börn eru sérstaklega viðkvæmir vegfarendur.", H("REG-11"))
t(C4, "Hver hefur forgang á hjólaþverun sem stýrt er með ljósum?",
  ["Sá sem hefur grænt ljós, en ökumaður skal sýna aðgát", "Hjólandi alltaf", "Ökumaður alltaf"],
  "Forgangur fer eftir ljósum en aðgát skal ætíð sýnd.", H("REG-30"))
t(C4, "Hvernig á að aka fram hjá gangandi vegfaranda á vegi án gangstéttar?",
  ["Aka eins langt til hliðar og hægt er og draga úr hraða", "Halda áfram á sama hraða", "Aka mjög nálægt honum"],
  "Sýna skal óvarðum vegfarendum tillitssemi og halda nægilegu hliðarbili.", H("REG-25"))

# =========================================================================
# C5 — Hraði, stöðvunarvegalengd og aðstæður (8 texti)
# =========================================================================
t(C5, "Hver er almennur hámarkshraði í þéttbýli?", ["50 km/klst.", "60 km/klst.", "80 km/klst."],
  "Í þéttbýli er almennur hámarkshraði 50 km/klst.", H("REG-04"))
t(C5, "Hver er almennur hámarkshraði utan þéttbýlis á malarvegi?", ["80 km/klst.", "90 km/klst.", "70 km/klst."],
  "Utan þéttbýlis á malarvegi er hámarkshraði 80 km/klst.", H("REG-05"))
t(C5, "Hver er almennur hámarkshraði utan þéttbýlis á bundnu slitlagi?", ["90 km/klst.", "80 km/klst.", "100 km/klst."],
  "Utan þéttbýlis á bundnu slitlagi er hámarkshraði 90 km/klst.", H("REG-06"))
t(C5, "Hver er hæsti mögulegi hámarkshraði á aðgreindum vegum á Íslandi?", ["110 km/klst.", "100 km/klst.", "120 km/klst."],
  "Ákveða má hærri hraðamörk, þó ekki hærri en 110 km/klst., á aðgreindum vegum.", H("REG-07"))
t(C5, "Hver er hámarkshraði á vistgötu?", ["15 km/klst.", "30 km/klst.", "50 km/klst."],
  "Um vistgötu ber að aka hægt og eigi hraðar en 15 km/klst.", H("REG-08"))
t(C5, "Hvernig er hemlunarvegalengd háð hraðanum?", ["Hún lengist mjög hratt þegar hraði eykst", "Hún helst óbreytt", "Hún styttist"],
  "Hemlunarvegalengd eykst með auknum hraða.", H("REG-11"))
t(C5, "Af hverju lengist stöðvunarvegalengd á blautum veginum?", ["Vegna minna viðnáms milli hjóla og vegar", "Vegna meira viðnáms", "Vegna betri hemla"],
  "Blautt yfirborð minnkar viðnám og lengir stöðvunarvegalengd.", H("REG-11"))
t(C5, "Hvað felur í sér að miða ökuhraða við aðstæður?",
  ["Að aka ekki hraðar en öryggi annarra og aðstæður leyfa, þótt hraðamörk leyfi meira", "Að aka alltaf á hámarkshraða", "Að aka hraðar en merki segja"],
  "Ökuhraði skal jafnan miðaður við aðstæður með tilliti til öryggis annarra.", H("REG-11"))

# =========================================================================
# C6 — Ljós- og merkjanotkun (8 texti)
# =========================================================================
t(C6, "Hvenær skulu ökuljós vera tendruð?", ["Ávallt við akstur vélknúins ökutækis", "Aðeins í myrkri", "Aðeins í þoku"],
  "Við akstur vélknúins ökutækis skulu lögboðin ökuljós ávallt vera tendruð.", H("REG-21"))
t(C6, "Hvað á að gera með stefnuljós fyrir beygju?", ["Gefa stefnumerki með góðum fyrirvara", "Gefa stefnumerki rétt áður en beygt er", "Þarf ekki að gefa stefnumerki"],
  "Ökumaður skal með góðum fyrirvara gefa stefnumerki áður en hann beygir eða skiptir um akrein.", H("REG-28"))
t(C6, "Hvenær á að nota hættuljós (blikkandi bæði stefnuljós)?", ["Til að vara aðra við hættu eða bilun", "Sem stefnumerki", "Við venjulegan akstur"],
  "Hættuljós vara aðra vegfarendur við hættu eða stöðvun.", H("REG-28"))
t(C6, "Hvað á að gera ef þoka verður skyndilega mikil?", ["Hægja á, nota ljós og auka fjarlægð", "Auka hraða til að komast út úr þokunni", "Slökkva ljósin"],
  "Ökuhraði skal miðast við aðstæður og sýn.", H("REG-11"))
t(C6, "Má nota aðalljós þegar mótandi bíll er nálægt?", ["Nei, víxla skal yfir á lág ljós svo ekki blindi", "Já, alltaf", "Já, ef vegurinn er breiður"],
  "Ekki má blinda mótandi umferð með aðalljósum.", H("REG-21"))
t(C6, "Hvað gildir um að gefa stefnumerki þegar skipt er um akrein?", ["Skylda er að merkja akreinaskipti", "Það er aðeins kurteisi", "Það er bannað"],
  "Ökumaður skal gefa stefnumerki við akreinaskipti.", H("REG-28"))
t(C6, "Hvað á að gera við merki 824 (stöðvunarskylda fram undan)?", ["Búast við stöðvunarskyldumerki og hægja á", "Aka áfram á fullum hraða", "Stöðva strax"],
  "824 er undirmerki sem varar við stöðvunarskyldu fram undan.", H("824"))
t(C6, "Hvernig á að nota ljós í jarðgöngum?", ["Kveikja skal ljós í jarðgöngum", "Ljós eru valfrjáls í göngum", "Slökkva ljós til að sjá betur"],
  "Ökuljós skulu vera tendruð, einnig í jarðgöngum.", H("REG-21"))

# =========================================================================
# C7 — Ökutækið og umhverfisþættir (12 texti)
# =========================================================================
t(C7, "Hvað er ABS-hemlakerfi?", ["Kerfi sem kemur í veg fyrir að hjól læsist við hemlun", "Kerfi sem eykur hraða", "Kerfi sem stýrir ljósum"],
  "ABS kemur í veg fyrir læsingu hjóla og hjálpar að halda stjórn á bílnum.", HAND)
t(C7, "Af hverju er mikilvægt að hafa réttan þrýsting í dekkjum?",
  ["Réttur þrýstingur eykur öryggi og minnkar slit og eyðslu", "Það hefur engin áhrif", "Það hækkar aðeins hraða"],
  "Dekkþrýstingur hefur áhrif á stöðvunarvegalengd, stöðugleika og eyðslu.", HAND)
t(C7, "Hvað gerir slitinn dekkjamynstur (drift) við akstur á blautum veginum?",
  ["Minnkar viðnám og eykur hættu á vatnsrennibraut", "Bætir grip", "Hefur engin áhrif"],
  "Drift skerðir frárennsli og grip á blautu yfirborði.", HAND)
t(C7, "Hvað þýðir að hafa ójafnan farangur eða of mikið í afturenda?",
  ["Aksturseiginleikar breytast og hemlun verður óstöðugri", "Bíllinn verður öruggari", "Eyðslan minnkar"],
  "Rétt dreifing farms hefur áhrif á stöðugleika og hemlun.", HAND)
t(C7, "Hvernig á að aka á hálku?", ["Hægja á, auka fjarlægð og hreyfa stýri og hemla mjúklega", "Halda sama hraða og á sumri", "Hemla hart ef eitthvað kemur upp á"],
  "Á hálku er grip minna; mjúkar hreyfingar og aukin fjarlægð eru nauðsynlegar.", H("REG-11"))
t(C7, "Hvað gerir nagladekk?", ["Bætir grip á ís og harðfenni", "Bætir grip á grasi", "Hefur engin áhrif"],
  "Nagladekk auka grip á ís og harðfenni.", HAND)
t(C7, "Hvað er mikilvægt að athuga áður en lagt er af stað?",
  ["Dekk, ljós, hemla og að speglar séu rétt stilltir", "Aðeins eldsneytismagn", "Aðeins hraðamælir"],
  "Reglubundið eftirlit með bílnum eykur öryggi.", HAND)
t(C7, "Hvað á að gera ef bíllinn byrjar að skriða eða hemlarnar verða veltur?",
  ["Stýra mjúklega og hemla stigvaxandi", "Hemla á harðasta mögulega", "Stökkva út úr bílnum"],
  "Mjúk hemlun og stýring hjálpa til að ná aftur gripi.", H("REG-11"))
t(C7, "Hvernig hefur veður áhrif á akstur?", ["Veður eins og rigning, þoka og vindur breytir gripi og sýn", "Veður hefur engin áhrif", "Aðeins snjór skiptir máli"],
  "Ökuhraði og aðgát skulu taka mið af veðri.", H("REG-11"))
t(C7, "Af hverju er mikilvægt að hafa bílinn í góðu ásigkomulagi fyrir ferðalag?",
  ["Bilanir auka hættu á slysum", "Það er aðeins fyrir útlit", "Það skiptir ekki máli"],
  "Ástand ökutækis er þáttur í öryggi.", HAND)
t(C7, "Hvað getur bilað útblásturskerfi valdið?", ["Hljóðmengun og mögulega skaðlegum lofttegundum inn í bílinn", "Bættum afköstum", "Engu"],
  "Bilað útblásturskerfi getur leitt hættuleg loftgöng inn í farþegarýmið.", HAND)
t(C7, "Hvers vegna er mikilvægt að stilla sætið og speglana rétt?", ["Það tryggir stjórn, sýn og öryggi við akstur", "Það er aðeins fyrir þægindi", "Það skiptir ekki máli"],
  "Rétt staða og speglar bæta yfirsýn og stjórn.", HAND)

# =========================================================================
# C8 — Ökuskírteini, réttindi og opinber umsýsla (12 texti)
# =========================================================================
t(C8, "Hver er lágmarksaldur til að fá ökuskírteini í flokki B?", ["17 ára", "16 ára", "18 ára"],
  "Ökuskírteini má veita þeim sem er fullra 17 ára og uppfyllir önnur skilyrði.", H("REG-17"))
t(C8, "Hvenær má hefja kennsluakstur?", ["Við 16 ára aldur", "Við 17 ára aldur", "Við 15 ára aldur"],
  "Kennsluakstur má ekki fara fram fyrr en nemandi hefur náð 16 ára aldri.", NAMS)
t(C8, "Hversu löngu fyrir 17 ára afmælisdag má taka bóklegt próf?", ["Allt að tveimur mánuðum", "Allt að viku", "Allt að hálfu ári"],
  "Bóklegt próf má taka allt að tveimur mánuðum fyrir 17 ára afmælisdag.", PROF)
t(C8, "Hversu löngu fyrir afmælisdag má taka verklegt próf?", ["Allt að tveimur vikum", "Allt að tveimur mánuðum", "Allt að degi"],
  "Verklegt próf má taka allt að tveimur vikum fyrir afmælisdag.", PROF)
t(C8, "Hvað þarf að liggja fyrir áður en panta má ökupróf?", ["Próftökuheimild sýslumanns", "Ekkert sérstakt", "Aðeins bíll"],
  "Próftökuheimild sýslumanns þarf að liggja fyrir hjá prófstjóra áður en panta má próf.", PROF)
t(C8, "Hvenær er ökuskírteini gefið út?", ["Í fyrsta lagi á 17 ára afmælisdegi", "Við 16 ára aldur", "Við 18 ára aldur"],
  "Ökuskírteini er í fyrsta lagi gefið út á 17 ára afmælisdegi.", PROF)
t(C8, "Hvaða skírteini gefur sýslumaður út þegar bæði próf eru staðin?",
  ["Bráðabirgðaskírteini", "Fullnaðarskírteini strax", "Námsheimild"],
  "Þegar bæði próf eru staðin er gefið út bráðabirgðaskírteini; fullnaðarskírteini kemur síðar.", PROF)
t(C8, "Hvenær má sækja um fullnaðarskírteini?",
  ["Eftir að hafa ekið á bráðabirgðaskírteini í eitt ár án punkta og farið í akstursmat", "Strax eftir prófið", "Eftir einn mánuð"],
  "Fullnaðarskírteini má sækja um eftir eitt ár án punkta og akstursmat hjá ökukennara.", PROF)
t(C8, "Hvar er sótt um námsheimild (ökuskírteini)?", ["Hjá sýslumanni í gegnum Ísland.is", "Hjá ökuskóla eingöngu", "Hjá lögreglu"],
  "Sótt er um námsheimild til sýslumanns í gegnum Ísland.is.", PROF)
t(C8, "Hvað gerist ef ekki er staðist í bóklegu prófi?", ["Heimilt er að endurtaka eftir að vika er liðin og sama gjald greitt", "Ekki má endurtaka", "Þarf að bíða í mánuð"],
  "Heimilt er að endurtaka prófið eftir að vika er liðin gegn sama gjaldi.", PROF)
t(C8, "Hversu margar réttar fullyrðingar af 50 þarf til að standast bóklegt próf?", ["45", "40", "50"],
  "Þarf 45 rétt af 50, þ.e. má hafa mest fimm villur.", PROF)
t(C8, "Hvað er punktakerfið?", ["Punktar eru skráðir á ökumann fyrir umferðarlagabrot og geta leitt til sviptingar", "Það er gjald fyrir próf", "Það er tegund tryggingar"],
  "Punktar safnast fyrir brot og geta leitt til sviptingar ökuleyfis.", PROF)

# =========================================================================
# C9 — Mannlegir þættir, almennt aksturslag og skyndihjálp (40 texti)
# =========================================================================
t(C9, "Hver eru áfengismörk í blóði fyrir akstur?", ["0,20‰", "0,50‰", "0,80‰"],
  "Ef vínandamagn í blóði nemur 0,20‰ er akstur óheimill.", H("REG-15"))
t(C9, "Hvað gerir áfengi við aksturshæfni?", ["Hægir á viðbrögðum og dregur úr dómgreind", "Bætir einbeitingu", "Hefur engin áhrif"],
  "Áfengi skerðir viðbragðstíma og dómgreind.", H("REG-15"))
t(C9, "Hvað gerir þreyta við akstur?", ["Hún dregur úr einbeitingu og hægir á viðbrögðum", "Hún bætir akstur", "Hún hefur engin áhrif"],
  "Þreyta eykur hættu á slysum.", H("REG-11"))
t(C9, "Hvað á að gera ef þreyta gerir vart við sig við akstur?", ["Stöðva á öruggum stað og hvíla sig", "Auka hraða", "Opna glugga og halda áfram"],
  "Hvíld er eina örugga ráðið gegn þreytu.", H("REG-11"))
t(C9, "Hvað er þriggja sekúndna reglan?", ["Að halda a.m.k. þriggja sekúndna fjarlægð að bílnum á undan", "Að halda einnar sekúndu fjarlægð", "Að halda svo stutt að ekki komist bíll á milli"],
  "Ökutæki á eftir öðru skal vera svo langt frá að ekki sé hætta á árekstri.", H("REG-26"))
t(C9, "Af hverju er mikilvægt að halda nægri fjarlægð?", ["Til að eiga tíma til að bregðast við og hemla", "Til að spara eldsneyti", "Það skiptir ekki máli"],
  "Næg fjarlægð gefur tíma til viðbragða.", H("REG-26"))
t(C9, "Hvernig á að bregðast við áreiti frá farþegum eða síma?", ["Forðast truflun og einbeita sér að akstrinum", "Sinna símanum ef stutt er", "Horfa á farþegann"],
  "Truflun við akstur eykur slysahættu.", H("REG-16"))
t(C9, "Má nota farsíma án handfrjáls búnaðar við akstur?", ["Nei, það er óheimilt", "Já, ef um stutt símtöl er að ræða", "Já, ef maður er á hraðbraut"],
  "Notkun farsíma án handfrjáls búnaðar er óheimil við akstur.", H("REG-16"))
t(C9, "Hvað er mikilvægt við akstur í rigningu?", ["Draga úr hraða og auka fjarlægð vegna minna grips", "Halda sama hraða", "Slökkva ljósin"],
  "Blautt yfirborð minnkar grip.", H("REG-11"))
t(C9, "Hvað gerir mikill hraði við sýn og viðbragðstíma ökumanns?", ["Minnkar sýn og styttir tímann sem er til að bregðast við", "Bætir sýn", "Hefur engin áhrif"],
  "Meiri hraði þýðir skemmri tími til viðbragða.", H("REG-11"))
t(C9, "Hvað á að gera ef annar vegfarandi ekur á hættulegan hátt?", ["Halda sér frá og forðast að egna sig", "Elta hann", "Flauta mikið"],
  "Forðast skal að svara árásargjarnri hegðun.", H("REG-11"))
t(C9, "Hvað einkennir góðan akstursstíl?", ["Fyrirhyggja, jöfnu hraði, tillitssemi og fylgni við reglur", "Hraði og framúrakstur", "Hávær tónlist"],
  "Góður akstursstíll byggist á öryggi og tillitssemi.", H("REG-11"))
t(C9, "Hvers vegna er mikilvægt að horfa langt fram á veginn?", ["Til að sjá hættur í tíma og geta brugðist við", "Til að fylgjast með bílum fyrir aftan", "Það skiptir ekki máli"],
  "Að horfa langt fram er hluti af fyrirhyggju í akstri.", H("REG-11"))
t(C9, "Hvað á að gera við komu að gatnamótum með skertri sýn?", ["Hægja á og athuga vandlega áður en ekið er inn", "Aka áfram á sama hraða", "Auka hraða"],
  "Ökuhraði skal miðast við aðstæður.", H("REG-11"))
t(C9, "Hvernig getur hávær tónlist haft áhrif á akstur?", ["Hún getur truflað einbeitingu og dregið úr viðbragði", "Hún bætir akstur", "Hún hefur engin áhrif"],
  "Truflun við akstur eykur slysahættu.", H("REG-11"))
t(C9, "Af hverju er mikilvægt að sofa nóg fyrir langa ferð?", ["Þreyta eykur hættu á slysum", "Svefn skiptir ekki máli", "Aðeins kaffi þarf"],
  "Þreyta er ein algengasta orsök alvarlegra slysa.", H("REG-11"))
t(C9, "Hvað á að gera ef maður verður syfjaður á ferðalagi?", ["Stöðva og hvíla sig; skipta um ökumann ef hægt er", "Halda áfram og berjast við svefn", "Auka hraða til að klára fyrr"],
  "Hvíld er eina örugga ráðið gegn þreytu.", H("REG-11"))
t(C9, "Hvað er hættulegt við að aka undir áhrifum lyfja?", ["Lyf geta valdið syfju og skertri viðbragðsgetu", "Lyf hafa engin áhrif", "Lyf bæta akstur"],
  "Lyf sem trufla aksturshæfni eru bönnuð líkt og áfengi.", H("REG-15"))
t(C9, "Hvað merkir það að vera tillitssamur í umferðinni?", ["Að sýna öðrum vegfarendum tillit og auðvelda þeim akstur", "Að aka hratt", "Að stoppa á miðri akrein"],
  "Tillitssemi er grundvallaratriði í öruggri umferð.", H("REG-11"))
t(C9, "Hvers vegna er mikilvægt að forðast skyndilegar hreyfingar í akstri?", ["Þær geta valdið slysum og ruglað aðra vegfarendur", "Þær spara tíma", "Þær bæta grip"],
  "Jafnar hreyfingar auka öryggi.", H("REG-11"))
t(C9, "Hvar á að aka á vegi?", ["Eins langt til hægri og unnt er með tilliti til annarrar umferðar", "Á miðri akrein", "Vinstra megin"],
  "Ökumaður skal vera með ökutæki sitt eins langt til hægri og unnt er.", H("REG-25"))
t(C9, "Hvað á að gera þegar ekið er fram úr reiðhjóli?", ["Halda a.m.k. 1,5 m hliðarbil", "Aka mjög nálægt", "Hraða svo hjólandi hræðist"],
  "Við framúrakstur á reiðhjóli skal halda a.m.k. 1,5 m hliðarbil.", H("REG-18"))
t(C9, "Hvenær er framúrakstur bannaður?", ["Rétt fyrir vegamót, á þeim og við gangbraut", "Aðeins á hraðbraut", "Aldrei bannaður"],
  "Eigi má aka fram úr rétt fyrir vegamótum, á þeim né við gangbraut.", H("REG-19"))
t(C9, "Hvað á að gera ef bíll á eftir vill aka fram úr?", ["Aka eins langt til hægri og auðvelda framúraksturinn", "Auka hraða svo hann komist ekki fram úr", "Halda á miðri akrein"],
  "Ökumaður skal aka eins langt til hægri og auðvelda framúrakstur.", H("REG-20"))
t(C9, "Hvernig á að aka fram úr ökutæki að jafnaði?", ["Vinstra megin (nema ef bíllinn beygir til vinstri)", "Hægra megin alltaf", "Á hvaða hlið sem er"],
  "Aka skal vinstra megin fram úr, nema ef ökutækið beygir til vinstri.", H("REG-18"))
t(C9, "Hvað á að gera við beygju?", ["Gefa stefnumerki, hægja á og athuga umferð", "Beygja hratt án merkja", "Stöðva í miðri akrein"],
  "Gefa skal stefnumerki og hægja á fyrir beygju.", H("REG-28"))
t(C9, "Hvers vegna á að hægja á fyrir beygju?", ["Til að halda stjórn og geta brugðist við", "Til að spara eldsneyti", "Það skiptir ekki máli"],
  "Lægri hraði í beygju eykur stöðugleika og öryggi.", H("REG-11"))
t(C9, "Hvað á að gera á einbreiðri brú?", ["Víkja fyrir umferð sem er þegar á brúnni", "Aka áfram hraðar", "Flauta og aka áfram"],
  "Víkja skal fyrir umferð sem er þegar á einbreiðri brúnni.", H("REG-11"))
t(C9, "Hvað merkir vistgata (540) með tilliti til aksturs?", ["Aka skal mjög hægt (að hámarki 15 km/klst.) og víkja fyrir gangandi", "Aka má á 50 km/klst.", "Akstur er bannaður"],
  "Um vistgötu ber að aka hægt og víkja fyrir gangandi.", H("REG-08"))
t(C9, "Hvernig á að haga akstri inni í hringtorgi?", ["Halda hægri akrein nema annað sé merkt og víkja fyrir umferð í torginu", "Aka hratt yfir", "Stöðva inni í torginu"],
  "Ökumaður skal veita umferð í hringtorginu forgang og velja akrein eftir útkeyrslu.", H("REG-03"))
t(C9, "Hvað á að gera þegar komið er að vegamótum með stop-merki?", ["Nema staðar algjörlega og veita forgang", "Hægja á aðeins", "Aka áfram"],
  "Stöðvunarskyldumerki krefst algjörrar stöðvunar.", H("204"))
t(C9, "Af hverju á að gefa stefnumerki í hringtorgi við útkeyrslu?", ["Svo aðrir vegfarendur viti hvert er farið", "Það er bannað", "Það er aðeins kurteisi"],
  "Stefnumerki gefur til kynna hvert er farið og eykur öryggi.", H("REG-28"))
t(C9, "Hvað á að gera fyrst á slysstað?", ["Tryggja eigið öryggi og annarra, t.d. með viðvörunarljósum og hættumerkjum", "Hlaupa strax að hinum bílnum", "Aka í burtu"],
  "Fyrsta skref er að tryggja öryggi svo ekki verði fleiri slys.", HAND)
t(C9, "Hvaða neyðarnúmer á að hringja á Íslandi?", ["112", "113", "110"],
  "Neyðarnúmerið á Íslandi er 112.", HAND)
t(C9, "Hvenær á að hringja á 112?", ["Þegar fólk er slasað eða hætta stafar af aðstæðum", "Alltaf þegar bíll bilar", "Aðeins vegna minniháttar áreksturs"],
  "112 á aðeins að hringja í raunverulegum neyðartilvikum.", HAND)
t(C9, "Hvað á að gera ef einhver er meðvitundarlaus en andar?", ["Setja viðkomandi í hliðarstöðu og fylgjast með öndun þar til hjálp kemur", "Gefa vatn", "Hrista hann"],
  "Meðvitundarlaus en andandi skal settur í hliðarstöðu.", HAND)
t(C9, "Hvað á að gera ef einhver andar ekki?", ["Hefja hjartapressur og kalla á hjálp", "Bíða rólegur", "Gefa vatn"],
  "Við öndunarstopp skal strax hefja hjartapressur og kalla á hjálp.", HAND)
t(C9, "Hvernig á að varða slysstað?", ["Með viðvörunarljósum og hættuþríhyrningi, helst áður en komið er að slysstaðnum", "Með því að standa á miðri akrein", "Engin vörðun er þörf"],
  "Vörðun kemur í veg fyrir fleiri slys.", HAND)
t(C9, "Hvað á að gera ef maður verður vitni að slysi og aðrir eru þegar að hjálpa?", ["Bjóða fram hjálp og fara eftir fyrirmælum", "Aka áfram", "Mynda atvikið í stað þess að hjálpa"],
  "Samvinna á slysstað skiptir máli; hlýða skal fyrirmælum.", HAND)
t(C9, "Hvers vegna er mikilvægt að kunna grundvallaratriði skyndihjálpar?", ["Til að geta bjargað mannslífum þar til fagleg hjálp kemur", "Það er aðeins fyrir lækna", "Það skiptir ekki máli"],
  "Fyrstu mínútur á slysstað geta ráðið úrliti.", HAND)

# =========================================================================
# Frágangur: auðkenni, stokkun valkosta, staðfesting og skrif
# =========================================================================
def finalize():
    for i, q in enumerate(Q):
        q['id'] = "Q%03d" % (i + 1)
        rng = random.Random("spurning-" + q['id'])
        correct = q['valkostir'][0]
        opts = q['valkostir'][:]
        rng.shuffle(opts)
        q['valkostir'] = opts
        q['rétturIndex'] = opts.index(correct)
        out = {'id': q['id'], 'flokkur': q['flokkur'], 'spurning': q['spurning'],
               'valkostir': q['valkostir'], 'rétturIndex': q['rétturIndex'],
               'skýring': q['skýring'], 'heimild': q['heimild']}
        if 'merkiId' in q:
            out['merkiId'] = q['merkiId']
        Q[i] = out


def validate():
    errs = []
    seen_text = {}
    ids = set()
    for q in Q:
        for k in ('id', 'flokkur', 'spurning', 'valkostir', 'rétturIndex', 'skýring', 'heimild'):
            if k not in q or q[k] in (None, '', []):
                errs.append("Tómur reitur %s í %s" % (k, q.get('id')))
        if q['id'] in ids:
            errs.append("Tvítekið id: %s" % q['id'])
        ids.add(q['id'])
        if not (3 <= len(q['valkostir']) <= 4):
            errs.append("Fjöldi valkosta ekki 3-4 í %s" % q['id'])
        if len(set(q['valkostir'])) != len(q['valkostir']):
            errs.append("Tvíteknir valkostir í %s" % q['id'])
        if not (0 <= q['rétturIndex'] < len(q['valkostir'])):
            errs.append("rétturIndex úr bili í %s" % q['id'])
        if 'merkiId' in q and q['merkiId'] not in BY:
            errs.append("merkiId %s finnst ekki í gagnagrunni (%s)" % (q['merkiId'], q['id']))
        key = q['spurning'].strip()
        if key in seen_text:
            errs.append("Tvítekin spurningartexti í %s og %s" % (seen_text[key], q['id']))
        seen_text[key] = q['id']
    return errs


finalize()
errs = validate()
n = len(Q)
n_mynd = sum(1 for q in Q if 'merkiId' in q)
from collections import Counter
cnt = Counter(q['flokkur'] for q in Q)
print("Fjöldi spurninga:", n)
print("Með merki-tilvísun:", n_mynd, "(%.1f%%)" % (100.0 * n_mynd / n))
for k, v in cnt.items():
    print("  %-45s %d (%.1f%%)" % (k, v, 100.0 * v / n))
if errs:
    print("VILLUR:")
    for e in errs:
        print(" -", e)
    raise SystemExit(1)

doc = {
    'skjal': 'Spurningabanki fyrir íslenskt ökupróf (B-réttindi) – æfingapróf',
    'utgafa': '1.0',
    'fjoldi': n,
    'fjoldiMedMynd': n_mynd,
    'flokkar': {k: cnt[k] for k in [C1, C2, C3, C4, C5, C6, C7, C8, C9]},
    'spurningar': Q,
}
with open('/opt/data/home/git/driving-db/questions.json', 'w', encoding='utf-8') as f:
    json.dump(doc, f, ensure_ascii=False, indent=2)
print("Skrifað: driving-db/questions.json")
