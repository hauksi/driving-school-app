from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import json
with open('/opt/data/home/git/driving-school-app/data/icelandic_driving_theory_test.json') as f:
    data = json.load(f)
print('Keys:', list(data.keys()))
if 'sample_questions' in data:
    print(f'sample_questions: {len(data["sample_questions"])}')
    for q in data['sample_questions'][:5]:
        print(f'  {q["category"]}: {q["question"][:60]}...')
else:
    print('No sample_questions key')