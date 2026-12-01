# Spurningabanki fyrir íslenskt ökupróf (B-réttindi)

Þessi skrá (questions.json) er æfingaspurningabanki fyrir bóklegt ökupróf til
B-réttinda, byggður á tveimur fyrri verkum:

- **Prófform og kröfur** (task 0) – `okuprof_rannsokn.md`: 50 fullyrðingar,
  45/50 til að standast, vægi 13 opinberu efnisflokkanna.
- **Gagnagrunnur um merki og reglur** (task 1) – `islensk-umferdarmerki-og-reglur.json`:
  177 færslur (147 merki/merkingar + 30 umferðarreglur) með opinberum heimildum.

Öll spurningaorðalag er frumsamið. Enginn texti er afritaður úr prófhefti
Frumherja/Samgöngustofu; heimildir eru lög og reglugerðir, sem njóta ekki
höfundarverndar (Höfundalög nr. 73/1972, 9. gr.).

## Skrár

| Skrá | Innihald |
|------|----------|
| `questions.json` | Spurningabankinn (UTF-8, gilt JSON). |
| `build_questions.py` | Skripta sem býr til bankann; auðvelt að bæta við spurningum. |
| `validate_questions.py` | Staðfestir snið og samþykkiskilyrði. |

Endurgerð:

```bash
python3 build_questions.py      # býr til questions.json
python3 validate_questions.py   # staðfestir snið og gæði
```

## Snið skráarinnar

```json
{
  "skjal": "Spurningabanki fyrir íslenskt ökupróf (B-réttindi) – æfingapróf",
  "utgafa": "1.0",
  "fjoldi": 200,
  "fjoldiMedMynd": 62,
  "flokkar": { "<heiti flokks>": <fjöldi>, ... },
  "spurningar": [ { ...spurning... }, ... ]
}
```

### Snið hverrar spurningar

| Reitur | Gerð | Lýsing |
|--------|------|--------|
| `id` | strengur | Einkvæmt auðkenni, `Q001` … `Q200`. |
| `flokkur` | strengur | Einn af níu efnisflokkum (sjá hér að neðan). |
| `spurning` | strengur | Spurningartextinn, á einfaldri íslensku. |
| `valkostir` | fylki | 3–4 svarmöguleikar. |
| `rétturIndex` | heiltala | Vísir (0-basið) á rétta svarið í `valkostir`. |
| `skýring` | strengur | Útskýrir af hverju svarið er rétt. |
| `heimild` | strengur | Opinber heimild með grein og vefslóð. |
| `merkiId` | strengur | *Valkvætt.* Vísar í `id` í `islensk-umferdarmerki-og-reglur.json`; spurningin er mynd-/merkjaspurning og forritið á að birta samsvarandi merki. |

Rétta svarið er **aðeins eitt** í hverri spurningu. Valkostir eru skrifaðir
með rétta svarið fyrst í byggingarskriptunni og síðan stokkaðir með föstu sæði
(`Random("spurning-Qnnn")`), svo staðsetning svars er ekki fyrirsjáanleg en
endurgerð skilar sömu niðurstöðu.

### Dæmi

```json
{
  "id": "Q001",
  "flokkur": "Umferðarmerki og yfirborðsmerkingar",
  "spurning": "Á myndinni er þríhyrningslaga skilti með rauðum ramma og svarta beygjuör sem vísar til hægri. Við hvað varar merkið?",
  "valkostir": ["Hættulega beygju til vinstri", "Vegur mjókkar fram undan", "Hættulega beygju til hægri"],
  "rétturIndex": 2,
  "skýring": "Þríhyrningsmerkið 100.1 varar við stakri, hættulegri beygju til hægri. Draga skal úr hraða fyrir beygjuna.",
  "heimild": "Reglugerð nr. 250/2024 um umferðarmerki og notkun þeirra, 8. gr. (sótt á island.is/reglugerdir/nr/0250-2024)",
  "merkiId": "100.1"
}
```

## Flokkar og dreifing

Flokkarnir níu eru sameining 13 opinberu efnisflokka prófsins (sjá
`okuprof_rannsokn.md`, kafli 6). Fjöldi spurninga endurspeglar vægi hvers
flokks á prófi (200 spurningar = 100%):

| Flokkur | Vægi | Spurningar |
|---------|------|-----------:|
| Umferðarmerki og yfirborðsmerkingar | 36% | 72 |
| Forgangur í umferð | 16% | 32 |
| Stöðvun og lagning | 4% | 8 |
| Gangbrautir og óvarðir vegfarendur | 4% | 8 |
| Hraði, stöðvunarvegalengd og aðstæður | 4% | 8 |
| Ljós- og merkjanotkun | 4% | 8 |
| Ökutækið og umhverfisþættir | 6% | 12 |
| Ökuskírteini, réttindi og opinber umsýsla | 6% | 12 |
| Mannlegir þættir, almennt aksturslag og skyndihjálp | 20% | 40 |
| **Samtals** | **100%** | **200** |

## Mynd-/merkjaspurningar

**62 spurningar (31%)** eru með `merkiId` og vísa í merkjaskrána úr task 1.
Forrit sem birtir bankann á að sækja `heiti`/`lysing` fyrir `merkiId` og birta
samsvarandi mynd merkisins. Spurningartextinn lýsir því sem sést á myndinni svo
hann standist einnig án myndar.

## Samþykkiskilyrði (staðfest með validate_questions.py)

- ≥ 200 spurningar (hér 200). ✅
- Allar spurningar með `skýring` og `heimild`. ✅
- JSON gengur í gegnum parser. ✅
- Engar tvíteknar spurningar (texti) né tvítekin `id` eða valkostir. ✅
- 3–4 valkostir, aðeins eitt rétt svar (`rétturIndex` í bili). ✅
- ≥ 20% með mynd-/merki-tilvísun (hér 31%). ✅
- Allar `merkiId`-tilvísanir finnast í gagnagrunni task 1. ✅

## Heimildir

Efnið byggir á opinberum heimildum (öllum sótt 1. desember 2026):

- **Reglugerð nr. 250/2024** um umferðarmerki og notkun þeirra –
  <https://island.is/reglugerdir/nr/0250-2024>.
- **Umferðarlög nr. 77/2019** – <https://www.althingi.is/lagas/nuna/2019077.html>.
- **Ísland.is** – „Ökupróf, fyrsta bílprófið" og „Handbók ökuprófa".
- **Samgöngustofa** – Námskrá fyrir flokk B.

Heimildir merkja- og regluspurninga eru sóttar beint úr gagnagrunni task 1
(`islensk-umferdarmerki-og-reglur.json`), svo greinavísanir haldast samræmdar.
