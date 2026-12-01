from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import sys, json
with open('/opt/data/home/git/driving-school-app/data/icelandic_driving_theory_test.json') as f:
    data = json.load(f)
total = sum(c['question_count'] for c in data['question_categories'])
print(f'Expected total questions: {total}')
for c in data['question_categories']:
    print(f'  {c["category"]}: {c["question_count"]}')