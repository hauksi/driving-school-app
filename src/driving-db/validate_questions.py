# -*- coding: utf-8 -*-
"""Staðfestir questions.json: gilt JSON, 200+ spurningar, skyldureitir til staðar,
3-4 valkostir, rétturIndex í bili, engir tvíteknir valkostir/spurningar, engin
tvítök, og að allar merki-tilvísanir vísi í id sem finnast í gagnagrunninum.
Keyrt:  python3 validate_questions.py
"""
import json
import sys

Q_PATH = '/opt/data/home/git/driving-db/questions.json'
DB_PATH = '/opt/data/home/git/driving-db/islensk-umferdarmerki-og-reglur.json'

with open(Q_PATH, encoding='utf-8') as f:
    doc = json.load(f)

with open(DB_PATH, encoding='utf-8') as f:
    db = json.load(f)
db_ids = {x['id'] for x in db['faerslur']}

qs = doc['spurningar']
errs = []
if len(qs) < 200:
    errs.append("Aðeins %d spurningar (krafa: >=200)" % len(qs))

ids = set()
seen_text = {}
n_mynd = 0
for q in qs:
    for k in ('id', 'flokkur', 'spurning', 'valkostir', 'rétturIndex', 'skýring', 'heimild'):
        if k not in q or q[k] in (None, '', []):
            errs.append("%s: tómur reitur %s" % (q.get('id'), k))
    if q['id'] in ids:
        errs.append("Tvítekið id: %s" % q['id'])
    ids.add(q['id'])
    if not (3 <= len(q['valkostir']) <= 4):
        errs.append("%s: %d valkostir (krafa 3-4)" % (q['id'], len(q['valkostir'])))
    if len(set(q['valkostir'])) != len(q['valkostir']):
        errs.append("%s: tvíteknir valkostir" % q['id'])
    if not isinstance(q['rétturIndex'], int) or not (0 <= q['rétturIndex'] < len(q['valkostir'])):
        errs.append("%s: rétturIndex úr bili" % q['id'])
    key = q['spurning'].strip()
    if key in seen_text:
        errs.append("Tvítekin spurning í %s og %s" % (seen_text[key], q['id']))
    seen_text[key] = q['id']
    if 'merkiId' in q:
        n_mynd += 1
        if q['merkiId'] not in db_ids:
            errs.append("%s: merkiId %s finnst ekki" % (q['id'], q['merkiId']))

if 100.0 * n_mynd / len(qs) < 20.0:
    errs.append("Aðeins %.1f%% með mynd-tilvísun (krafa: >=20%%)" % (100.0 * n_mynd / len(qs)))

print("Spurningar:", len(qs))
print("Með mynd-tilvísun:", n_mynd, "(%.1f%%)" % (100.0 * n_mynd / len(qs)))
print("Flokkar:", json.dumps(doc.get('flokkar', {}), ensure_ascii=False))
if errs:
    print("VILLUR (%d):" % len(errs))
    for e in errs:
        print(" -", e)
    sys.exit(1)
print("ALLT Í LAGI: JSON gilt, engar villur.")
