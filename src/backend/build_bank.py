#!/usr/bin/env python3
"""Build the curated Icelandic driving-theory question bank.

Every question is a true/false (rétt/rangt) statement grounded in the official
source material already compiled in this repository
(``icelandic_driving_theory_test.json`` -> Samgöngustofa / Regulation 250/2024,
``key_icelandic_rules``, ``test_structure``, ``speed_limits``,
``licensing_process``, and the official road-sign catalogue).

Each entry carries a ``source`` reference so the claim can be traced back to the
official material. The per-category totals match the "declared" counts in the
spec (``question_categories[].question_count``) so declared == actual.
"""
import json
from collections import Counter
from pathlib import Path

# This script lives in <repo>/src/backend/, the data files in <repo>/data/.
REPO = Path(__file__).resolve().parents[2]
DATA_DIR = REPO / "data"
SPEC_JSON = DATA_DIR / "icelandic_driving_theory_test.json"
SAMPLE_CSV = DATA_DIR / "icelandic_driving_theory_sample_questions.csv"

DECLARED = {
    "Traffic signs 1": 12,
    "Traffic signs 2": 6,
    "Right of way: Traffic lights and police traffic management": 4,
    "Right of way: Intersections, right-hand rule, priority signs": 4,
    "Stopping and parking": 2,
    "Crosswalks, vulnerable road users, cautions": 2,
    "Driving licenses and public administration": 3,
    "Vehicles and environmental aspects": 3,
    "Light and signal use": 2,
    "Speed and stopping distance": 2,
    "Human factors": 4,
    "General driving habits": 4,
    "First aid": 2,
}

# (question, answer, explanation, source)
Q = []
C1 = "Traffic signs 1"
# Sign codes below are the official Regulation 250/2024 codes (gr. 8, 11, 14, 17).
Q += [
    ("A red-bordered triangle showing a single bend to the right (warning sign 100.1) warns of a dangerous bend to the right ahead.", True,
     "Sign 100.1 is a warning sign (100-series) meaning 'dangerous bend right'.", "Regulation 250/2024 warning sign 100.1 ('Hættuleg beygja')"),
    ("The STOP sign (priority sign 204) only requires you to slow down; you do not have to come to a complete stop.", False,
     "The STOP sign requires a complete stop and giving way.", "Regulation 250/2024 priority sign 204 ('Stöðvunarskylda' — must come to a complete stop and give way)"),
    ("A red-bordered triangle with the symbol '!' (sign 156, 'other danger') warns of a danger for which no specific sign exists.", True,
     "Sign 156 flags a danger without a specific symbol.", "Regulation 250/2024 warning sign 156 ('Önnur hætta')"),
    ("Priority sign 206 ('Aðalbraut') tells the driver they are on a priority road and have priority over crossing traffic.", True,
     "206 marks a priority road.", "Regulation 250/2024 priority sign 206 ('Aðalbraut')"),
    ("The Give-Way sign 202 ('Biðskylda') means you have priority over traffic on the intersecting road.", False,
     "Give-Way means you must yield to traffic on the intersecting road.", "Regulation 250/2024 priority sign 202 ('Biðskylda')"),
    ("Prohibitory sign 306.0 ('all traffic prohibited') means no vehicle of any kind is permitted to enter.", True,
     "306.0 closes the road to all vehicles.", "Regulation 250/2024 prohibitory sign 306.0 ('Allur akstur bannaður')"),
    ("Prohibitory sign 370 ('no stopping') prohibits a vehicle from stopping, even briefly.", True,
     "370 bans stopping altogether.", "Regulation 250/2024 prohibitory sign 370 ('Bannað að stöðva ökutæki')"),
    ("Prohibitory sign 372 ('no parking') also prohibits stopping briefly to set down or pick up a passenger.", False,
     "A no-parking sign still permits brief stops; it is the no-stopping sign (370) that bans even brief stops.", "Regulation 250/2024 prohibitory signs 370 vs 372"),
    ("Prohibitory sign 334 ('no overtaking') prohibits overtaking for all vehicles.", True,
     "334 bans overtaking of motor vehicles.", "Regulation 250/2024 prohibitory sign 334 ('Framúrakstur bannaður')"),
    ("Mandatory sign 402 ('Akstursstefnumerki') requires the driver to continue straight ahead.", True,
     "402 is the mandatory direction-of-travel sign.", "Regulation 250/2024 mandatory sign 402 ('Akstursstefnumerki')"),
    ("Prohibitory sign 330 ('Beygja bönnuð') prohibits turning right at the junction.", True,
     "330 is the 'no turn' sign; the direction prohibited is shown by the symbol.", "Regulation 250/2024 prohibitory sign 330 ('Beygja bönnuð')"),
    ("Warning sign 116.1 ('slippery road') belongs to the prohibitory series, so a driver is forbidden to enter the road.", False,
     "116.1 is a warning sign, not a prohibition; it warns the road may be slippery.", "Regulation 250/2024 warning sign 116.1 ('Sleipur vegur')"),
]

C2 = "Traffic signs 2"
# Codes per Regulation 250/2024: these are 500-series special-regulation signs,
# not 600-series information signs (gr. 19 and 25).
Q += [
    ("Special-regulation sign 516 ('Gangbraut') marks a pedestrian crossing (zebra crossing).", True,
     "516 identifies a marked pedestrian crossing.", "Regulation 250/2024 special-regulation sign 516 ('Gangbraut')"),
    ("Service sign 760 (emergency services) points drivers to first aid, a hospital, a pharmacy and the police.", True,
     "760 groups emergency-service facilities: first aid, health centre, pharmacy, police, emergency telephone, fire extinguisher and emergency shelter.", "Regulation 250/2024 service sign 760 ('Þjónustumerki neyðarþjónustu')"),
    ("Special-regulation sign 544 ('Þéttbýli', built-up area) indicates that the general urban speed limit of 50 km/h applies.", True,
     "Entering a built-up area sets the default 50 km/h limit.", "Regulation 250/2024 special-regulation sign 544 ('Þéttbýli'); speed_limits.urban_kmh=50"),
    ("Special-regulation sign 540 ('Vistgata', living street) indicates a street where traffic may drive at up to 50 km/h.", False,
     "A living street / home zone has a 15 km/h limit with pedestrian priority.", "Regulation 250/2024 special-regulation sign 540 ('Vistgata'); speed_limits.living_street_kmh=15"),
    ("Special-regulation sign 526 ('Einstefna') indicates a one-way street.", True,
     "526 marks a one-way street.", "Regulation 250/2024 special-regulation sign 526 ('Einstefna')"),
    ("A blue rectangular sign with a white 'P' means that parking is prohibited.", False,
     "A blue 'P' sign indicates parking is permitted; prohibition would be a red-bordered sign.", "Regulation 250/2024 special-regulation sign 552.1 ('Bifreiðastæði')"),
]

C3 = "Right of way: Traffic lights and police traffic management"
Q += [
    ("Hand signals given by a police officer directing traffic override traffic lights and road signs.", True,
     "Directions from a police officer control traffic and take priority over signals and signs.", "Icelandic traffic law and Regulation 250/2024 art. 45 (police traffic control overrides signals and signs)"),
    ("A steady amber (yellow) traffic light means you should speed up to clear the junction.", False,
     "Amber means stop, unless it is unsafe to do so.", "Icelandic traffic law: amber = stop unless unsafe"),
    ("A green traffic light means you may proceed, but you must still give way to pedestrians on a crossing.", True,
     "Green permits you to go, but yielding to pedestrians remains obligatory.", "Icelandic traffic law: yielding to pedestrians at crossings"),
    ("A flashing red traffic light has the same meaning as a normal red light — you must stop.", True,
     "Flashing red means stop and proceed only when clear, like a stop sign.", "Icelandic traffic law: flashing red = stop"),
]

C4 = "Right of way: Intersections, right-hand rule, priority signs"
Q += [
    ("At an unmarked intersection the right-hand rule applies: you must give way to traffic approaching from your right.", True,
     "The right-hand rule governs unmarked intersections in Iceland.", "Icelandic traffic law: right-hand rule; key_icelandic_rules 'Drive on the right'"),
    ("Drivers entering a roundabout have priority over traffic already driving in the roundabout.", False,
     "Traffic already in the roundabout has priority; entering traffic must yield.", "Icelandic traffic law: roundabout priority to circulating traffic"),
    ("When you intend to turn left at an intersection you must give way to oncoming traffic travelling straight ahead.", True,
     "Left-turning traffic yields to oncoming through traffic.", "Icelandic traffic law: left-turn yielding"),
    ("At a T-junction, traffic on the through road has priority over traffic emerging from the side road.", True,
     "Traffic on the continuous/through road has priority.", "Icelandic traffic law: priority on the through road"),
]

C5 = "Stopping and parking"
Q += [
    ("In general, you are allowed to stop to let passengers out at a junction.", False,
     "Stopping at junctions obstructs visibility and traffic flow and is prohibited.", "Icelandic traffic law: no stopping at junctions"),
    ("In general, you are allowed to stop briefly to set down passengers in front of a garage entrance, unless signs say otherwise.", True,
     "Brief passenger drop-off is permitted unless signed otherwise.", "Icelandic traffic law: brief stopping for passenger drop-off"),
]

C6 = "Crosswalks, vulnerable road users, cautions"
Q += [
    ("You must give way to pedestrians who are on a marked crossing or clearly about to step onto it.", True,
     "Drivers must yield to pedestrians at crossings.", "Icelandic traffic law: crosswalk priority"),
    ("Extra caution around vulnerable road users is only required at marked crossings and traffic lights.", False,
     "Caution is required around vulnerable road users (pedestrians, cyclists, riders) at all times.", "Icelandic traffic law: duty of care; key_icelandic_rules 'Sheep/livestock ... extra caution'"),
]

C7 = "Driving licenses and public administration"
Q += [
    ("A permanent driving licence requires a clean record with no penalty points for the preceding 12 months.", True,
     "A clean 12-month record is required for a permanent licence.", "licensing_process step_7"),
    ("A passed Icelandic theory-test result is valid for 12 months.", True,
     "Since Regulation 568/2026 a passed theory test is valid for 12 months.", "recent_changes 2026-05-31; test_structure.theory_test_validity_months=12"),
    ("A person holding only a study permit (námssheimild) may drive alone without a licensed instructor.", False,
     "A study permit requires supervised driving with a licensed instructor.", "licensing_process steps 1-3"),
]

C8 = "Vehicles and environmental aspects"
Q += [
    ("The vehicle registration certificate states the maximum permitted cargo/load weight.", True,
     "The registration certificate lists the maximum permitted load.", "sample/spec: registration certificate information"),
    ("Headlights are only required when driving after dark.", False,
     "Headlights are mandatory 24 hours a day in Iceland, day and night.", "key_icelandic_rules 'Headlights mandatory 24/7'"),
    ("Driving off-road outside marked tracks is prohibited in Iceland.", True,
     "Off-road driving is strictly prohibited and heavily fined.", "key_icelandic_rules 'Off-road driving strictly prohibited'"),
]

C9 = "Light and signal use"
Q += [
    ("You must signal with your indicator before leaving a roundabout.", True,
     "You must indicate before exiting a roundabout.", "Icelandic traffic law: roundabout signalling"),
    ("When meeting oncoming traffic at night you may keep your full-beam headlights on until you are level with the other vehicle.", False,
     "You must dip to low beam roughly 200-300 m before meeting oncoming traffic.", "Light and signal use: dip beams 200-300 m"),
]

C10 = "Speed and stopping distance"
Q += [
    ("The general speed limit in urban areas in Iceland is 50 km/h.", True,
     "Urban/built-up areas have a 50 km/h default limit.", "speed_limits.urban_kmh=50"),
    ("Braking distance is shorter on a wet road than on a dry road.", False,
     "Braking distance increases on wet or slippery roads.", "Icelandic traffic law: stopping distance factors"),
]

C11 = "Human factors"
Q += [
    ("Most traffic accidents are caused by vehicle malfunctions.", False,
     "Most accidents are caused by human error, not vehicle faults.", "Human factors: human error dominates"),
    ("The blood alcohol limit for driving in Iceland is 0.02%.", True,
     "Iceland's legal BAC limit is 0.02%.", "key_icelandic_rules 'Blood alcohol limit: 0.02% BAC'"),
    ("Fatigue and tiredness increase a driver's reaction time.", True,
     "Tiredness slows reaction and impairs judgement.", "Human factors: fatigue"),
    ("Using a hand-held mobile phone while driving is allowed as long as you drive slowly.", False,
     "Hand-held phone use while driving is prohibited.", "key_icelandic_rules 'Mobile phone use while driving prohibited'"),
]

C12 = "General driving habits"
Q += [
    ("The horn may be used to reprimand other drivers who break traffic rules.", False,
     "The horn is only for warning of danger, never to reprimand.", "General driving habits: horn usage rules"),
    ("Traffic already in a roundabout has priority over entering traffic.", True,
     "Circulating traffic in a roundabout has priority.", "General driving habits: roundabout priority"),
    ("On a single-lane bridge the driver who arrives first has priority.", True,
     "On a single-lane bridge the first to arrive has priority.", "key_icelandic_rules 'Single-lane bridges: first to arrive has priority'"),
    ("In Iceland you drive on the left-hand side of the road.", False,
     "Traffic drives on the right in Iceland.", "key_icelandic_rules 'Drive on the right'"),
]

C13 = "First aid"
Q += [
    ("Arterial bleeding is best controlled by applying firm direct pressure to the wound.", True,
     "Direct pressure is the primary way to control arterial bleeding.", "First aid: arterial bleeding"),
    ("The first person to arrive at an accident scene must first make sure the scene is safe.", True,
     "Scene safety comes first to prevent further casualties.", "First aid: scene safety"),
]

# Road-sign pictures (src/frontend/public/signs/<code>.jpg), by question index.
IMAGE_REFS = {
    0: "100.1", 1: "204", 2: "156", 3: "206", 4: "202", 5: "306.0", 6: "370",
    7: "372", 8: "334", 9: "402.3", 10: "330.1", 11: "116.1", 12: "516.1",
    13: "760.1", 14: "544", 15: "540", 16: "526", 17: "552.1",
}

# --- sanity checks -----------------------------------------------------------
assert len(Q) == 50, len(Q)

questions = []
# Questions were appended sequentially in category order; align each with its category.
cats_seq = ([C1] * 12 + [C2] * 6 + [C3] * 4 + [C4] * 4 + [C5] * 2 + [C6] * 2 +
            [C7] * 3 + [C8] * 3 + [C9] * 2 + [C10] * 2 + [C11] * 4 + [C12] * 4 + [C13] * 2)
assert len(cats_seq) == len(Q)
counts = Counter(cats_seq)
assert counts == Counter(DECLARED), (counts, DECLARED)
for idx, ((question, answer, explanation, source), cat) in enumerate(zip(Q, cats_seq)):
    questions.append({
        "category": cat,
        "question": question,
        "image_ref": IMAGE_REFS.get(idx),
        "answer": answer,
        "explanation": explanation,
        "source": source,
    })

# --- write back into the single spec/data file (keeps declared == actual) ----
spec = json.loads(SPEC_JSON.read_text(encoding="utf-8"))
spec["sample_questions"] = questions
spec.setdefault("meta", {})["question_bank_note"] = (
    "sample_questions holds the full curated question bank (50 items) that is seeded into the "
    "database. Per-category counts match question_categories[].question_count (declared == actual). "
    "Each item carries a 'source' citation to official material."
)
SPEC_JSON.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# --- regenerate the CSV sample export so it is consistent (and properly quoted) ---
import csv
with SAMPLE_CSV.open("w", encoding="utf-8", newline="") as fh:
    writer = csv.DictWriter(fh, fieldnames=["category", "question", "image_ref", "answer", "explanation", "source"])
    writer.writeheader()
    for q in questions:
        writer.writerow({
            "category": q["category"],
            "question": q["question"],
            "image_ref": q["image_ref"] if q["image_ref"] else "N/A",
            "answer": "true" if q["answer"] else "false",
            "explanation": q["explanation"],
            "source": q["source"],
        })

print(f"Wrote {len(questions)} questions into {SPEC_JSON.name} and {SAMPLE_CSV.name}")
print("counts:", dict(counts))
