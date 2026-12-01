from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import json
with open('/opt/data/home/git/driving-school-app/data/icelandic_driving_theory_test.json') as f:
    data = json.load(f)
print('Total questions in JSON:', len(data))
# Count by category
from collections import Counter
cats = Counter(q.get('category', 'Unknown') for q in data)
for cat, count in sorted(cats.items()):
    print(f'  {cat}: {count}')