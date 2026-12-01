import json
with open('/tmp/openapi.json') as f:
    d = json.load(f)
for p in d['paths']:
    for m in d['paths'][p]:
        if m != 'parameters':
            print(f'{m.upper()} {p}')