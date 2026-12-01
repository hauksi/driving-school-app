#!/usr/bin/env python3
from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import json

with open(DATA_DIR / "icelandic_driving_theory_test.json") as f:
    data = json.load(f)
print(f'Total questions in JSON: {len(data)}')
categories = set()
for q in data:
    categories.add(q.get('category', 'unknown'))
print(f'Categories: {categories}')