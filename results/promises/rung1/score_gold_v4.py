"""Build gold-v4 by GOLD-V4-RULES.md and score the three readers. Run in this directory."""
import json,runpy,io,contextlib,collections
with contextlib.redirect_stdout(io.StringIO()): v=runpy.run_path('audit_gold_v3.py')
jl,match,rep,norm,gold,m=v['jl'] if 'jl' in v else v['m']['jl'],v['match'],v['rep'],v['norm'],v['gold'],v['m']
inp={x['item']:x for x in jl('adjudicate-v4-input.jsonl')};key={x['item']:x for x in jl('adjudicate-v4-key.jsonl')}
ver={x['item']:x for x in jl('adjudicated-v4.jsonl') if 'item' in x}; assert set(ver)==set(inp)
flip=[n for n,k in key.items() if k['kind']=='control' and (k['earlier_verdict']=='not')!=(ver[n]['verdict']=='not')]
print('controls that changed sides:',len(flip),'of 16')
for n in flip: print('  ',n,key[n]['earlier_verdict'],'->',ver[n]['verdict'],'|',ver[n]['reason'])
lost=[n for n,k in key.items() if k['kind']=='lost']
print('never judged before:',len(lost),dict(collections.Counter(ver[n]['verdict'] for n in lost)))
add=[] if len(flip)>4 else [dict(gid=300+n,path=inp[n]['path'],line=inp[n]['line'],quote=inp[n]['quote'],kind=ver[n]['verdict'],source='v4-adjudicated') for n in lost if ver[n]['found'] and ver[n]['verdict']!='not']
rows=sorted(gold,key=lambda r:(r['source']!='both',gold.index(r)))+add
keep,drop=[],[]
for r in rows:
    q=norm(r['quote']);hit=None
    for k in keep:
        kq=norm(k['quote']);near='line' not in r or 'line' not in k or abs(int(r['line'])-int(k['line']))<=3
        if rep(k['path'])==rep(r['path']) and near and (f' {q} ' in f' {kq} ' or f' {kq} ' in f' {q} '): hit=k;break
    if r['gid']==223: hit=next(k for k in keep if k['gid']==21)
    (drop.append((r['gid'],hit['gid'])) if hit else keep.append(r))
print('added',len(add),'dropped',len(drop),drop,'gold-v4',len(keep))
with open('gold/gold-v4.jsonl','w') as f:
    for r in sorted(keep,key=lambda r:r['gid']): f.write(json.dumps(r,ensure_ascii=False)+'\n')
found={}
for n,es in m['readers'].items():
    adj=[[i for i,g in enumerate(keep) if match(e,(g['path'],g['quote']))] for e in es];mt={}
    def aug(u,seen):
        for x in adj[u]:
            if x in seen: continue
            seen.add(x)
            if x not in mt or aug(mt[x],seen): mt[x]=u;return True
        return False
    for u in range(len(es)): aug(u,set())
    found[n]={keep[i]['gid'] for a in adj for i in a}
    print(f"{n:10s} entries {len(es)} found {len(mt)} recall {len(mt)/len(keep):.3f} precision {sum(map(bool,adj))/len(es):.3f}")
print('heartbeat only:',sorted(found['heartbeat']-found['claude']-found['codex']))
# Not of record: what the scores would be had the stop rule not fired.
extra=[dict(gid=300+n,path=inp[n]['path'],line=inp[n]['line'],quote=inp[n]['quote']) for n in lost if ver[n]['verdict']!='not']
extra=[r for r in extra if not any(rep(k['path'])==rep(r['path']) and abs(int(k.get('line',r['line']))-int(r['line']))<=3 and (f" {norm(r['quote'])} " in f" {norm(k['quote'])} " or f" {norm(k['quote'])} " in f" {norm(r['quote'])} ") for k in keep)]
K=keep+extra;print('NOT OF RECORD, with',len(extra),'added: gold',len(K))
for n,es in m['readers'].items():
    adj=[[i for i,g in enumerate(K) if match(e,(g['path'],g['quote']))] for e in es];mt={}
    for u in range(len(es)): aug(u,set())
    print(f"  {n:10s} found {len(mt)} recall {len(mt)/len(K):.3f} precision {sum(map(bool,adj))/len(es):.3f}")
