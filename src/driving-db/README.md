# Íslensk umferðarmerki og umferðarreglur – gagnagrunnur

Þessi mappa inniheldur yfirlit yfir helstu íslensku umferðarmerki og
umferðarreglur sem koma fyrir á ökuprófi. Hver færsla er endurskrifuð úr
opinberum heimildum – enginn texti er afritaður orðréttur.

## Skrár

| Skrá | Innihald |
|------|----------|
| `islensk-umferdarmerki-og-reglur.json` | Allar færslur á JSON-sniði (UTF-8). |
| `islensk-umferdarmerki-og-reglur.csv` | Sama efni á CSV-sniði (UTF-8 með BOM, kommuskilt). |
| `build_db.py` | Skripta sem býr til skrárnar; auðvelt að bæta við færslum. |
| `validate.py` | Staðfestir að JSON sé gilt og engir reitir tómir. |

**Fjöldi:** 177 færslur (147 merki/merkingar + 30 reglur).

## Snið hverrar færslu

Hver færsla hefur eftirfarandi reiti:

| Reitur | Lýsing |
|--------|--------|
| `id` | Einkvæmt auðkenni. Fyrir merki er það númer merkis í reglugerð nr. 250/2024 (t.d. `100.1`, `204`, `362`, `1024`). Fyrir reglur er það `REG-01` … `REG-30`. |
| `flokkur` | Flokkur merkis eða efnisflokkur reglu (sjá lista hér að neðan). |
| `heiti` | Íslenskt heiti merkisins eða reglunnar. |
| `lysing` | Myndlýsing: hvað sést á merkinu (lögun, litir, tákn). Fyrir reglu: stutt lýsing á viðfangsefninu. |
| `merking` | Rétt merking: hvað merkið/reglan þýðir og hvað vegfarandi skal gera. |
| `daemi` | Dæmi um aðstæður þar sem merkið/reglan á við. |
| `heimild` | Opinber heimild með greinarnúmeri og vefslóð. |

JSON-skráin hefur að auki umbuð (wrapper):

```json
{
  "skjal": "Íslensk umferðarmerki og umferðarreglur",
  "utgafa": "1.0",
  "fjoldi": 177,
  "faerslur": [ { "id": "...", "flokkur": "...", ... } ]
}
```

## Flokkar

Flokkun merkja fylgir 6. gr. reglugerðar nr. 250/2024 um umferðarmerki og
notkun þeirra (tók gildi 1. mars 2024):

- **Viðvörunarmerki** (100) – vara við hættu.
- **Forgangsmerki** (200) – forgangur umferðar.
- **Bannmerki** (300) – bönn við umferð eða háttsemi.
- **Boðmerki** (400) – skyldubundin háttsemi.
- **Sérreglumerki** (500) – sérstakar reglur/takmarkanir á stað, svæði eða akrein.
- **Upplýsingamerki** (600) – leiðbeiningar.
- **Vegvísar og þjónustumerki** (700) – áfangastaðir og þjónusta.
- **Undirmerki** (800) – nánari skýringar með öðrum merkjum.
- **Önnur merki** (900) – t.d. gátskjöldar og vegstikur.
- **Yfirborðsmerkingar** (1000) – málning á veginum.
- **Umferðarreglur** – almennar akstursreglur úr umferðarlögum nr. 77/2019.

## Heimildir

Efnið er byggt á eftirfarandi opinberum heimildum (öllum sótt 1. desember 2026):

- **Reglugerð nr. 250/2024 um umferðarmerki og notkun þeirra** –
  <https://island.is/reglugerdir/nr/0250-2024> (viðaukar I–IV).
- **Umferðarlög nr. 77/2019** – <https://www.althingi.is/lagas/nuna/2019077.html>.
- **Vegagerðin**, handbók um umferðarmerki – <https://www.vegagerdin.is>.
- **Samgöngustofa**, yfirlit um umferðarmerki – <https://island.is/s/samgongustofa/umferdarmerki>.

## Athugasemdir um ákveðin atriði

- Hraðamörk: almenn mörk eru 50 km/klst. í þéttbýli, 80 km/klst. á malarvegi
  utan þéttbýlis og 90 km/klst. á bundnu slitlagi utan þéttbýlis (37. gr.
  umferðarlaga). Hærri mörk (allt að 110 km/klst.) má ákveða á aðgreindum vegum.
- „Gulir ferningar“: í reglugerð nr. 250/2024 er **engin sérstök yfirborðsmerking
  skilgreind sem gulir ferningar**. Þær gulu merkingar sem reglugerðin þekkir eru
  **gul brotin/óbrotin kantlína** (1013.1/1013.2) sem afmarka lagningar- og
  stöðvunarbann, auk þess sem yfirborðsmerkingar á vinnusvæðum eru gular.
  Færslur 1013.1 og 1013.2 hér að neðan ná yfir þetta.
- Tveggja akreina hringtorg og undanþágur í framúrakstri fylgja 19. og 25. gr.
  umferðarlaga.

## Endurgerð

```bash
python3 build_db.py     # býr til JSON og CSV
python3 validate.py     # staðfestir snið
```
