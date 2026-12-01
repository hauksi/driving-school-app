#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Endurbyggir data/questions.js og data/signs.js úr gagnaskrám driving-db.

Keyrt úr þessari möppu:  python3 build_data.py

Uppspretta (raunveruleiki):
  ../driving-db/questions.json                          spurningabanki (task 2)
  ../driving-db/islensk-umferdarmerki-og-reglur.json    merki/reglur (task 1)

Úttak:
  data/questions.js   window.OKUPROF_QUESTIONS = {...}
  data/signs.js       window.OKUPROF_SIGNS     = {...}

Gögnin eru felld inn sem JS-glugga (ekki fetch) svo hægt sé að opna index.html
beint af diski (file://) án vefþjóns. Ef uppsprettuskrár vantar er núverandi
data/-skrám haldið óbreyttum og skrifuð aðvörun.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.abspath(os.path.join(HERE, os.pardir))
OUT = os.path.join(HERE, "data")

QUESTIONS_SRC = os.path.join(SRC, "driving-db", "questions.json")
SIGNS_SRC = os.path.join(SRC, "driving-db", "islensk-umferdarmerki-og-reglur.json")

BANNER = "/* Sjálfvirkt búið til af build_data.py — breyta skal uppsprettunni í driving-db/. */\n"


def dump(rel_name, global_name, obj):
    path = os.path.join(OUT, rel_name)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(BANNER)
        f.write("window.%s = " % global_name)
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")
    os.replace(tmp, path)
    return path, os.path.getsize(path)


def main():
    os.makedirs(OUT, exist_ok=True)
    missing = [p for p in (QUESTIONS_SRC, SIGNS_SRC) if not os.path.isfile(p)]
    if missing:
        print("ADVORUN: uppsprettuskrár vantar, data/-skrám haldið óbreyttum:")
        for p in missing:
            print("  -", p)
        return 1

    questions = json.load(open(QUESTIONS_SRC, encoding="utf-8"))
    signs = json.load(open(SIGNS_SRC, encoding="utf-8"))

    qs = questions.get("spurningar") or []
    signs_list = signs.get("faerslur") or []
    if not qs:
        print("ADVORUN: engar spurningar í uppsprettu, hætti.")
        return 1

    # Frumstillingarpróf svo við skrifum ekki bilað gögn í appið.
    for q in qs:
        for key in ("id", "flokkur", "spurning", "valkostir", "rétturIndex", "skýring"):
            if key not in q:
                raise SystemExit("spurning %r vantar reit %r" % (q.get("id"), key))
        if not (0 <= q["rétturIndex"] < len(q["valkostir"])):
            raise SystemExit("spurning %r: rétturIndex er utan marka" % q.get("id"))
        mid = q.get("merkiId")
        if mid and not any(s.get("id") == mid for s in signs_list):
            raise SystemExit("spurning %r vísar í óþekkt merkiId %r" % (q.get("id"), mid))

    p1, n1 = dump("questions.js", "OKUPROF_QUESTIONS", questions)
    p2, n2 = dump("signs.js", "OKUPROF_SIGNS", signs)

    print("skrifað: %s (%d bæti)" % (p1, n1))
    print("skrifað: %s (%d bæti)" % (p2, n2))
    print("spurningar: %d, merki/reglur: %d" % (len(qs), len(signs_list)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
