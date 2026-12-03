# Ökupróf – íslenskt bóklegt próf (æfingavefur)

Vefapp sem æfir spurningar úr bóklegu ökuprófi (B-próf) fyrir 17 ára ungmenni.
Backend í FastAPI + SQLModel + SQLite, framendi í React 19 + Vite (PWA).

## Uppbygging

Öll kóði er undir einum möppu, `src/`, í rót repositoriesins.

```
driving-school-app/          <- rót git-repos (þetta skjal er hér)
├── src/                     <- ALLUR KÓÐI
│   ├── backend/             FastAPI-þjónn, SQLModel-modell, seeding, gagnavinnsla
│   ├── frontend/            React + Vite PWA (src/, public/, vite.config.js ...)
│   ├── practice-app/        sjálfstætt HTML/CSS/JS æfingapróf (engin bygging, enginn bakendi)
│   └── scripts/             stök prófunar-/athugunarskript frá þróun (ekki hluti af appinu)
├── data/                    gagnaskrár (ekki kóði)
│   ├── icelandic_driving_theory_test.json          flokkar, spurningabanki, merkjasafn (uppspretta sannleika)
│   ├── icelandic_road_signs.csv                    merkjasafn (frá Reglugerð 250/2024)
│   └── icelandic_driving_theory_sample_questions.csv  útflutningur úr JSON
└── docs/                    skjöl: SPEC.md, ARCHITECTURE.md, QA_BUG_REPORT.md, okuprof_rannsokn.md
```

## Keyra backend

```bash
export PYTHONPATH=/opt/data/profiles/coder/home/.local/lib/python3.14/site-packages
cd src/backend
python3 seed.py                                     # býr til töflur og setur inn gögn
python3 -m uvicorn main:app --host 127.0.0.1 --port 8000
```

API: `/api/v1/...`, heilsuathugun á `/health`. Gagnaskrár eru sóttar úr `data/`
sjálfkrafa (`Path(__file__).resolve().parents[2] / "data"`), svo ekkert fer eftir
vinnumöppu.

## Keyra framenda

```bash
cd src/frontend
npm install
npm run dev        # þróunarþjónn
npm run build      # framleiðslubygging í dist/
npx vite preview --port 4173 --strictPort
```

## Keyra æfingaprófið (`practice-app`)

Sjálfstætt æfingapróf í hreinum HTML/CSS/JS – hvorki bakendi né byggingarskref.

```bash
cd src/practice-app
npm run dev            # eða: opna index.html beint
```

Nánari lýsing, uppsetning og skjáskot: `src/practice-app/README.md`.

## Keyra með Docker / Portainer

Allt appið (vefurinn og API-ið) er ein mynd á Docker Hub,
`hauksi/driving-school-app`, byggð úr `Dockerfile` og birt sjálfkrafa af
GitHub Actions við push á `main`. FastAPI þjónar bæði `/api/v1/...` og
vefnum á porti 8000.

**Portainer:** Stacks → Add stack → límdu inn `docker-compose.yml` og hladdu
inn `.env` (sjá `.env.example`) undir *Environment variables*. Appið er þá á
`http://<þjónn>:8888`.

**Docker Compose:** `cp .env.example .env`, fylltu inn og keyrðu
`docker compose up -d`.

**Podman:** `podman kube play podman-kube.yaml` (breyttu `SECRET_KEY` og
`ADMIN_PASSWORD` í skránni fyrst).

Gagnagrunnurinn (notendur og framvinda) er í `/data` í gámnum. Hann er
búinn til og fylltur með íslenskum spurningum og umferðarmerkjum við fyrstu
ræsingu; `FORCE_RESEED=true` endurbyggir hann (og eyðir notendum).
Íslensku textarnir sem `seed.py` notar eru í `data/translations_is.json`.

## Gagnavinnsla

```bash
cd src/backend
python3 build_road_signs.py   # endurbyggir merkjasafnið (CSV + JSON-blokk)
python3 build_bank.py         # endurbyggir spurningabankann og CSV-útflutning
```

## Athugasemd um `src/scripts/`

Skriptin þar eru handvirk prófunar- og kembiskript úr þróun (API-kall, talningar,
heimilisfærslur). Þau eru geymd til sögulegrar heimildar en eru ekki hluti af
keyrandi appinu og eru ekki í CI.

## Fyrri staðsetning

Kóðinn var áður laus í `/opt/data/home/git` (rót sameiginlegu vinnumöppunnar, sem
inniheldur mörg önnur, ótengd repos). Hann var færður hingað þann 2026-12-01;
gamlar slóðir eru áfram aðgengilegar sem symlinks þar til öll verkfæri vísa á nýju slóðina.