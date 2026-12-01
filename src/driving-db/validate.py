# -*- coding: utf-8 -*-
import json, csv, re
d = json.load(open('islensk-umferdarmerki-og-reglur.json', encoding='utf-8'))
rows = d['faerslur']
ids = [r['id'] for r in rows]
cols = ['id', 'flokkur', 'heiti', 'lysing', 'merking', 'daemi', 'heimild']
print('Gilt JSON. Fjoldi:', len(rows), '| einstok id:', len(set(ids)))
bad = [r['id'] for r in rows if any(not str(r.get(c, '')).strip() for c in cols)]
print('Faerslur med tomum reit:', bad)
print('JSON lykill fjoldi == len:', d['fjoldi'] == len(rows))
cr = list(csv.DictReader(open('islensk-umferdarmerki-og-reglur.csv', encoding='utf-8-sig')))
print('CSV raðir:', len(cr), '| dalkar réttir:', list(cr[0].keys()) == cols)
from collections import Counter
print(Counter(r['flokkur'] for r in rows))
