#!/usr/bin/env python3
"""Kontrola planu PepSafe z zapisanego wyniku getScheduledPosts (JSON).
Uzycie: python3 tools/plan-check.py plik.json [plik2.json ...]  -> kod 1 = sa braki."""
import json,sys,collections,re
DRUG=re.compile(r'glp|wegovy|ozempic|semaglut|tirzep|mounjaro|zepbound|exenatid|liraglut|weight ?loss|💉',re.I)
posts=[]
for f in sys.argv[1:]:
    d=json.load(open(f)); posts+=d.get('data',d)
bad=[];day=collections.defaultdict(lambda:{'fbcard':[],'igcard':[],'tt':0,'ads':[]})
for p in posts:
    if p.get('draft'): continue
    dt=p['publicationDate']['dateTime'];D=dt[:10]
    nets=[x['network'] for x in p['providers']]
    for x in p['providers']:
        if x.get('status')=='ERROR': bad.append(f"{dt} ERROR {x['network']}")
    fb=(p.get('facebookData') or {}).get('type');ig=(p.get('instagramData') or {}).get('type')
    m=re.search(r'pepsafe\.info/p/([\w-]+)\.html',p.get('text',''))
    if 'guides.html' in p.get('text',''): day[D]['ads'].append(dt)
    elif m and nets==['facebook'] and fb=='POST': day[D]['fbcard'].append(m.group(1))
    elif m and nets==['instagram'] and ig=='POST': day[D]['igcard'].append(m.group(1))
    if 'tiktok' in nets:
        day[D]['tt']+=1
        if DRUG.search(p.get('text','')): bad.append(f"{dt} TikTok z lekiem: {p['text'][:50]!r}")
    if ig=='REEL' and not {'facebook','instagram','youtube'}<=set(nets): bad.append(f"{dt} rolka bez sieci: {nets}")
for D,v in sorted(day.items()):
    for c in v['fbcard']:
        if c not in v['igcard']: bad.append(f"{D} karta {c} bez IG")
    if v['tt']>2: bad.append(f"{D} TikTokow {v['tt']} (max 2)")
    if len(v['ads'])>1: bad.append(f"{D} reklam {len(v['ads'])} (max 1)")
print('\n'.join(bad) or 'OK: brak brakow');print(f"dni: {', '.join(sorted(day))}")
sys.exit(1 if bad else 0)
