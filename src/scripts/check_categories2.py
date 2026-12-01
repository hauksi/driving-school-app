from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import json

with open('/opt/data/home/git/driving-school-app/data/icelandic_driving_theory_test.json') as f:
    data = json.load(f)

json_question_categories = [cat['category'] for cat in data['question_categories']]
print("JSON question_categories (expected):")
for cat in data['question_categories']:
    print(f"  {cat['category']}: {cat['question_count']} questions")

print("\nJSON sample_questions categories:")
sample_cats = set()
for q in data['sample_questions']:
    sample_cats.add(q['category'])
for c in sorted(sample_cats):
    print(f"  {c}")

print("\nMismatch: sample_questions categories vs question_categories:")
for c in sorted(sample_cats):
    if c not in json_question_categories:
        print(f"  {c} - NOT IN question_categories")

print("\nquestion_categories not in sample_questions:")
for cat in json_question_categories:
    if cat not in sample_cats:
        print(f"  {cat} - NO sample questions")