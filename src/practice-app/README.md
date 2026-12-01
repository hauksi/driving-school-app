# Æfingapróf – íslenskt bóklegt ökupróf

Einfalt, farsímavænt vefapp sem keyrir æfingapróf fyrir bóklegt ökupróf (B-réttindi):
spurningar, umferðarmerki og stigagjöf. Allt efni er á íslensku.

Appið er **hrein HTML/CSS/JS** – ekkert byggingarskref, engin ytri hjálparforrit og
enginn bakendi. Gögnin (200 spurningar, 177 merki og reglur) eru felld inn í
`data/questions.js` og `data/signs.js` svo hægt sé að opna `index.html` beint af diski.

---

## Uppsetning og keyrsla

**Valkostur A – opna beint (engin uppsetning):**

```
opna index.html   # tvöfaldur smellur, eða:  xdg-open index.html
```

**Valkostur B – vefþjónn (npm):**

```bash
cd src/practice-app
npm run dev            # python3 -m http.server 5177
# opnaðu http://127.0.0.1:5177/
```

**Endurgera gagnaskrárnar** (ef `../driving-db/*.json` breytast):

```bash
python3 build_data.py   # skrifar data/questions.js og data/signs.js
```

`build_data.py` staðfestir áður en skrifað er: enga tóma reiti, gilt `rétturIndex`
og að öll `merkiId`-tilvísanir spurninga eigi sér samsvarandi merki. Ef uppsprettuskrá
vantar er núverandi `data/`-skrám haldið óbreyttum og skrifuð aðvörun.

---

## Notkun

| Skjár | Hvað gerist |
|---|---|
| **Forsíða** | Veldu „Fullt próf“ (sjálfgefið 30 spurningar, 45 mín, 80% stigamark) eða æfðu einn flokk. Stillingar prófsins eru stillanlegar og vistast. |
| **Spurningaskjár** | Framvindastika, spurning og valkostir. Eftir svar birtist **strax** rétt/rangt, rétta svarið, skýring, heimild og – ef við á – kort af merkinu sem spurningin vísar í. |
| **Niðurstöðuskjár** | Stig, hlutfall, staðist/ekki staðist, niðurstaða eftir flokkum (veikir flokkar auðkenndir), yfirferð allra svara og hnappur til að **æfa veiku flokkana**. |
| **Merkjaskrá** | Allir 177 merki/reglur með leit og flokkasíu. Hver færsla: heiti, lýsing, merking, dæmi og heimild. |
| **Merkjakvíz** | Aukahlutur: lesa lýsingu merkis og velja rétta merkið úr fjórum valkostum. |
| **Framvinda** | Heildarárangur, hlutfall eftir flokkum og seinustu próf (vistað í `localStorage`). |

**Flýtileiðir á lyklaborði:** ýttu á `1`–`9` til að velja valkost. Eftir svar færist
fókus á „Næsta spurning“ svo `Enter` heldur áfram. `Tab` virkar á alla hnappa.

**Vistun framvindu:** próf í gangi er vistað í `localStorage` og opnast aftur á sama
stað (spurning, svör og tími) ef síðan er endurhlaðin. Ef tíminn er liðinn við
endurhleðslu lýkur prófinu sjálfkrafa og ósvaraðar spurningar teljast rangar.

---

## Uppbygging

```
src/practice-app/
├── index.html          skel appsins
├── styles.css          allt útlit (farsímavænt, engin framework)
├── app.js              öll virkni (skjáir, stigagjöf, localStorage, aðgengi)
├── build_data.py       endurbyggir data/-skrárnar úr driving-db
├── package.json        npm run dev (sækir aðeins python3 http.server)
├── data/
│   ├── questions.js    window.OKUPROF_QUESTIONS  (200 spurningar)
│   └── signs.js        window.OKUPROF_SIGNS      (177 merki og reglur)
└── docs/screenshots/   skjáskot af skjánum
```

Gögnin koma óbreytt úr `../driving-db/questions.json` (task 2) og
`../driving-db/islensk-umferdarmerki-og-reglur.json` (task 1).

---

## Aðgengi

- Allt efni á íslensku (`<html lang="is">`), stórir snertifletir (≥ 46 px).
- Valkostir eru `<button>`-element svo þeir virka með lyklaborði og skjálesurum.
- `aria-live`-svæði tilkynnir rétt/rangt og endurheimt prófs.
- Framvindastika er `role="progressbar"` með `aria-valuenow`.
- Teikningar merkja eru `role="img"` með `aria-label`; heiti merkis er alltaf einnig sem texti.
- Skýr birtuskil (dökkur texti á ljósum grunni), `:focus-visible`-rammi og
  `prefers-reduced-motion` virt.
- Engin lárétt skrun á 375 px breidd.

---

## Staðfest prófanir

Keyrt í raunverulegum vafra (Chrome, gegnum CDP) á `http://127.0.0.1:5177` og á `file://`:

- Appið hleðst án villna – engin `console.error`, engin ómeðhöndluð frávik í gegnum alla flæði.
- Fullt próf klárað: 30 spurningar → niðurstöðuskjár (t.d. 28/30, 93%, „Staðist próf“), 9 flokkar í töflu, 30 færslur í yfirferð.
- Rétt/rangt + skýring + heimild birtast eftir hvert svar; rétta svarið auðkennt.
- Endurtekning veiku flokkanna ræsir nýtt æfingarpróf í þeim flokkum (engin tímatakmörk).
- Æfing í einum flokk: „Stöðvun og lagning“ → 8 spurningar, engin tímatakmörk.
- `localStorage`: próf endurheimtist eftir endurhleðslu (spurning 4/30, tími 44:57).
- Tímatakmörk renna út → prófi lýkur sjálfkrafa, ósvarað telst rangt, skýring birt.
- Merkjaskrá: 177 færslur; leit „beygja“ → 9; sía „Bannmerki“ → 24.
- Merkjakvíz: 10 merki svarað, stig birt að lokum.
- Flýtileið á lyklaborði (`1`) svarar spurningu.
- 375 px breidd: engin lárétt skrun (`scrollWidth == innerWidth == 375`).
- `file://` keyrsla: 200 spurningar og 177 merki hlaðast, próf hefst, `localStorage` virkar.

---

## Þekkt takmörk

- Merkjateikningarnar eru einfaldar **skýringarmyndir** (lögun + litur eftir flokki + kóði),
  ekki hönnun opinberu umferðarmerkjanna. Uppsprettugögnin innihalda engar myndskrár.
- Engin þjónustutenging: allt gengur í vafranum og gögnin eru geymd á tækinu.
- Prófið er æfingapróf; það er ekki hið opinbera próf Samgöngustofu.
