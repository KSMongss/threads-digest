"""Rebuild index.html from template.html + data/accounts.json + data/days/*.json (latest 30 days)."""
import json, glob, os
here = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(here, 'template.html'), encoding='utf-8').read()
accounts = json.load(open(os.path.join(here, 'data', 'accounts.json'), encoding='utf-8'))
files = sorted(glob.glob(os.path.join(here, 'data', 'days', '*.json')), reverse=True)[:30]
days = [json.load(open(f, encoding='utf-8')) for f in files]
s = json.dumps({"accounts": accounts, "days": days}, ensure_ascii=False).replace('<', '\\u003c')
open(os.path.join(here, 'index.html'), 'w', encoding='utf-8').write(tpl.replace('/*DATA*/', s))
print(f"index.html built: {len(days)} day(s), {sum(len(d['posts']) for d in days)} posts")
