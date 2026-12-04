#!/usr/bin/env python3
"""Byggir data/questions_is.json: íslenskar rétt/rangt-spurningar.

Tvær uppsprettur:

1. Opinber dæmi af island.is (síður B-prófs og ÖR-prófs). Þar er ein dæmigerð
   fullyrðing birt fyrir hvern efnisflokk; hér eru þær sem eiga við B-próf og
   eru ekki þegar í grunnbankanum (data/icelandic_driving_theory_test.json).
   Svörin eru ekki gefin á island.is og eru því staðfest út frá lögum og
   reglugerðum (sjá ``source``).
2. Krossaspurningabankinn src/driving-db/questions.json (200 frumsamdar
   spurningar). Hver krossaspurning verður að einni rétt/rangt-spurningu: spurningin
   ásamt tillögu að svari (``proposed_answer``) sem er annaðhvort rétta svarið
   eða einn af röngu valkostunum. Valið er fast (sæði = auðkenni spurningar),
   svo endurkeyrsla skilar sömu niðurstöðu.

Keyrt:  python3 src/backend/build_questions_is.py
"""
import json
import random
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MC_BANK = REPO / "src" / "driving-db" / "questions.json"
OUT = REPO / "data" / "questions_is.json"

# Opinberu efnisflokkarnir (nöfn eins og í icelandic_driving_theory_test.json).
SIGNS1 = "Traffic signs 1"
SIGNS2 = "Traffic signs 2"
LIGHTS = "Right of way: Traffic lights and police traffic management"
JUNCTIONS = "Right of way: Intersections, right-hand rule, priority signs"
PARKING = "Stopping and parking"
VULNERABLE = "Crosswalks, vulnerable road users, cautions"
LICENCE = "Driving licenses and public administration"
VEHICLE = "Vehicles and environmental aspects"
LIGHT_USE = "Light and signal use"
SPEED = "Speed and stopping distance"
HUMAN = "Human factors"
HABITS = "General driving habits"
FIRST_AID = "First aid"

PROF_B = "Ísland.is – Ökupróf, fyrsta bílprófið, dæmi um spurningar (island.is/oekuprof-fyrsta-bilprofid)"
PROF_OR = "Ísland.is – Ökupróf, ÖR-próf, dæmi um spurningar (island.is/oekuprof-oer-prof)"
REG = "Reglugerð nr. 250/2024 um umferðarmerki og notkun þeirra (island.is/reglugerdir/nr/0250-2024)"
LAW = "Umferðarlög nr. 77/2019 (althingi.is/lagas/nuna/2019077.html)"

# (flokkur, fullyrðing, svar, skýring, mynd, heimild)
OFFICIAL = [
    (SIGNS1,
     "Þetta umferðarmerki táknar að nóg sé að stöðva þar sem vel sést til beggja hliða þó bíllinn fari fram yfir línuna.",
     False,
     "Við stöðvunarskyldu (merki 204) skal nema staðar við stöðvunarlínuna og veita umferð á veginum forgang. "
     "Ekki má aka fram yfir línuna áður en stöðvað er.",
     "204", f"{PROF_B}; {REG}, 11. gr."),
    (SIGNS1,
     "Þetta umferðarmerki gefur til kynna að jarðgöng séu fram undan.",
     True,
     "Merki 122 varar við jarðgöngum fram undan.",
     "122", f"{PROF_OR}; {REG}, 8. gr."),
    (SIGNS1,
     "Þetta umferðarmerki táknar að bannað sé að flytja vatnsspillandi efni.",
     True,
     "Merki 309 bannar akstur ökutækja sem flytja vatnsspillandi farm.",
     "309", f"{PROF_OR}; {REG}, 14. gr."),
    (SIGNS2,
     "Þetta merki vísar á apótek.",
     True,
     "Þjónustumerki 760.3 vísar á apótek (lyfjaverslun).",
     "760.3", f"{PROF_OR}; {REG}, 29. gr."),
    (SIGNS2,
     "Þetta merki vísar á apótek.",
     False,
     "Þetta er þjónustumerki 760.1, sem vísar á skyndihjálp. Apótek er sýnt með merki 760.3.",
     "760.1", f"{PROF_OR}; {REG}, 29. gr."),
    (VULNERABLE,
     "Þegar ekið er fram hjá fólki á hestum er réttast að vara fólkið við með hljóðmerki.",
     False,
     "Hljóðmerki getur fælt hestana. Aka skal hægt fram hjá og með góðu bili; hljóðmerki má aðeins nota til að afstýra hættu.",
     None, f"{PROF_OR}; {LAW}"),
    (VEHICLE,
     "Þegar hálka er á vegi þarf að gefa vel í þegar ekið er af stað.",
     False,
     "Í hálku á að taka rólega af stað og gefa lítið í, svo hjólin spóli ekki og bíllinn haldi gripi.",
     None, PROF_B),
    (SPEED,
     "Hemlunarvegalengd bíls fer meðal annars eftir hraða hans þegar hemlun hefst.",
     True,
     "Hemlunarvegalengdin eykst mjög með hraða: við tvöfaldan hraða verður hún um fjórfalt lengri.",
     None, PROF_B),
]


# Yfirferð á krossaspurningabankanum (des. 2026).
# Teknar út: reglur sem ekki tókst að staðfesta eða gilda ekki á Íslandi.
DROP = {
    "Q084",  # tvær vinstribeygjur á móti hvor annarri: regla ekki staðfest
    "Q116",  # skólabíll með gulum ljósum: bandarísk regla, ekki íslensk
    "Q190",  # akreinaval inni í hringtorgi: of einfaldað
}

# Lagfært orðalag: id -> (spurning, valkostir með rétta svarið fyrst, skýring).
REWRITE = {
    "Q127": ("Af hverju lengist stöðvunarvegalengd á blautum vegi?",
             ["Vegna minna viðnáms milli hjóla og vegar", "Vegna betri hemla", "Vegna meira viðnáms"],
             "Blautt yfirborð minnkar viðnám og lengir stöðvunarvegalengd."),
    "Q139": ("Hvaða áhrif hefur slitið dekkjamynstur við akstur á blautum vegi?",
             ["Það minnkar grip og eykur hættu á vatnsfleytingu", "Það hefur engin áhrif", "Það bætir grip"],
             "Slitið mynstur ryður vatni verr undan hjólbarðanum, svo grip minnkar og hætta á vatnsfleytingu eykst."),
    "Q144": ("Hvað á að gera ef bíllinn byrjar að skrika í hálku?",
             ["Stýra mjúklega í þá átt sem bíllinn á að fara og forðast að snarhemla",
              "Hemla eins fast og hægt er", "Gefa vel í"],
             "Snögg hemlun eða inngjöf eykur skrikið. Mjúkar hreyfingar hjálpa hjólunum að ná gripi aftur."),
    "Q147": (None, None,
             "Bilað útblásturskerfi getur hleypt hættulegum lofttegundum, t.d. kolsýrlingi, inn í farþegarýmið."),
}

# Rangur valkostur sem nota skal þegar fullyrðingin á að vera röng, þar sem
# hinir röngu valkostirnir eru of nálægt réttu svari.
WRONG = {
    "Q008": "Vegheflun",
    "Q012": "Háa slitlagsbrún",
    "Q013": "Snjó á vegi",
    "Q023": "Hjólandi vegfarendur",
    "Q024": "Brotinn veg",
    "Q035": "Leiðbeinandi stefna",
    "Q044": "Fjarlægðartafla",
}


def apply_review(q):
    q = dict(q)
    if q["id"] in REWRITE:
        question, options, explanation = REWRITE[q["id"]]
        if question:
            q["spurning"] = question
        if options:
            q["valkostir"], q["rétturIndex"] = options, 0
        q["skýring"] = explanation
    return q


def category_for(q):
    """Raðar spurningu úr 9 flokka bankanum í einn af 13 opinberu flokkunum."""
    num = int(q["id"][1:])
    flokkur = q["flokkur"]
    if flokkur.startswith("Umferðarmerki"):
        code = q.get("merkiId") or code_in_text(q["spurning"])
        if code and int(code.split(".")[0]) < 500:
            return SIGNS1
        return SIGNS1 if num in (51, 52, 53, 54) else SIGNS2
    if flokkur == "Forgangur í umferð":
        return LIGHTS if num == 80 or 92 <= num <= 96 else JUNCTIONS
    if flokkur == "Mannlegir þættir, almennt aksturslag og skyndihjálp":
        if num >= 193:
            return FIRST_AID
        return HABITS if num >= 181 else HUMAN
    return {
        "Stöðvun og lagning": PARKING,
        "Gangbrautir og óvarðir vegfarendur": VULNERABLE,
        "Hraði, stöðvunarvegalengd og aðstæður": SPEED,
        "Ljós- og merkjanotkun": LIGHT_USE,
        "Ökutækið og umhverfisþættir": VEHICLE,
        "Ökuskírteini, réttindi og opinber umsýsla": LICENCE,
    }[flokkur]


def code_in_text(text):
    """Merkjanúmer í sviga, t.d. „(1004)“ eða „(412)“."""
    m = re.search(r"\((\d{3,4}(?:\.\d+)?)\)", text)
    return m.group(1) if m else None


def from_multiple_choice(q):
    options = q["valkostir"]
    correct = options[q["rétturIndex"]]
    rng = random.Random(q["id"])
    answer = rng.random() < 0.5
    if answer:
        proposed = correct
        explanation = q["skýring"]
    else:
        wrong = [o for i, o in enumerate(options) if i != q["rétturIndex"]]
        proposed = rng.choice(wrong)
        if q["id"] in WRONG:
            assert WRONG[q["id"]] in wrong, q["id"]
            proposed = WRONG[q["id"]]
        explanation = f"Rétt hefði verið: „{correct}“. {q['skýring']}"
    return {
        "id": q["id"],
        "category": category_for(q),
        "question": q["spurning"],
        "proposed_answer": proposed,
        "answer": answer,
        "explanation": explanation,
        "image_ref": q.get("merkiId") or code_in_text(q["spurning"]),
        "source": q["heimild"],
    }


def main():
    questions = [
        {
            "id": f"OPIN{i:02d}",
            "category": cat,
            "question": text,
            "proposed_answer": None,
            "answer": answer,
            "explanation": explanation,
            "image_ref": image,
            "source": source,
        }
        for i, (cat, text, answer, explanation, image, source) in enumerate(OFFICIAL, 1)
    ]
    bank = json.loads(MC_BANK.read_text(encoding="utf-8"))["spurningar"]
    assert DROP | set(REWRITE) | set(WRONG) <= {q["id"] for q in bank}
    questions += [from_multiple_choice(apply_review(q)) for q in bank if q["id"] not in DROP]

    OUT.write_text(json.dumps({
        "lysing": "Íslenskar rétt/rangt-spurningar. Búið til af src/backend/build_questions_is.py; breytið þar.",
        "fjoldi": len(questions),
        "spurningar": questions,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    true_count = sum(q["answer"] for q in questions)
    print(f"Wrote {len(questions)} questions to {OUT} ({true_count} rétt, {len(questions) - true_count} rangt)")


if __name__ == "__main__":
    main()
