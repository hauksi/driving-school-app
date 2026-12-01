import json
with open('/tmp/token.json') as f:
    d = json.load(f)
print(d['access_token'])