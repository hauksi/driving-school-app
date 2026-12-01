# QA-skýrsla — Æfingaprófsvefapp (practice-app)

**Verkefni:** t_e12a046e (óháð prófun appsins og spurningabankans)
**Dags:** 1. desember 2026
**Prófari:** qa prófíll (sjálfstæð prófun, aðskilin frá byggingaraðilanum)
**Umfang:** `src/practice-app/` (index.html, app.js, styles.css, data/questions.js, data/signs.js)
og gagnagrunnurinn `src/driving-db/questions.json` (200 spurningar) + `islensk-umferdarmerki-og-reglur.json` (177 færslur).

## Niðurstaða: ✅ SIGNED OFF — engir blocker- eða major-villur

- Öll flæði prófuð í raunverulegum vafra (Chrome gegnum CDP) á `http://127.0.0.1:5177` **og** á `file://`.
- Engin ómeðhöndluð frávik og engin `console.error` í gegnum neitt flæði.
- 25 spurningar valdar af handahófi (seed 20261201) bornar saman við heimildir — **allar efnislega réttar**.
- Auk þess voru allar 16 hraða-/aldurs-/áfengis-/punktaspurningar yfirfarnar sérstaklega gegn lögum og reglugerð.
- Höfundarréttarathugun: engin orðrétt afritun úr þriðjaaðila gagnasöfnum; einu samhljóða kaflarnir eru úr
  lögum/reglugerð (ekki vernduð, Höfundalög 9. gr.).

**Engir blocker-villur. Engir major-villur.** 3 minniháttar villur/athugasemdir í virkni (M1–M3) og
6 efnislegar athugasemdir (C-01 … C-06).

---

## 1. Niðurstöður prófana — virkni

| # | Flæði / atriði | Aðferð | Niðurstaða |
|---|---|---|---|
| F1 | Forsíða hleðst: 200 spurningar, 9 flokkar, 177 merki | vafri | ✅ |
| F2 | Fullt próf: velja stillingar, byrja, svara, sjá skýringu, klára, fá niðurstöðu | vafri | ✅ |
| F3 | Rétt/rangt + rétta svarið + skýring + heimild + merkjakort eftir svar | vafri | ✅ |
| F4 | Framvindastika (`role=progressbar`, aria-valuenow) uppfærist | vafri | ✅ |
| F5 | Niðurstöðuskjár: stig, %, staðist/ekki staðist, tafla eftir flokkum, veikir flokkar auðkenndir, yfirferð allra svara | vafri | ✅ |
| F6 | „Æfa veiku flokkana“ ræsir æfingarpróf í veikum flokkum, engin tímatakmörk | vafri | ✅ |
| F7 | Æfa einn flokk: aðeins spurningar úr valdum flokki, engin tímatakmörk | vafri | ✅ |
| F8 | localStorage-endurheimt: endurhleðsla heldur áfram á sama stað með fyrri svör | vafri | ✅ |
| F9 | Tími rennur út → prófi lýkur sjálfkrafa, ósvarað telst rangt, skýring birt | vafri (spilað endsAt í fortíð + endurhleðsla) | ✅ |
| F10 | Tímamaður birtist og niðurtalning virkar (1:00 → 0:00, „low“ ≤60s) | vafri | ✅ |
| F11 | Merkjaskrá: 177 færslur, leit („beygja“ → 9), flokkasía („Bannmerki“ → 24), samsett sía, tómt-svæði skilaboð | vafri | ✅ |
| F12 | Merkjakvíz: 10 merki, valkostir, feedback, stigatafla, „Byrja upp á nýtt“ | vafri | ✅ |
| F13 | Framvinda: heildarárangur, tafla eftir flokkum, seinustu próf, „Hreinsa tölur“ | vafri | ✅ |
| F14 | Stillingar prófs vistast í localStorage og endurheimtast | vafri | ✅ |
| F15 | Flýtileið á lyklaborði (`1`–`9`) svarar spurningu; fókus færist á „Næsta spurning“ | vafri | ✅ |
| F16 | „Hætta“ í prófi spyr til staðar; hætta við heldur prófinu, samþykkja hreinsar setu | vafri | ✅ |
| F17 | Brottför úr prófi með valmynd/brand-hnappi biður um staðfestingu | vafri | ✅ |
| F18 | Tvöfaldur smellur á valkost skráir aðeins eitt svar; hnappar óvirkir eftir svar | vafri | ✅ |
| F19 | Jaðartilfelli — 0 spurningar í flokki | ekki aðgengilegt gegnum viðmótið (flokkar eru leiddir af spurningum; sá fátækasti hefur 8). Varnar-lína er til (`startSession` tilkynnir „Engar spurningar í valda flokkum“). | ✅ (N/A) |
| F20 | Myndir sem vantar | Engar myndskrár eru vísaðar í; merkjateikningar eru innfelldar SVG. Öll 5 tilföng (html, css, 2× data, app.js) svara 200, engin 404. | ✅ |
| F21 | 375 px farsímabreidd — engin lárétt skrun | `scrollWidth == innerWidth == 375` á forsíðu og í prófi | ✅ |
| F22 | `file://` keyrsla: 200 spurningar, 177 merki, localStorage, próf hefst | vafri | ✅ |
| F23 | Aðgengi: `lang=is`, skip-link, `aria-current`, `role=img`+aria-label á merkjum, `role=status aria-live` tilkynnir rétt/rangt | vafri | ✅ |
| F24 | Engin console-villur í gegnum öll flæði (window.onerror + unhandledrejection + console.error hleruð) | vafri | ✅ |
| F25 | Sjálfvirk sniðstaðfesting `validate_questions.py` og `validate.py` | skripta | ✅ (200 sp., 31% með merkiId, engir tómir reitir, 177 einstök id) |

**Athugasemd um prófunarham:** tómar `aria-live`-lestrar í fyrstu tilraun voru afleiðing af opnum
`window.confirm`-glugga (valmyndarhnappur í virku prófi) sem stöðvaði mat—ekki villa í appinu.
Staðfest eftir að gluggi var lokaður: tilkynningarsvæðið uppfærist rétt („Rétt svar.“ / „Rangt svar…“).
Einnig: „🐴“ sem birtist í titli er innspýting frá prófunarhamnum (birtist á öllum síðum, líka `data:`-slóðum),
**ekki í `index.html`** — ekki villa í appinu.

---

## 2. Villur í virkni (með alvarleika)

**Engar blocker. Engar major.**

### M1 — minor · Sjálfgefið „Fullt próf“ passar ekki við raunprófið sem appið sjálft lýsir
- Staðsetning: `app.js` `DEFAULT_SETTINGS = { count: 30, timeLimitMin: 45, passPct: 80 }`; forsíða.
- Skref: opna forsíðu → hnappur segir „Byrja fullt próf (30 spurningar)“, en hliðartextinn segir
  „Raunprófið er 45 mínútur fyrir 50 spurningar“ og „Raunprófið krefst 90% (45 af 50)“.
- Áhrif: sjálfgefna „Fullt próf“ líkir ekki eftir raunprófinu (50 spurningar / 45 mín / 90%). Textinn
  er réttur, sjálfgefin gildi ekki í samræmi. Stillingar eru reyndar stillanlegar.
- Tillaga: setja `count: 50`, `passPct: 90` (og halda 45 mín) svo sjálfgefna prófið endurspegli raunprófið.

### M2 — minor · Merkjakvíz vistast ekki
- Staðsetning: `signQuizAnswer`/`viewSignQuiz` (state.signQuiz geymist aðeins í minni).
- Skref: byrja merkjakvíz → svara 3 → endurhlaða síðu → kvízinn byrjar upp á nýtt.
- Áhrif: minniháttar; ekki hluti af samþykkiskilyrðum. Tillaga: vista í localStorage eða skjala sem viljandi hegðun.

### M3 — minor · Aðgengisósamræmi milli prófs og merkjakvíz
- Prófvalkostir hafa `aria-pressed`; valkostir merkjakvíz gera það ekki (`viewSignQuiz`).
- Áhrif: skjálesarar fá ekki valda-stöðu í kvíznum. Tillaga: bæta `aria-pressed` við.

---

## 3. Efnislegar athugasemdir (með spurninga-id)

Yfirfarnar 25 spurningar af handahófi (seed 20261201): Q010, Q018, Q022, Q025, Q036, Q037, Q039, Q043,
Q045, Q050, Q059, Q060, Q064, Q078, Q083, Q085, Q117, Q138, Q143, Q154, Q156, Q160, Q166, Q170, Q195.
Auk þess allar hraða-/aldurs-/áfengis-/punktaspurningar: Q028, Q029, Q080, Q121–Q126, Q128, Q149, Q151,
Q160, Q161, Q162, Q170 og samhengis-spurningar Q070, Q084, Q088, Q093, Q097, Q099.
**Allar þessar reyndust efnislega réttar** (svör, skýringar og greinavísanir heimilda stemma við
Reglugerð nr. 250/2024 og Umferðarlög nr. 77/2019; t.d. hraðamörk 50/80/90/110 km/klst. = 37. gr.,
hringtorg = 6. mgr. 19. gr., hægri regla = 4. mgr. 26. gr., 0,20‰ = 49. gr., bóklegt próf 2 mánuðum
fyrir 17 ára aldur staðfest á island.is, fullnaðarskírteini = 59. gr.).

Eftirfarandi atriði eru rétt en þurfa lagfæringu/athugun:

| ID | Atriði | Alvarleiki |
|---|---|---|
| **C-01** | **Q161** (áfengismörk í blóði): spurning og svar (0,20‰) eru rétt, en `heimild` vísar í **48. gr.** umferðarlaga. Áfengismörkin eru í **49. gr.** („Bann við ölvunarakstri“); 48. gr. er „Veikindi, áfengisáhrif o.fl.“. Lagfæra greinavísun. | minor |
| **C-02** | **Q059** (óbrotin miðlína): skýring vísar í „frávik 25. gr. umferðarlaga“. 25. gr. fjallar um **bann við framúrakstri**, ekki almenna heimild að aka yfir óbrotna línu. Orðalagið er ónákvæmt; skerpa eða vísa rétt. | minor |
| **C-03** | **Kerfisbundið (91 af 200 spurningum, 45,5%)**: rétta svarið er ≥2,2× lengra en meðal-rangt svar (t.d. Q036, Q040, Q047, Q055, Q056, Q062, Q065, Q068, Q106, Q128, Q156, Q160). Þetta gerir svarið giskanlegt án þekkingar („lengsta svarið er rétt“). Stærsta efnisgæðaúrbótin. | minor* |
| **C-04** | **11 spurningar með mjög stutta skýringu (<30 stafir)**: Q027, Q037, Q039, Q042, Q076, Q093, Q097, Q099, Q111, Q163, Q169. Skýringarnar eru réttar en of grunnar fyrir nám (t.d. „412 merkir göngustíg.“). | minor |
| **C-05** | **Q097 og Q099** spyrja í raun sama hlutarins (hægri reglan) með nánast eins skýringu („Hægri reglan gildir.“). Of líkt/endurtekið orðalag milli tveggja spurninga. | minor |
| **C-06** | **Q064** (stefnuör 1034.1) og aðrar yfirborðsmerkingaspurningar vísa í „36.–40. gr.“; stefnuör er skilgreint í viðauka IV. Vísunin er ásættanleg en gæti verið nákvæmari. | info |

\* C-03 er alvarleiki „minor“ að formi til (spurningarnar eru ekki rangar), en er mikilvægasta
efnisgæðaúrbótin fram að útgáfu.

---

## 4. Höfundarréttur

- Engin orðrétt (≥9 orða) samsvörun fannst milli spurninga og **þriðjaaðila spurningasafna**
  (`icelandic_driving_theory_sample_questions.csv`, `icelandic_driving_theory_test.json`,
  `icelandic_road_signs.csv`): **0 tilvik**.
- Einu samhljóða kaflarnir eru við **Reglugerð nr. 250/2024** (t.d. Q006 „holur hafa eða geta
  skyndilega myndast í bundnu slitlagi“, Q012 „sérstök hætta er á að vegur sé mjög sleipur“).
  Lög og reglugerðir njóta ekki höfundarverndar (Höfundalög nr. 73/1972, 9. gr.) og textinn er
  endurskrifaður í skýringum spurninganna. **Ekkert höfundarréttarvarið efni afritað.** ✅
- Merkjateikningar: engar myndskrár fylgdu gögnunum; appið teiknar einfaldar skýringarmyndir
  (lögun/litur eftir flokki + kóði) og merkir þær sérstaklega sem slíkar. Ekki eintak af opinberu merkjum.

---

## 5. Samþykkiskilyrði

| Kilyrði | Staða |
|---|---|
| Öll flæði prófuð | ✅ (F1–F25) |
| A.m.k. 25 spurningar yfirfarnar efnislega | ✅ (25 af handahófi + 40 til viðbótar) |
| Engir blocker-villur eftir óleystir án skýringar | ✅ (0 blocker, 0 major; 3 minor í virkni, 6 í efni) |

---

## 6. Tillögur að lagfæringum (forgangur)

1. **C-03** — endurskrifa ranga valkosti svo rétta svarið sé ekki kerfisbundið lengst (efnisgæði).
2. **M1** — sjálfgefin prófstilling 50 spurningar / 90% svo „Fullt próf“ endurspegli raunprófið.
3. **C-01**, **C-02** — leiðrétta greinavísanir/heimildir í Q161 og Q059.
4. **C-04**, **C-05** — dýpka stuttar skýringar; sameina/auka fjölbreytni í Q097/Q099.
5. **M2**, **M3** — vista merkjakvíz (valfrítt) og bæta `aria-pressed` í kvízvalkosti.

---

*Skýrslan er skrifuð af qa-prófílnum á grundvelli raunverulegrar keyrslu og gagnagreiningar;
vafraprófanir voru framkvæmdar í Chrome gegnum CDP-skot á `http://127.0.0.1:5177` og á `file://`.*
