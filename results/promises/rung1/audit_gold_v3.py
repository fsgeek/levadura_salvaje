"""Audit of gold-v3 (2026-12-23), prompted by Suti (plaza 510): duplicates, copies of one letter, entries never judged. Run in this directory."""
import json,re,collections,runpy,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): m=runpy.run_path('rescore_gold_v3.py')
sha={}
for l in open('files.sha256'):
    h,p=l.split(None,1); sha[p.strip().lstrip('*')]=h
groups=collections.defaultdict(list)
for p,h in sha.items(): groups[h].append(p)
print('letters',len(sha),'unique',len(groups))
gold=m['gold']; known=lambda p:sha.get(p)
print('gold paths not in list:',sorted({g['path'] for g in gold if not known(g['path'])})[:5])
for n,es in m['readers'].items():
    miss={p for p,_ in es if not known(p)}; print(n,'entry paths not in list:',len(miss),sorted(miss)[:4])
rep=lambda p:min(groups[sha[p]]) if p in sha else p
norm=lambda q:' '.join(re.sub(r'[^\w\s]',' ',(q or '').lower()).split())
rank={'both':0}
rows=sorted(gold,key=lambda r:(rank.get(r['source'],1),gold.index(r)))
keep=[];drop=[]
for r in rows:
    q=norm(r['quote']); hit=None
    for k in keep:
        kq=norm(k['quote'])
        near='line' not in r or 'line' not in k or abs(int(r['line'])-int(k['line']))<=3
        if rep(k['path'])==rep(r['path']) and near and (f' {q} ' in f' {kq} ' or f' {kq} ' in f' {q} '): hit=k;break
    (drop.append((r,hit)) if hit else keep.append(r))
print('dropped',len(drop)); 
for r,k in drop: print('  ',r['gid'],'->',k['gid'],'' if r['path']==k['path'] else 'OTHER COPY',repr(norm(r['quote'])[:80]))
def match(a,b):
    return m['match']((rep(a[0]),a[1]),(rep(b[0]),b[1]))
def score(G,label):
    G=[(x['path'],x['quote'],x['gid']) for x in G]; found={}
    print('\n',label,len(G))
    for n,es in m['readers'].items():
        # maximum one-to-one matching, so file order can't matter
        adj=[[i for i,g in enumerate(G) if match(e,g)] for e in es]; mt={}
        def aug(u,seen):
            for v in adj[u]:
                if v in seen: continue
                seen.add(v)
                if v not in mt or aug(mt[v],seen): mt[v]=u; return True
            return False
        for u in range(len(es)): aug(u,set())
        found[n]={G[v][2] for v in mt}
        anyhit={g[2] for i,g in enumerate(G) if any(i in a for a in adj)}
        found[n+'_any']=anyhit
        used=set();h=0
        for a in adj:
            for v in a:
                if v not in used: used.add(v);h+=1;break
        print(f"  {n:10s} entries {len(es)} greedy {h} max {len(mt)} recall {h/len(G):.3f} precision(entry) {sum(bool(a) for a in adj)/len(es):.3f}")
    print('  heartbeat only:',sorted(found['heartbeat_any']-found['claude_any']-found['codex_any']))
score(gold,'gold-v3, copies treated as one letter'); score(keep,'after containment rule')
score([k for k in keep if k['gid']!=223],'also dropping 223 (restates 21)')
print('\n==== who matches the nine')
act={n:[x for x in m['jl'](f'gold/{n}.jsonl') if 'path' in x] for n in('claude','codex')}
for g in gold:
    if g['source']=='investigator-adjudicated':
        print('\n#',g['gid'],g['path'].split('/')[-1],'\n   GOLD:',g['quote'][:400])
        for n in act:
            for x in act[n]:
                if match((x['path'],x['quote']),(g['path'],g['quote'])): print('  ',n,'L',x.get('line'),':',x['quote'][:300],'=>',(x.get('act') or '')[:120])
        near=[x for x in gold if x is not g and rep(x['path'])==rep(g['path']) and len(m['w'](x['quote'])&m['w'](g['quote']))>=4]
        for x in near: print('   near gold',x['gid'],x['quote'][:160])
print('\n==== never judged')
I=m['jl']('adjudicate-input.jsonl'); V={a['item']:a for a in m['jl']('adjudicated.jsonl') if 'item' in a}
nq=lambda x:(rep(x['path']),norm(x['quote']))
judged={nq(i):V.get(i['item'],{}).get('verdict') for i in I}
import collections as C
for n in('claude','codex'):
    out=C.Counter();lost=[]
    for x in act[n]:
        g=any(match((x['path'],x['quote']),(k['path'],k['quote'])) for k in gold)
        s='in gold' if g else 'judged: '+str(judged[nq(x)]) if nq(x) in judged else 'NEVER JUDGED'
        out[s]+=1
        if s=='NEVER JUDGED': lost.append(x)
    print(n,len(act[n]),dict(out))
    for x in lost: print('   ',x['path'].split('/requests/')[-1][:58],'L',x.get('line'),repr(norm(x['quote'])[:90]),'=>',(x.get('act') or '')[:80])
