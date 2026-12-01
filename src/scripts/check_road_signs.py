#!/usr/bin/env python3
from pathlib import Path

# This script lives in <repo>/src/scripts/, the data files in <repo>/data/.
DATA_DIR = Path(__file__).resolve().parents[2] / "data"
import csv

with open(DATA_DIR / "icelandic_road_signs.csv") as f:
    reader = csv.DictReader(f)
    rows = list(reader)
    print(f'Road signs in CSV: {len(rows)}')
    series_set = set()
    for r in rows:
        series_set.add(r['series'])
    print(f'Series: {sorted(series_set)}')
    for s in sorted(series_set):
        count = sum(1 for r in rows if r['series'] == s)
        print(f'  Series {s}: {count} signs')