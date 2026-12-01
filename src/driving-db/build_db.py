# -*- coding: utf-8 -*-
"""Byggir gagnagrunn yfir íslensk umferðarmerki og umferðarreglur.
Heimildir: Reglugerð nr. 250/2024 um umferðarmerki og notkun þeirra (island.is)
og Umferðarlög nr. 77/2019 (althingi.is). Texti er endurskrifaður, ekki afritaður.
"""
import json, csv, os

R = ("Reglugerð nr. 250/2024 um umferðarmerki og notkun þeirra, {} "
     "(sótt á island.is/reglugerdir/nr/0250-2024)")
L = "Umferðarlög nr. 77/2019, {} (sótt á althingi.is/lagas/nuna/2019077.html)"

WARN_LOOK = ("Þríhyrningslaga skilti með rauðum ramma, gulum grunni og svörtu "
             "tákni sem sýnir hættuna.")

rows = []
def add(id, flokkur, heiti, lysing, merking, daemi, heimild):
    rows.append(dict(id=id, flokkur=flokkur, heiti=heiti, lysing=lysing,
                     merking=merking, daemi=daemi, heimild=heimild))

# ---------------------------------------------------------------------------
# 100 Viðvörunarmerki (7.-8. gr.)
# ---------------------------------------------------------------------------
W = "Viðvörunarmerki"
def w(id, heiti, taekn, merking, daemi):
    add(id, W, heiti, WARN_LOOK + " " + taekn, merking, daemi, R.format("8. gr."))

w("100.1", "Hættuleg beygja (til hægri)", "Svört beygjuör vísar til hægri.",
  "Fram undan er stök beygja sem er hættuleg vegna legu vegarins eða skertrar vegsýnar.",
  "Krappa beygja á fjallvegi þar sem ekki sést vel fram á veginn; draga úr hraða fyrir beygjuna.")
w("100.2", "Hættuleg beygja (til vinstri)", "Svört beygjuör vísar til vinstri.",
  "Sama og 100.1 en beygjan er til vinstri.", "Beygja út af þjóðvegi inn á hliðarveg til vinstri.")
w("102", "Hættulegar beygjur",  "Krókuð ör sýnir tvo eða fleiri hlykki í röð.",
  "Fram undan er vegarkafli með tveimur eða fleiri hættulegum beygjum í röð.",
  "Fjallvegur með mörgum krappum beygjum; aka hægt og sparlega.")
w("104", "Brött brekka", "Skilti með hallaprósentu (t.d. 8%).",
  "Fram undan er brött brekka; hallinn kemur fram í prósentum. Upp (104.1) eða niður (104.2).",
  "Niður bratta brekku; nota hægri gír og dreifingu.")
w("106", "Vegur mjókkar", "Tvær lóðréttar línur sem dragast saman.",
  "Vegur mjókkar verulega fram undan. 106.1 hið almenna, 106.2 frá hægri, 106.3 frá vinstri.",
  "Akbrautin verður aðeins ein breidd; gæta þarf hliðarbils við mótandi umferð.")
w("108.1", "Ósléttur vegur", "Öldótt tákn á gulum grunni.",
  "Fram undan er vegarkafli með miklum ójöfnum í yfirborði akbrautar.", "Óslétt slitlag; draga úr hraða.")
w("108.2", "Holur", "Tákn með holum í vegyfirborði.",
  "Fram undan er kafli þar sem holur hafa eða geta skyndilega myndast í bundnu slitlagi.",
  "Vegur sem bólgnaði í frostaköflum; hætta á skemmdum á hjólbörðum.")
w("109", "Hraðahindrun", "Bogi/hryggur á gulum grunni.",
  "Fram undan er hraðahindrun á akbraut.", "Akstur um hraðahindrun í hverfi; draga úr hraða.")
w("110", "Vegavinna", "Maður með skóflu.", "Fram undan eru framkvæmdir á eða við veg.",
  "Viðhaldsvinna á þjóðvegi; aka hægt fram hjá vinnusvæðinu.")
w("111", "Vegheflun", "Veghefill (grader).", "Fram undan er unnið að viðhaldi malarvegar með veghefli.",
  "Malarvegur í viðhaldi; hætta á lausu grjóti.")
w("112", "Steinkast", "Steinar stökkva frá hjóli.", "Fram undan er kafli þar sem hætta er á steinkasti.",
  "Nýlagður malarvegur; halda fjarlægð frá bíl á undan.")
w("114", "Grjóthrun og snjóflóð", "Klettur/grjót hrynur niður.",
  "Fram undan er hætta á grjóti á vegi, grjóthruni eða snjóflóði. Stefna tákns sýnir hrunátt.",
  "Við kletta utan þéttbýlis; gæta að grjóti á akbraut.")
w("115", "Skert sýn vegna veðurs", "Þokutákn.", 
  "Fram undan er kafli þar sem líkur á skertri vegsýn vegna veðurs, svo sem þoku, eru meiri en almennt. Aðallega notað sem breytilegt merki.",
  "Þétt þoka yfir heiði; lækka hraða og kveikja ljós.")
w("116.1", "Sleipur vegur", "Bíll með skriðfar.", 
  "Fram undan er kafli þar sem sérstök hætta er á að vegur sé mjög sleipur eða háll.",
  "Blautt eða kalt í veðri; auka fjarlægð og aka varlega.")
w("116.2", "Ísing á vegi", "Snjókorn/frost.", 
  "Fram undan er kafli þar sem hætta er á óvæntri ísingu á vegi.", "Vetraraðstæður; hætta á hálku í skugga.")
w("117.1", "Há slitlagsbrún", "Kantur slitlags.", "Há brún slitlags við vegöxl getur valdið skaða.",
  "Vegur þar sem slitlag er hærra en vegöxl; gæta þess að fara ekki út af.")
w("117.2", "Ótryggur vegkantur", "Brún sem gefur sig.", "Vegkantur ber ekki þung ökutæki.",
  "Mjúkur vegöxl utan þéttbýlis; forðast að aka út á kanti.")
w("120", "Bryggjusvæði", "Bátur/bryggja.", "Fram undan er bryggja, hafnarkantur eða ferjulægi.",
  "Akstur að ferjubryggju; hætta vegna gangandi og lausra bíla.")
w("122", "Jarðgöng", "Göngmunnur.", "Fram undan eru jarðgöng.", "Akstur inn í göng; kveikja ljós og vera á varðbergi.")
w("124", "Hættuleg vegamót", "Kross með þykkri línu.", 
  "Fram undan eru hættuleg vegamót þar sem umferð frá hægri hefur forgang.", 
  "Vegamót með skertri sýn; gæta hægri reglu.")
w("125", "Hættuleg vegamót þar sem umferð á vegi hefur forgang", "Kross/kvíslað tákn.",
  "Fram undan eru vegamót þar sem umferð á vegi sem merkið stendur við hefur forgang gagnvart hliðarvegum.",
  "Aðalvegur með hliðarvegum; aka áfram en fylgjast með hliðarvegum.")
w("126", "Hringtorg", "Þrír örvar í hring.", "Fram undan er hringtorg.",
  "Nálgast hringtorg; veita þeim sem eru í torginu forgang.")
w("132", "Umferðarljós", "Þrír punktar í ljósi.", "Fram undan eru umferðarljós.",
  "Akstur að ljósastýrðum gatnamótum; búast við stöðvun.")
w("140", "Gangbraut", "Fótgangandi á gönguleið.", "Fram undan er gangbraut.",
  "Göngubraut við skóla; veita gangandi forgang.")
w("141", "Gangandi vegfarendur", "Fótgangandi á ferð.", 
  "Fram undan má búast við umferð gangandi vegfarenda.", "Miðbær; margir gangandi yfir götuna.")
w("142", "Börn", "Tveir krakkar á ferð.", 
  "Fram undan má búast við börnum við veg; sérstök aðgát.", "Við leikskóla eða skóla; aka mjög varlega.")
w("144", "Hjólandi vegfarendur", "Hjól.", 
  "Fram undan má búast við mikilli umferð reiðhjóla og/eða léttra bifhjóla sem fara þvert yfir veg eða nota hluta akbrautar.",
  "Hjólastígur þverar veg; gæta hliðarbils.")
w("146", "Dýr", "Skissa af dýri.", 
  "Nauðsynleg sérstök aðgát vegna dýra á eða við veg. Sýnt er það dýr sem varað er við (hestar, hreindýr, fuglar, nautgripir, sauðfé, kanínur).",
  "Sauðfé á eða við veg á sumrin; draga úr hraða.")
w("148", "Tvístefnuakstur", "Tvær örvar í gagnstæðar áttir.", 
  "Umferð er í báðar áttir eftir vegi eða stíg.", "Eftir einstefnu eða aðrein; búast við mótandi umferð.")
w("149", "Umferðartafir", "Röð bíla.", "Fram undan má vænta tafa vegna umferðar.", "Ruslatími eða stórviðburður; búast við bið.")
w("150", "Lágflug", "Þota.", 
  "Fram undan er svæði þar sem loftfar sem hefur sig til flugs eða lendir kann að fljúga lágt yfir veg.",
  "Vegur nálægt flugvelli; gæta að hávaða og athygli.")
w("152", "Sviptivindur", "Vindpípa/bylgja.", 
  "Fram undan er svæði þar sem miklir sviptivindar eru tíðir. Táknið sýnir ríkjandi vindátt.",
  "Vegur yfir opið svæði þar sem vindhviður verða; halda stíft á stýri.")
w("153", "Slys", "Bílar í árekstri.", 
  "Fram undan hefur orðið slys. Notað eingöngu sem breytilegt merki.", "Við slysstað; draga úr hraða og sýna aðgát.")
w("154", "Vélavinna", "Vinnuvél.", 
  "Fram undan má búast við umferð tengdri atvinnustarfsemi á svæði sem ekki er lokað fyrir gangandi.",
  "Vinnusvæði í höfn eða á athafnasvæði.")
w("155", "Reiðmenn", "Hestur og knapi.", 
  "Fram undan má búast við umferð reiðmanna eða að reiðstígur þveri veg.", "Reiðstígur þverar þjóðveg.")
w("156", "Önnur hætta", "Upphrópunarmerki (!).", 
  "Önnur hætta sem nánar er tilgreind á undirmerki.", "Sérstök hætta á staðnum; lesið undirmerkið.")

# ---------------------------------------------------------------------------
# 200 Forgangsmerki (10.-11. gr.)
# ---------------------------------------------------------------------------
F = "Forgangsmerki"
add("202", F, "Biðskylda",
    "Öfugur þríhyrningur með rauðum ramma og hvítum grunni.",
    "Ökumanni ber að veita umferð á vegi sem ekið er inn á eða yfir forgang.",
    "Inn á aðalveg úr hliðarvegi; stöðva ef þarf og veita forgang.",
    R.format("11. gr."))
add("204", F, "Stöðvunarskylda",
    "Átthyrningur með rauðum grunni og hvítum texta (STOP).",
    "Ökumanni ber skilyrðislaust að nema staðar og veita umferð á vegi sem ekið er inn á eða yfir forgang.",
    "Hættuleg vegamót með skertri sýn; stöðva alveg áður en ekið er út.", R.format("11. gr."))
add("206", F, "Aðalbraut",
    "Tígull með hvítum ramma og gulum grunni.",
    "Umferð á vegi hefur forgang gagnvart umferð af hliðarvegum.",
    "Ekið eftir aðalvegi; halda áfram en fylgjast með hliðarvegum.", R.format("11. gr."))
add("208", F, "Aðalbraut endar",
    "Tígull með gulum grunni og svörtum ramma/rönd.",
    "Aðalbraut endar og umferð á vegi hefur ekki lengur sérstakan forgang gagnvart hliðarvegum.",
    "Aðalbrautinni lýkur; gæta hægri reglu áfram.", R.format("11. gr."))
add("212", F, "Skylt að veita umferð sem kemur á móti forgang",
    "Hringur með rauðum ramma, hvítum grunni og tveimur örvum (rauð/svört).",
    "Ökumanni er skylt að veita umferð sem kemur á móti forgang, t.d. við þrengingu.",
    "Einbreið brú; bíða meðan mótandi bíll kemur yfir.", R.format("11. gr."))
add("214", F, "Umferð á móti veitir forgang",
    "Blár ferningur með hvítum örvum.",
    "Umferð á móti veitir þér forgang.", "Einbreið þrenging þar sem þú hefur forgang fram hjá.", R.format("11. gr."))
add("216", F, "Fléttuakstur",
    "Blár ferningur með hvítu fléttutákni.",
    "Tvær samhliða akreinar renna saman í eina; eitt ökutæki fer í senn af hvorri akrein eftir því sem við verður komið.",
    "Akrein sameinast í vegavinnu; skiptast á að aka inn.", R.format("11. gr."))

# ---------------------------------------------------------------------------
# 300 Bannmerki (13.-14. gr.)
# ---------------------------------------------------------------------------
B = "Bannmerki"
def b(id, heiti, lysing, merking, daemi):
    add(id, B, heiti, lysing, merking, daemi, R.format("14. gr."))

b("302", "Innakstur bannaður", "Rauður hringur með hvítum láréttum röndum.",
  "Akstur allra ökutækja inn á veg er bannaður, þar með talin reiðhjól og létt bifhjól.",
  "Einstefnugata; óheimilt að aka inn gagnstætt.")
b("306.0", "Allur akstur bannaður", "Rauður hringur með hvítum röndum.",
  "Akstur allra ökutækja í báðar áttir er bannaður; gangandi má teyma reiðhjól.",
  "Gata lokuð báðum megin.")
b("306.1", "Akstur vélknúinna ökutækja bannaður", "Rauður hringur, hvítur grunnur, bíll í svörtu.",
  "Akstur vélknúinna ökutækja er bannaður.", "Stígur eingöngu fyrir gangandi og hjólandi.")
b("306.5", "Akstur vörubifreiða bannaður", "Rauður hringur með vörubíl.",
  "Akstur vörubifreiða er bannaður.", "Þung umferð hvergi leyfð í miðbæ.")
b("306.6", "Hjólreiðar bannaðar", "Rauður hringur með hjóli.",
  "Hjólreiðar eru bannaðar.", "Göngugata þar sem ekki má hjóla.")
b("306.7", "Umferð gangandi vegfarenda bönnuð", "Rauður hringur með fótgangandi.",
  "Umferð gangandi vegfarenda er bönnuð.", "Akbraut í jarðgöngum þar sem gangandi er vísað að öðrum stíg.")
b("308", "Akstur ökutækja með hættulegan farm bannaður", "Rauður hringur með 'sprengiefni'-tákni.",
  "Akstur ökutækja með hættulegan farm, svo sem sprengiefni eða eldsneyti, er bannaður. Nánari takmörkun getur komið fram á undirmerki (ADR-flokkar).",
  "Jarðgöng eða miðbær þar sem flutningur hættulegs farms er bannaður.")
b("312", "Takmörkuð breidd ökutækja", "Rauður hringur með tveimur lóðréttum örvum og tölustaf.",
  "Mesta leyfilega breidd ökutækja, með eða án farms, í metrum með einum aukastaf.",
  "Þröng göng eða brú; breidd þín má ekki fara yfir töluna.")
b("314", "Takmörkuð hæð ökutækja", "Rauður hringur með lóðréttri ör og tölustaf.",
  "Mesta leyfilega hæð ökutækja í metrum með einum aukastaf.", "Undirgöng eða brú; hæð þín má ekki fara yfir töluna.")
b("315", "Minnsta bil milli vélknúinna ökutækja", "Rauður hringur með tveimur bílum.",
  "Minnsta leyfilega bil milli vélknúinna ökutækja sem ferðast í sömu átt, í heilum metrum.",
  "Jarðgöng; halda tilskildu bili.")
b("316", "Takmörkuð lengd ökutækja", "Rauður hringur með láréttri ör og tölustaf.",
  "Mesta leyfilega lengd ökutækja, þ.m.t. samtengdra ökutækja, í heilum metrum.", "Þröng beygja; langir bílar komast ekki.")
b("318.1", "Takmörkuð heildarþyngd ökutækja", "Rauður hringur með tölustaf.",
  "Mesta leyfilega heildarþyngd ökutækja í heilum tonnum; gildir um hvert ökutæki samtengdra ökutækja.",
  "Gamall eða veikur vegur; þungir bílar bannaðir.")
b("320", "Takmarkaður ásþungi", "Rauður hringur með ás og tölustaf.",
  "Mesta leyfilega þunga á ás með fjórum hjólum.", "Brú þar sem ásþungi er takmarkaður.")
b("324", "Sérstök stöðvunarskylda", "Rauður hringur með texta neðst.",
  "Stöðva skal ökutæki við merkið eða stöðvunarlínu, annars staðar en við vegamót; ástæðan er letruð á neðri hluta merkisins.",
  "Tollstöð eða vegabréfaskoðun; stöðva ætíð.")
b("330", "Beygja bönnuð", "Rauður hringur með yfirstrikuðu beygjuör.",
  "Óheimilt er að beygja í þá átt sem tilgreind er, þar með talið að snúa ökutæki við.",
  "Vegamót þar sem ekki má beygja til vinstri.")
b("332", "U-beygja bönnuð", "Rauður hringur með yfirstrikuðu U-öri.",
  "Óheimilt er að snúa ökutæki við á vegamótum eða við sambærilegar aðstæður.", "Gata þar sem ekki má snúa við.")
b("334", "Framúrakstur bannaður", "Rauður hringur með tveimur bílum, sá vinstri rauður.",
  "Óheimilt er að aka fram úr vélknúnum ökutækjum öðrum en tvíhjóla.",
  "Kafli með skertri vegsýn; bíða með framúrakstur.")
b("335", "Framúrakstur vörubifreiða bannaður", "Rauður hringur með vörubíl og bíl.",
  "Vörubifreiðum yfir 3.500 kg leyfðri heildarþyngd er óheimilt að aka fram úr vélknúnum ökutækjum öðrum en tvíhjóla.",
  "Hæð eða brött brekka þar sem vörubílar mega ekki fram úr.")
b("336", "Bann við framúrakstri afnumið", "Hringur með gráum bílum slökktum.",
  "Bann við framúrakstri er afnumið.", "Eftir bannkafla; heimilt að aka fram úr að nýju.")
b("362", "Sérstök takmörkun hámarkshraða", "Rauður hringur með tölustaf í miðju.",
  "Hæsti leyfilegi hraði ökutækis, hámarkshraði, í kílómetrum á klukkustund.",
  "Hraðaskilti 50 km/klst inni í hverfi; aka ekki hraðar.")
b("364", "Sérstök takmörkun hámarkshraða afnumin", "Hringur, svört skástrik.",
  "Sérstök takmörkun hámarkshraða er afnumin; almenn takmörkun svæðisins gildir.",
  "Lækkun hraða lokið; almennt hraðamark tekur við.")
b("370", "Bannað að stöðva ökutæki", "Blár hringur með rauðum ramma og tveimur skálínum.",
  "Bannað er að stöðva ökutæki þeim megin vegar sem merkið stendur, frá merkinu að næstu vegamótum, nema stöðvun sé nauðsynleg vegna annarrar umferðar.",
  "Við biðstöð eða á þröngum kafla; ekki má stöðva.")
b("372", "Bannað að leggja ökutæki", "Blár hringur með rauðum ramma og einni skálínu.",
  "Bannað er að leggja ökutæki þeim megin vegar sem merkið stendur, frá merkinu að næstu vegamótum.",
  "Gata í miðbæ; ekki má leggja í stæði.")
b("380", "Afnám banna", "Hvítur hringur með svartri skálínu.",
  "Afnemur bönn sem hafa verið sett, svo sem framúrakstursbann og lækkun hámarkshraða; afnemur ekki bann við stöðvun eða lagningu.",
  "Notað á framkvæmdasvæðum og við tímabundnar merkingar.")

# ---------------------------------------------------------------------------
# 400 Boðmerki (16.-17. gr.)
# ---------------------------------------------------------------------------
Bo = "Boðmerki"
def bo(id, heiti, lysing, merking, daemi):
    add(id, Bo, heiti, lysing, merking, daemi, R.format("17. gr."))

bo("402", "Akstursstefnumerki", "Blár hringur með hvítri/hvítum örvum.",
   "Ökumanni er skylt að aka í ákveðna akstursstefnu; aka í þá átt sem örin vísar.",
   "Vegamót þar sem einungis má beygja til hægri.")
bo("404", "Akbrautarmerki", "Blár hringur með tveimur skásettum hlutum.",
   "Ökumanni ber að aka á þeirri akbraut eða þeim hluta akbrautar sem merkið vísar á.",
   "Vegur greinist; halda til þeirrar hliðar sem merkið sýnir.")
bo("405", "Akbrautarmerki (báðum megin)", "Blár hringur með ör niður sitt hvoru megin.",
   "Ber að aka öðru hvorum megin við merkið þar sem vegur greinist í tvennt en kemur aftur saman.",
   "Eyja eða skilti í miðju; aka annarri hvorri hlið.")
bo("406", "Hringtorg", "Blár hringur með þremur hvítum örvum.",
   "Ekið er inn á hringtorg; örvarnar sýna akstursstefnu í torginu.", "Innkeyrsla í hringtorg.")
bo("410", "Hjólastígur", "Blár hringur með hjóli.",
   "Stígur er eingöngu ætlaður umferð reiðhjóla og léttra bifhjóla í flokki I.", "Sérstígur hjólandi.")
bo("412", "Göngustígur", "Blár hringur með fótgangandi.",
   "Stígur er aðallega ætlaður umferð gangandi vegfarenda.", "Göngustígur meðfram vatni.")
bo("414", "Reiðstígur", "Blár hringur með hesti og knapa.",
   "Stígur er sérstaklega ætlaður fyrir umferð reiðmanna á hestum.", "Reiðstígur í útjaðri borgar.")
bo("416", "Sameiginlegur stígur", "Blár hringur með tveimur tegundum táknmynda.",
   "Stígur er eingöngu ætlaður þeirri umferð sem merkið sýnir; vegfarendur skulu sýna hver öðrum gagnkvæma tillitssemi.",
   "Gangandi og hjólandi deila stíg.")
bo("418", "Aðgreindir stígar", "Blár hringur með tveimur röðum tákna.",
   "Tveir samhliða stígar aðgreindir með merkingu, hæðarmun eða eyju; staðsetning tákna sýnir hvor stígur er ætlaður hvorri tegund umferðar.",
   "Hjólastígur öðrum megin, göngustígur hinum.")
bo("455", "Lágmarkshraði", "Blár hringur með tölustaf.", 
   "Lágmarkshraði á viðkomandi akrein í kílómetrum á klukkustund; notað á akreinamerki.",
   "Hraðbraut þar sem hægfara umferð er óheimil á akrein.")

# ---------------------------------------------------------------------------
# 500 Sérreglumerki (18.-19. gr.)
# ---------------------------------------------------------------------------
S = "Sérreglumerki"
def s(id, heiti, lysing, merking, daemi):
    add(id, S, heiti, lysing, merking, daemi, R.format("19. gr."))

s("500", "Akreinamerki", "Blár ferhyrningur með hvítum örvum sem sýna akreinar.",
  "Sýna akreinar og heimila notkun þeirra, þ.m.t. í hvaða átt má aka, hvar akrein sameinast og hvar akreinar skiljast. Óheimilt er að nota akrein í aðra stefnu en gefin er til kynna.",
  "Vegamót með mörgum akreinum; veldu réttu akreinina í tíma.")
s("508", "Rein hópbifreiða í almenningsakstri", "Blár ferhyrningur með 'BUS'.",
  "Akrein er einungis ætluð hópbifreiðum í almenningsakstri.", "Strætisvagnarein í miðbæ.")
s("512", "Biðstöð hópbifreiða í almenningsakstri", "Blár ferhyrningur með strætótákni.",
  "Biðstöð sem eingöngu er ætluð hópbifreiðum í almenningsakstri.", "Strætisvagnastopp.")
s("514", "Biðstæði leigubifreiða", "Blár ferhyrningur með 'TAXI'.",
  "Biðstæði ætlað leigubifreiðum.", "Leigubílastopp við flugstöð.")
s("516", "Gangbraut", "Blár ferningur með fótgangandi á gönguleið.",
  "Gangbraut ætluð gangandi vegfarendum til að komast yfir akbraut. Ávallt skal nota hana ásamt yfirborðsmerkingu 1024.",
  "Gangbraut yfir akbraut.")
s("521", "Hjólarein", "Blár ferhyrningur með hjóli.",
  "Akrein eingöngu ætluð reiðhjólum og léttum bifhjólum í flokki I.", "Hjólarein meðfram götu.")
s("526", "Einstefna", "Blár ferhyrningur með hvítri ör.",
  "Einstefnuakstur á vegi í þá átt sem örin vísar.", "Einstefnugata í miðbæ.")
s("540", "Vistgata", "Blár ferhyrningur með húsi og barni.",
  "Ekið er inn á svæði þar sem ákvæði umferðarlaga um vistgötu gilda; aka hægt (að hámarki 15 km/klst.) og víkja fyrir gangandi.",
  "Íbúðahverfi þar sem börn leika sér.")
s("544", "Þéttbýli", "Blár ferningur með nafni staðar.",
  "Ekið er inn á svæði þar sem ákvæði umferðarlaga um þéttbýli gilda; almennur hámarkshraði er 50 km/klst.",
  "Innkeyrsla í bæ eða þorp.")
s("548", "Göngugata", "Blár ferhyrningur með gangandi fólki.",
  "Ekið er inn á svæði þar sem ákvæði umferðarlaga um göngugötu gilda; umferð vélknúinna ökutækja er almennt óheimil og hámarkshraði 10 km/klst. þar sem hún er heimil.",
  "Aðalverslunargata lokuð bílum.")
s("552.1", "Bifreiðastæði", "Blár ferhyrningur með 'P'.",
  "Bifreiðastæði; heimilt að leggja nema annað sé tekið fram.", "Almennt bílastæði við verslun.")
s("554", "Bifreiðastæði fyrir hreyfihamlaða", "Blár ferningur með hjólastóli.",
  "Stæði eingöngu ætlað handhöfum stæðiskorts fyrir hreyfihamlaða.", "Bílastæði við inngang; aðeins með kort.")
s("555", "Neyðarútskot", "Blár ferningur með 'SOS' eða bráðatákni.",
  "Útskot á vegi eða í jarðgöngum eingöngu ætlað neyðarnotkun.", "Bíll sem bilar í göngum; nota neyðarútskot.")
s("562", "Mörk svæðis með sérstaka takmörkun hámarkshraða", "Blár ferningur með tölustaf.",
  "Ekið er inn á svæði þar sem sérstök takmörkun hámarkshraða gildir.", "Hverfi með 30 km/klst. hámarkshraða.")

# ---------------------------------------------------------------------------
# 600 Upplýsingamerki (20.-21. gr.)
# ---------------------------------------------------------------------------
U = "Upplýsingamerki"
def u(id, heiti, lysing, merking, daemi):
    add(id, U, heiti, lysing, merking, daemi, R.format("21. gr."))

u("650", "Upplýsingatafla", "Blá tafla með texta eða myndum.",
  "Tafla með stuttum texta eða myndum veitir mikilvægar upplýsingar sem ekki er hægt að gefa með öðrum merkjum.",
  "Upplýsingar um þjónustu, vegakerfi eða fjarlægðir á svæðinu.")
u("652.7", "Botngata", "Blár ferningur með 'T'.",
  "Vegur er lokaður á öðrum enda og liggur ekki í gegn.", "Húsgata sem endar; engin leið í gegn.")
u("655.61", "Löggæslumyndavél", "Myndavéltákn.",
  "Fyrir framan er sjálfvirk hraðamyndavél sem getur myndað umferðarlagabrot.", "Hraðamyndavél við þjóðveg.")
u("655.62", "Meðalhraðaeftirlit", "Myndavélatákn á kafla.",
  "Kafli þar sem sjálfvirkar myndavélar mæla meðalhraða ökutækis.", "Löng jarðgöng með meðalhraðaeftirliti.")
u("656", "Hámarkshraðaupplýsingar", "Blá tafla með tölustöfum.", 
  "Upplýsingar um almenn lögboðin hraðamörk við mismunandi aðstæður.", "Upplýsingatafla við landamæri.")
u("658", "Leiðbeinandi leið fyrir tegund umferðar", "Blár ferningur með tákni.",
  "Leiðbeinandi leið fyrir þá tegund umferðar sem sýnd er; önnur umferð er heimil nema hún sé sérstaklega bönnuð.",
  "Leiðbeinandi leið fyrir vörubíla um bæ.")
u("659", "Rafræn gjaldtaka", "Blár ferningur með gjaldtökutákni.",
  "Ekið er inn á veg eða svæði þar sem gjald er innheimt rafrænt.", "Gjaldskyld göng eða brú.")
u("660", "Neyðarútgangur", "Grænn ferningur með útgangi.",
  "Neyðarútgangur, eða stefna og fjarlægð að honum, í jarðgöngum.", "Hvernig komast út úr göngum í neyð.")
u("662", "Vatnsverndarsvæði", "Blár ferningur með vatnstákni.",
  "Ekið er inn á vatnsverndarsvæði þar sem ökutæki með vatnsspillandi farm skulu sýna sérstaka varúð.",
  "Við vatnsból borgar.")

# ---------------------------------------------------------------------------
# 700 Vegvísar og þjónustumerki (22.-25. gr.)
# ---------------------------------------------------------------------------
V = "Vegvísar og þjónustumerki"
def v(id, heiti, lysing, merking, daemi):
    add(id, V, heiti, lysing, merking, daemi, R.format("23.-25. gr."))

v("701", "Töfluleiðamerki", "Stór ferhyrnd tafla með valmöguleikum.",
  "Sýnir val á leiðum við vegamót sem er fram undan, áður en komið er að þeim.", "Yfirlit yfir akreinar og áfangastaði fyrir stórvegamót.")
v("711", "Töfluvegvísir", "Gul tafla með ör og staðarheitum.",
  "Vísar á áfangastaði í hverja akstursátt og stendur við eða við vegamót.", "Vegvísir með fjarlægðum að bæ.")
v("713", "Vegvísir", "Gul örtafla með staðarheiti.",
  "Vísar á áfangastað í þá átt sem sýnd er og stendur við vegamót.", "Ör inn á hliðarveg með nafni bæjar.")
v("714", "Staðarvísir", "Gul tafla með nafni staðar.",
  "Vísar á tiltekinn stað, svo sem bóndabæ, og stendur við vegamót.", "Vísir að einstökum bæ.")
v("723", "Vegnúmer og tákn", "Tákn með vegnúmeri.",
  "Vegnúmer og táknmyndir, aðallega notað á vegvísum og upplýsingaskiltum.", "Vegnúmer 1 á hringvegi.")
v("725", "Fjarlægðartafla", "Gul tafla með staðarheitum og km.",
  "Fjarlægðir að áfangastöðum.", "Fjarlægð í næstu bæi.")
v("727", "Sveitarfélagsmerki", "Blá tafla með nafni og merki sveitarfélags.",
  "Yfirferð yfir stjórnsýslumörk; taflan sýnir nafn og merki sveitarfélagsins.", "Inn í nýtt sveitarfélag.")
v("728", "Staðartafla", "Tafla með nafni svæðis.",
  "Áhugaverður staður eða mörk svæðis, svo sem friðlands eða þjóðgarðs.", "Mörk þjóðgarðs.")
v("729.2", "Staðarmerki", "Tafla með staðarheiti.", "Nafn staðar eða staðarheitis.", "Bærinn nálgast.")
v("760", "Þjónustumerki neyðarþjónustu", "Hvítur ferningur með bláum ramma og tákni.",
  "Vísar á neyðarþjónustu: 760.1 skyndihjálp, 760.2 heilsugæslu, 760.3 apótek, 760.4 lögreglu, 760.5 neyðarsíma, 760.6 slökkvitæki, 760.7 neyðarskýli.",
  "Tákn sýnir að apótek sé á næstu götu.")
v("762", "Þjónustumerki umferðar og samgangna", "Hvítur ferningur með tákni.",
  "Vísar á þjónustu tengda samgöngum: miðbæ, útvarp, verkstæði, bensínstöð, hleðslustöð, flugvöll, ferju, höfn, iðnaðarsvæði o.fl.",
  "Tákn sýnir bensínstöð fram undan.")

# ---------------------------------------------------------------------------
# 800 Undirmerki (26.-27. gr.)
# ---------------------------------------------------------------------------
Un = "Undirmerki"
def un(id, heiti, lysing, merking, daemi):
    add(id, Un, heiti, lysing, merking, daemi, R.format("27. gr."))

un("802", "Fjarlægð", "Hvítur ferhyrningur með tölustaf.", 
   "Sýnir hversu langt er að þeim stað sem aðalmerkið á við.", "Skilti 202 með '300 m'.")
un("804", "Lengd gildissvæðis", "Hvítur ferhyrningur.", 
   "Sýnir hversu langt gildissvæði aðalmerkis nær.", "Bannmerki með '2 km'.")
un("806", "Gildistími", "Hvítur ferhyrningur með klukku/dögum.", 
   "Sýnir á hvaða tíma eða dögum aðalmerkið gildir.", "Bílastæðabann á vissum tímum.")
un("807", "Táknmynd tegundar umferðar", "Ferhyrningur með tákni tegundar.",
   "Táknmynd sem sýnir til hvaða tegundar umferðar aðalmerkið á við (t.d. fólksbifreið, vörubifreið, reiðhjól, gangandi).",
   "Merki sem á við vörubifreiðar yfir vissri þyngd.")
un("808", "Texti", "Hvítur ferhyrningur með texta.", 
   "Skilgreinir gildissvið, undanþágu eða skýringu á aðalmerki.", "Undirmerki með skýringartexta.")
un("812", "Leiðbeinandi hámarkshraði", "Hvítur ferhyrningur með tölustaf.",
   "Ráðlagður hámarkshraði á þeim kafla sem merkið á við.", "Ráðlögð 60 km/klst. á kaflanum.")
un("824", "Stöðvunarskylda fram undan", "Hvítur ferhyrningur með 'STOP'.",
   "Notað með merki 202 til að vara við stöðvunarskyldu (merki 204) fram undan.", "Við undirbúning vegamóta með stöðvunarskyldu.")
un("844.2", "Illfær vegur (4WD)", "Hvítur ferhyrningur með jeppa.",
   "Leið sem fólksbílar komast ekki um en hærri fjórhjóladrifnir bílar.", "Fjallvegur fyrir jeppa.")
un("848.3", "Snjór á vegi", "Hvítur ferhyrningur með snjótákni.",
   "Leið þar sem vænta má ófærðar og er mögulega einungis fær stærri eða sérútbúnum jeppum.", "Hálendi á vetri.")
un("854.2", "Einbreið brú", "Hvítur ferhyrningur með brú.",
   "Fram undan er einbreið brú.", "Bíða þarf meðan mótandi bíll kemur yfir brúna.")

# ---------------------------------------------------------------------------
# 900 Önnur merki (28.-29. gr.)
# ---------------------------------------------------------------------------
A = "Önnur merki"
def a(id, heiti, lysing, merking, daemi):
    add(id, A, heiti, lysing, merking, daemi, R.format("29. gr."))

a("902", "Þverslá", "Slá með svörtum og gulum skástrikum við vegarbrún.",
  "Gefur til kynna enda vegar sem kann að vera óljós. Skástrikin mynda örvar sem sýna akstursstefnu.", "Vegur endar við girðingu.")
a("906", "Gátskjöldur", "Skjöldur með skástrikum sem vísa niður.",
  "Gátskjöldur (gate board) vekur athygli á þrengingu akbrautar.", "Skjöldur við vegþrengingu.")
a("908", "Hindrunarslá", "Rauð/hvít slá.", "Hindrun sem sýnir að vegur sé lokaður umferð.", "Vegloka vegna framkvæmda.")
a("913", "Gátstaur", "Staurar sitt hvoru megin akbrautar.", "Staurar sem merkja hraðahindrun.", "Hraðahindrun í hverfi.")
a("920", "Vegstika", "Staur með endurskini.", 
  "Stikur sem merkja vegkant og auka sýnileika (920.1 vegur, 920.2 göng, 920.3 snjóstika).", "Endurskini á vegkanti í myrkri.")

# ---------------------------------------------------------------------------
# 1000 Yfirborðsmerkingar (35.-40. gr.)
# ---------------------------------------------------------------------------
Y = "Yfirborðsmerkingar"
def y(id, heiti, lysing, merking, daemi):
    add(id, Y, heiti, lysing, merking, daemi, R.format("36.-40. gr."))

y("1000", "Brotin lína", "Brotin mið- eða deililína, stuttar línur og löng bil (1:3), hvít.",
  "Skilur á milli akreina og merkir að aka megi yfir hana enda sé gætt varúðar.", "Á mjóum vegi þar sem framúrakstur er heimill að gættri varúð.")
y("1002", "Hálfbrotin lína (varúðarlína)", "Hálfbrotin lína, langar línur og stutt bil (3:1).",
  "Skilur á milli akreina og merkir að sýn fram á við sé of stutt fyrir hefðbundinn framúrakstur eða að aðrar hættur geri það að verkum að varhugavert sé að aka yfir hana.",
  "Nálgast vegamót eða beygju; ekki aka yfir nema í fyllstu varúð.")
y("1004", "Óbrotin lína", "Óbrotin mið- eða deililína, hvít.",
  "Skilur á milli akreina og merkir að óheimilt og hættulegt sé að aka yfir hana (frávik: 25. gr. umferðarlaga).",
  "Beygja eða blindhæð; bannað að aka yfir miðlínu til framúraksturs.")
y("1006", "Tvöföld miðlína", "Tvær línur samhliða (brotnar/óbrotnar í ýmsum samsetningum).",
  "Tvöfaldar miðlínur skilja á milli akreina; gilda sömu reglur um hvora línu og einstakar línur (brotin/óbrotin).",
  "Fjögurra akreina vegur með tvöfaldri miðlínu.")
y("1010", "Stýrilína", "Lína með jöfnum línum og bilum (1:1), hvít.",
  "Afmarkar akstursleið umferðar sem beygir á vegamótum eða þar sem önnur sérstök ástæða þykir til.", "Leiðbeinandi lína í gegnum flókin vegamót.")
y("1012.1", "Brotin kantlína", "Brotin lína við brún akbrautar, hvít.",
  "Markar brún akbrautar á mjóum vegi sem ekki er markaður með miðlínu eða þar sem ekki er brýn þörf á óbrotinni kantlínu.",
  "Vegur með bundnu slitlagi undir 5,5 m breidd.")
y("1012.2", "Óbrotin kantlína", "Óbrotin lína við brún akbrautar, hvít.",
  "Markar þann hluta akbrautar sem ætlaður er ökutækjum; óheimilt er að aka yfir hana nema brýna nauðsyn beri til enda sé gætt fyllstu varúðar.",
  "Vegur með vegöxl; halda bílnum innan línunnar.")
y("1013.1", "Gul brotin kantlína", "Gul brotin lína við brún akbrautar.",
  "Merkir að þar sé óheimilt að leggja ökutæki. Heimilt er að aka yfir gula brotna kantlínu enda sé gætt fyllstu varúðar.",
  "Til að afmarka lagningarbann með merki 372.")
y("1013.2", "Gul óbrotin kantlína", "Gul óbrotin lína við brún akbrautar.",
  "Merkir að þar sé óheimilt að stöðva eða leggja ökutæki. Óheimilt er að aka yfir hana nema nauðsyn beri til enda sé gætt fyllstu varúðar.",
  "Til að afmarka stöðvunarbann með merki 370.")
y("1014", "Bannsvæði", "Svæði afmarkað með óbrotnum línum og skálínum (45°), hvít.",
  "Svæði á vegi þar sem öll umferð ökutækja er bönnuð.", "Aðdragandi hindrunar eða beygjureinar; ekki aka inn á svæðið.")
y("1020", "Stöðvunarlína", "Óbrotin lína þvert á akbraut, 300–600 mm breið.",
  "Merkir að skylt er að stöðva áður en komið er að línunni, enda sé það gefið til kynna með merki 204 eða umferðarljósum.",
  "Við ljósastýrð vegamót; stöðva við línuna á rauðu/gulu.")
y("1021", "Hjólabox", "Svæði framan við stöðvunarlínu með hjólatákni.",
  "Hjólreiðamenn geta tekið sér stöðu á rauðu ljósi svo þeir séu betur sýnilegir annarri umferð.", "Ljósastýrð vegamót með hjólarein.")
y("1022", "Biðskyldumerking", "Röð þríhyrninga þvert á akbraut.",
  "Merkir að ökumanni beri að veita öðrum vegfarendum forgang; notuð með merki 202.", "Við biðskyldu á malarvegi eða bundnu slitlagi.")
y("1024", "Gangbrautarmerking", "Samhliða rendur (zebra) eða tvær óbrotnar línur, hvítar.",
  "Merkir að gangandi vegfarandi hefur forgang yfir akbraut nema annað sé gefið til kynna með umferðarljósum.", "Gangbraut við skóla eða verslun.")
y("1026", "Hjólaþverun", "Tvær brotnar línur þvert yfir akbraut.",
  "Merking yfir akbraut í framhaldi af hjólarein eða hjólastíg þar sem umferð er stýrt með umferðarljósum eða forgangsmerkjum.",
  "Hjólastígur þverar götuna við ljós.")
y("1027.1", "Hraðahindrun (merking)", "Tvær raðir brotinna lína eða þríhyrningar (1027.11/1027.12).",
  "Merking sem sýnir hraðahindrun á akbraut.", "Merking yfir hraðahindrun í hverfi.")
y("1027.2", "Hvinrönd", "Upphleyptar þverrendur (4–6 mm) á akbraut.",
  "Hljóðframkallandi merking sem veitir vegfaranda viðvörun, t.d. um lækkun hámarkshraða.", "Við aðkomu að þéttbýli eða þar sem malbik endar.")
y("1034.1", "Stefnuör", "Hvít ör á akrein.",
  "Gefur til kynna að akreinina eigi að nota til aksturs í þá átt sem örin vísar; skásett píla merkir að akrein endar.",
  "Fyrir framan vegamót með mörgum akreinum.")
y("1034.2", "Akreinaör", "Hvít ör á ská á akrein.",
  "Akreinaör sem vísar til hliðar gefur til kynna að viðkomandi akrein endar.", "Akrein sameinast annarri.")
y("1035", "Hjólavísir", "Hjólatákn á vegi.",
  "Gefur til kynna hjólaleið þar sem ekki eru sérstakir innviðir fyrir umferð hjólandi vegfarenda.", "Hjólaleið merkt á rólegri götum.")
y("1054", "Áletrun fyrir hámarkshraða", "Tölustafur letraður á akbraut.",
  "Áletrun sem sýnir hámarkshraða á vegyfirborði til að vekja athygli á hraðamarki.", "„50“ málað á veginn við aðkomu að hverfi.")

# ---------------------------------------------------------------------------
# Umferðarreglur
# ---------------------------------------------------------------------------
G = "Umferðarreglur"
def g(id, heiti, lysing, merking, daemi, heimild):
    add(id, G, heiti, lysing, merking, daemi, heimild)

g("REG-01", "Hægri regla", "Almenn forgangsregla á vegamótum margra vega.",
  "Þar sem vegir skerast skal sá sem hefur hinn sér á hægri hönd veita honum forgang, nema annað leiði af sérreglum (t.d. umferðarljósum eða merkjum).",
  "Tveir bílar koma samtímis að jafnréttháum gatnamótum; sá vinstri veitir hinum forgang.", L.format("4. mgr. 26. gr."))
g("REG-02", "Vinstri beygja á vegamótum", "Gagnstæðum bílum sem báðir beygja til vinstri.",
  "Tveir ökumenn sem koma úr gagnstæðum áttum og ætla báðir að beygja til vinstri skulu aka vinstra megin hvor fram hjá öðrum þegar þeir mætast, ef það er unnt án hættu eða óþæginda.",
  "Mætast á gatnamótum og báðir beygja til vinstri samtímis.", L.format("3. mgr. 19. gr."))
g("REG-03", "Hringtorg – forgangur", "Umferð í hringtorgi hefur forgang.",
  "Ökumaður sem ekur að hringtorgi skal veita þeim sem eru í torginu forgang. Í hringtorgi með tveimur akreinum skal velja hægri akrein (ytri hring) ætli maður að aka út á fyrstu gatnamótum; sá á ytri hring veitir þeim á innri hring forgang út úr torginu.",
  "Innkeyrsla í hringtorg; veitt forgang fyrir bílum sem þegar eru í torginu.", L.format("6. mgr. 19. gr."))
g("REG-04", "Hraðamörk í þéttbýli – 50 km/klst.", "Almenn hraðatakmörkun.",
  "Í þéttbýli má hámarksökuhraði ekki vera meiri en 50 km/klst., nema sérstakar ástæður mæli með hærri hraða og umferðarmerki gefi það til kynna.",
  "Akstur um íbúðahverfi þar sem ekkert sérstakt hraðaskilti er.", L.format("2. mgr. 37. gr."))
g("REG-05", "Hraðamörk utan þéttbýlis á malarvegi – 80 km/klst.", "Almenn hraðatakmörkun.",
  "Utan þéttbýlis má hámarksökuhraði ekki vera meiri en 80 km/klst. á vegum með malarslitlagi, nema merki gefi annað til kynna.",
  "Malarvegur á landsbyggðinni.", L.format("3. mgr. 37. gr."))
g("REG-06", "Hraðamörk utan þéttbýlis á bundnu slitlagi – 90 km/klst.", "Almenn hraðatakmörkun.",
  "Utan þéttbýlis má hámarksökuhraði ekki vera meiri en 90 km/klst. á vegum með bundnu slitlagi, nema merki gefi annað til kynna.",
  "Malbikaður þjóðvegur utan bæjar.", L.format("3. mgr. 37. gr."))
g("REG-07", "Hraðamörk – allt að 110 km/klst.", "Hærri hraðamörk á aðgreindum vegum.",
  "Ákveða má hærri hraðamörk, þó ekki hærri en 110 km/klst., ef akstursstefnur eru aðgreindar og aðstæður leyfa.",
  "Aðgreindur hraðvegur með 110 km/klst. merki.", L.format("4. mgr. 37. gr."))
g("REG-08", "Vistgata – 15 km/klst.", "Sérstök hraðatakmörkun á vistgötu.",
  "Um vistgötu ber að aka hægt og eigi hraðar en 15 km/klst. Heimilt er að dvelja og vera að leik þar, og ökumaður skal sýna gangandi vegfaranda sérstaka tillitssemi og víkja fyrir honum.",
  "Akstur um vistgötu í íbúðahverfi þar sem börn leika sér.", L.format("9. gr."))
g("REG-09", "Göngugata – 10 km/klst.", "Sérstök hraðatakmörkun á göngugötu.",
  "Umferð vélknúinna ökutækja um göngugötu er almennt óheimil (með undanþágum). Þar sem akstur er heimill má aldrei aka hraðar en 10 km/klst. og ber að víkja fyrir gangandi.",
  "Vörubíll sem losar vörur á göngugötu á skilgreindum tíma.", L.format("10. gr."))
g("REG-10", "Hraði á afmörkuðum bifreiðastæðum – 15 km/klst.", "Sérstök hraðatakmörkun.",
  "Á afmörkuðum bifreiðastæðum (t.d. bílastæðahúsum og stórum stæðum) skal hámarksökuhraði vera 15 km/klst.",
  "Akstur um bílastæðahús.", L.format("6. mgr. 37. gr."))
g("REG-11", "Ökuhraði miðaður við aðstæður", "Almenn skylda til hófs.",
  "Ökuhraði skal jafnan miðaður við aðstæður með sérstöku tilliti til öryggis annarra: gerð og ástand vegar, veður, birtu, ástand ökutækis og umferðaraðstæður. Aka skal nægilega hægt m.a. við vegamót, gangbrautir, blindhæðir, við skólabifreið og nálægt gangandi og hjólandi.",
  "Blautt og hálft veður; lækka hraða þótt hraðamark leyfi meira.", L.format("36. gr."))
g("REG-12", "Hraði nálægt skólum og börnum", "Sérstök aðgát við börn.",
  "Veghaldari skal í samráði við skólayfirvöld og lögreglu gera ráðstafanir til að vernda börn á leið til og frá skóla, og sérstök skylda hvílir á ökumanni að aka nægilega hægt nálægt gangandi vegfara, einkum ef barn er á ferð. Við skóla setja sveitarfélög gjarnan sérstök lægri hraðamörk (t.d. 30 km/klst.).",
  "Akstur fram hjá skóla á skólatíma; aka mjög varlega og fylgjast með börnum.", L.format("4. mgr. 4. gr. og k-lið 2. mgr. 36. gr."))
g("REG-13", "Öryggisbelti", "Skylda að nota öryggisbelti.",
  "Hver sá sem situr í sæti bifreiðar sem búið er öryggisbelti skal nota beltið þegar bifreiðin er á ferð.",
  "Öll sæti í bíl; bæði fram og aftur.", L.format("1. mgr. 77. gr."))
g("REG-14", "Barnabílstóll – börn yngri en 135 cm", "Sérstakur öryggisbúnaður barna.",
  "Ökumaður skal sjá um að barn undir 135 cm á hæð noti viðurkenndan barnabílstól, beltispúða eða annan sérstakan öryggis- og verndarbúnað sem hæfir stærð þess.",
  "Barn á leikskólaaldri í bíl; nota skal barnabílstól.", L.format("77. gr."))
g("REG-15", "Áfengismörk – 0,20‰", "Bann við akstri undir áhrifum áfengis.",
  "Enginn má stjórna vélknúnu ökutæki undir áhrifum áfengis. Ef vínandamagn í blóði nemur 0,20‰ (0,1 mg í lítra útöndunarlofts) eða meira telst ökumaður ekki geta stjórnað ökutækinu örugglega. Neyta má hvorki áfengis né annarra örvandi/deyfandi efna við stjórn ökutækis.",
  "Einn drykkur getur valdið því að ökumaður er yfir mörkum; best er að aka ekki eftir neina neyslu.", L.format("49. gr."))
g("REG-16", "Bann við farsíma án handfrjáls búnaðar", "Truflun við akstur.",
  "Stjórnanda ökutækis er við akstur óheimilt að nota farsíma, snjalltæki eða önnur raftæki sem truflað geta aksturinn, án handfrjáls búnaðar.",
  "Símtal í akstri; nota skal handfrjálsan búnað eða stoppa.", L.format("57. gr."))
g("REG-17", "Lágmarksaldur til að stjórna bifreið", "Skilyrði ökuskírteinis.",
  "Veita má ökuskírteini þeim sem er fullra 17 ára og uppfyllir önnur skilyrði, m.a. hefur hlotið kennslu löggilts ökukennara og staðist próf.",
  "Nemandi tekur ökupróf um 17 ára aldur.", L.format("58. gr."))
g("REG-18", "Framúrakstur – hliðarbil 1,5 m", "Öryggisregla við framúrakstur á hjólandi.",
  "Aka skal vinstra megin fram úr ökutæki (nema ef það beygir til vinstri). Sé ekið fram úr reiðhjóli eða léttu bifhjóli skal hliðarbil að lágmarki vera 1,5 metrar.",
  "Framúrakstur hjólandi á götunni; halda að minnsta kosti 1,5 m fjarlægð.", L.format("3. mgr. 23. gr."))
g("REG-19", "Bann við framúrakstri", "Framúrakstur bannaður á ákveðnum stöðum.",
  "Eigi má aka fram úr rétt áður en komið er að vegamótum eða á þeim, né á eða við komu að gangbraut. Óheimilt er að aka fram úr vélknúnu ökutæki yfir óbrotna miðlínu eða þegar vegsýn er skert.",
  "Framúrakstur yfir heila miðlínu; bannað.", L.format("25. gr."))
g("REG-20", "Ökumaður í vegavinnu og bíll á undan", "Aðgæsluskylda við framúrakstur.",
  "Þegar ökumaður verður þess var að ökumaður á eftir ætlar að aka fram úr vinstra megin skal hann aka eins langt til hægri og unnt er og gefa stefnumerki til hægri þegar óhætt er; hann má ekki auka hraðann eða torvelda framúraksturinn.",
  "Bíll á undan hleypir þér fram úr og heldur til hægri.", L.format("24. gr."))
g("REG-21", "Ökuljós ávallt tendruð", "Ljósanotkun.",
  "Við akstur vélknúins ökutækis skulu lögboðin ökuljós ávallt vera tendruð. Við akstur reiðhjóla skulu ljós vera tendruð í rökkri, myrkri, ljósaskiptum og þegar birta er ófullnægjandi.",
  "Akstur á björtum sumardegi; ökuljós engu að síður kveikt.", L.format("34. gr."))
g("REG-22", "Stöðvun og lagning – bönn", "Hvar má ekki stöðva eða leggja.",
  "Eigi má stöðva ökutæki eða leggja því: á gangbraut eða innan 5 m frá henni, á vegamótum eða innan 5 m frá þvervegi, þar sem skyggt er á merki eða ljós, í veggöngum eða á brú, við blindhæð/beygju þar sem vegsýn er skert, við óbrotna miðlínu, né á hringtorgi.",
  "Leggja bíl of nálægt gangbraut; bannað.", L.format("29. gr."))
g("REG-23", "Stöðvun á gangbraut bönnuð", "Aðgæsla gagnvart gangandi.",
  "Ökumaður skal ekki nema staðar á gangbraut og skal aka þannig að hann valdi gangandi vegfaranda á gangbrautinni ekki hættu eða óþægindum; nema staðar ef nauðsynlegt er til að hleypa hinum gangandi yfir.",
  "Stöðvun í miðri gangbraut; bannað.", L.format("27. gr."))
g("REG-24", "Forgangur neyðarökutækja í forgangsakstri", "Forgangsakstur.",
  "Ökumaður í forgangsakstri skal, þegar nauðsyn ber, nota sérstök ljós- eða hljóðmerki; aðrir vegfarendur skulu þá víkja úr vegi í tæka tíð og gæta varúðar. Lögregla getur víkið frá ákveðnum umferðarreglum ef brýna nauðsyn ber til.",
  "Slökkvibíll með blá ljós og hljóð; víkja úr vegi.", L.format("11. gr."))
g("REG-25", "Akstur hægra megin", "Hvar skal aka á vegi.",
  "Ökumaður skal vera með ökutæki sitt eins langt til hægri og unnt er með tilliti til annarrar umferðar og aðstæðna. Á vegi með fleiri en einni akrein í sömu stefnu skal að jafnaði aka á hægri akrein og nota vinstri akrein til framúraksturs.",
  "Tveggja akreina vegur; halda hægri akrein nema fram úr sé ekið.", L.format("18. gr."))
g("REG-26", "Lágmarksfjarlægð milli ökutækja", "Þriggja sekúndna reglan.",
  "Ökutæki á eftir öðru skal vera svo langt frá að ekki sé hætta á árekstri þótt ökutækið á undan stöðvist eða dragi úr hraða; að jafnaði skal taka eigi minna en þrjár sekúndur að aka bilið milli ökutækjanna.",
  "Halda 3 sekúndna bili í góðu veðri; auka í bleytu.", L.format("2. mgr. 18. gr."))
g("REG-27", "Utanvegaakstur bannaður í þéttbýli", "Verndun náttúru og aðstæðna.",
  "Í þéttbýli má ekki í heimildarleysi aka, stöðva eða leggja vélknúnu ökutæki utan vega á svæði sem ekki er ætlað fyrir umferð vélknúinna ökutækja. (Víða er akstur utan vega og slóða jafnframt bannaður.)",
  "Ekki má aka bíl út á gras- eða mósvæði í bæ.", L.format("31. gr."))
g("REG-28", "Merkjagjöf – stefnuljós", "Skylda til að gefa stefnumerki.",
  "Ökumaður skal með góðum fyrirvara gefa stefnumerki áður en hann beygir, ekur inn á/af frárein, skiptir um akrein, ekur fram úr, ekur út úr hringtorgi o.fl.",
  "Stefnuljós gefið í tæka tíð fyrir beygju.", L.format("33. gr."))
g("REG-29", "Umferðarljós – rautt og gult", "Fyrirmæli umferðarljósa.",
  "Ökumanni er óheimilt að aka gegn rauðu ljósi; stöðva skal áður en komið er að stöðvunarlínu. Gult ljós eitt og sér merkir að nema skuli staðar, nema ökumaður sé það nálægt að stöðvun skapi hættu.",
  "Rautt ljós; stöðva við línuna.", L.format("7. gr."))
g("REG-30", "Forgangur gangandi við gönguþverun", "Skyldur gagnvart gangandi.",
  "Ökumaður sem nálgast gönguþverun (t.d. gangbraut) þar sem umferð er ekki stýrt með ljósum skal aka þannig að hann valdi gangandi ekki hættu eða óþægindum og nema staðar ef nauðsynlegt er til að hleypa hinum gangandi yfir. Við beygju á gatnamótum má ökumaður ekki valda gangandi hættu.",
  "Beygja inn á götuna þar sem fólk er á gangbraut; veita gangandi forgang.", L.format("27. gr."))

# ---------------------------------------------------------------------------
# Skrifa út
# ---------------------------------------------------------------------------
out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)))
base = "islensk-umferdarmerki-og-reglur"
json_path = os.path.join(out_dir, base + ".json")
csv_path = os.path.join(out_dir, base + ".csv")

with open(json_path, "w", encoding="utf-8") as f:
    json.dump({"skjal": "Íslensk umferðarmerki og umferðarreglur",
               "utgafa": "1.0", "fjoldi": len(rows), "faerslur": rows},
              f, ensure_ascii=False, indent=2)

cols = ["id", "flokkur", "heiti", "lysing", "merking", "daemi", "heimild"]
with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=cols)
    wr.writeheader()
    for r in rows:
        wr.writerow(r)

from collections import Counter
c = Counter(r["flokkur"] for r in rows)
print("Samtals færslur:", len(rows))
for k, n in c.items():
    print(f"  {k}: {n}")
print("JSON:", json_path)
print("CSV:", csv_path)
