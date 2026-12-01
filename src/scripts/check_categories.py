from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import csv
import json

# Check CSV categories
csv_categories = set()
with open('/opt/data/home/git/driving-school-app/data/icelandic_driving_theory_sample_questions.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        csv_categories.add(row['category'])

print("CSV categories:")
for c in sorted(csv_categories):
    print(f"  {c}")

# Check JSON sample_questions categories
with open('/opt/data/home/git/driving-school-app/data/icelandic_driving_theory_test.json') as f:
    data = json.load(f)

json_categories = set()
for q in data['sample_questions']:
    json_categories.add(q['category'])

print("\nJSON sample_questions categories:")
for c in sorted(json_categories):
    print(f"  {c}")

# Check category mapping
CSV_TO_JSON_CATEGORY = {
    "Traffic signs 3 (ÖR)": "Traffic signs 2",
    "Right of way: Traffic lights and police": "Right of way: Traffic lights and police traffic management",
    "Right of way: Intersections": "Right of way: Intersections, right-hand rule, priority signs",
    "Crosswalks, vulnerable road users": "Crosswalks, vulnerable road users, cautions",
}

print("\nMapped CSV categories:")
for csv_cat in sorted(csv_categories):
    mapped = CSV_TO_JSON_CATEGORY.get(csv_cat, csv_cat)
    print(f"  {csv_cat} -> {mapped}")

# Check which JSON categories don't have CSV questions
json_cat_names = set(data['question_categories'])
for cat in data['question_categories']:
    json_cat_names.add(cat['category'])

print("\nJSON question_categories:")
for cat in data['question_categories']:
    print(f"  {cat['category']}: expected {cat['question_count']}")

print("\nCategories in JSON sample_questions but not in mapped CSV:")
for c in sorted(json_categories):
    if c not in [CSV_TO_JSON_CATEGORY.get(x, x) for x in csv_categories]:
        print(f"  {c} (no CSV questions)")