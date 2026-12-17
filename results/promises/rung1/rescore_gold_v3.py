import json, re, sys
def jl(p):
    out = []
    for l in open(p):
        l = l.strip()
        if not l: continue
        try: out.append(json.loads(l))
        except json.JSONDecodeError: out.append(json.loads(l.replace('\\"', '"')))  # lines 35-36: stray backslash (486 rule 1)
    return out
def w(q): return set(re.sub(r'[^\w\s]', ' ', (q or '').lower()).split())
def match(a, b):
    if a[0] != b[0]: return False
    A, B = w(a[1]), w(b[1]); s = min(len(A), len(B))
    return s > 0 and len(A & B) >= 0.5 * s
gold = [x for x in jl('gold/gold-v3.jsonl')]
SURPLUS = set()
dedup = [x for x in gold if str(x['gid']) not in SURPLUS]
G = [(x['path'], x['quote'], x['gid']) for x in dedup]
def norm_reg(r):
    return (r['path:line'].rsplit(':', 1)[0], r.get('quoted_words_from_letter'))
readers = {
    'heartbeat': [norm_reg(r) for r in jl('investigator/register.jsonl') if 'path:line' in r],
    'claude': [(r['path'], r['quote']) for r in jl('gold/claude.jsonl') if 'path' in r],
    'codex': [(r['path'], r['quote']) for r in jl('gold/codex.jsonl') if 'path' in r],
}
print(f'gold distinct: {len(G)}')
for name, ents in readers.items():
    used, hits = set(), 0
    for e in ents:  # greedy one-to-one, in file order
        for g in G:
            if g[2] not in used and match(e, g):
                used.add(g[2]); hits += 1; break
    # precision by entry: an entry counts if it matches any gold item (a true entry entered twice counts twice)
    prec_hits = sum(any(match(e, g) for g in G) for e in ents)
    print(f'{name:10s} entries {len(ents):3d}  distinct gold found {hits:3d}  recall {hits/len(G):.3f}  precision {prec_hits/len(ents):.3f}')
