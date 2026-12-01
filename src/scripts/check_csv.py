#!/usr/bin/env python3
from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import csv

with open(DATA_DIR / "icelandic_driving_theory_sample_questions.csv") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    print(f'CSV questions: {len(rows)}')
    for r in rows:
        print(f'  {r["category"]}: {r["question"][:50]}...')