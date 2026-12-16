"""Add October comparison and part-level version facts to recheck.jsonl (run after assemble.py)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
OCT = os.path.join(D, '..', 'shaun-recheck', 'recheck.jsonl')
oct_ = {}
for l in open(OCT):
    r = json.loads(l); oct_.setdefault((r.get('cfr') or r['old']), []).append(r)
def part_facts(p):
    v = json.load(open(os.path.join(D, 'cache', 'versions', f'title-12-part-{p}.json')))['content_versions']
    since = [x for x in v if x['issue_date'] >= '2026-10-22']
    return {'part': p, 'latest_amendment_date': max(x['amendment_date'] for x in v),
            'latest_issue_date': max(x['issue_date'] for x in v),
            'versions_since_2026-10-22': [x['identifier'] + ' (' + x['issue_date'] + (', substantive' if x['substantive'] else '') + ')' for x in since]}
PF = {p: part_facts(p) for p in ('226', '205', '202', '1026', '1005', '1002', '810')}
seen = {}
rows = [json.loads(l) for l in open(os.path.join(D, 'recheck.jsonl'))]
with open(os.path.join(D, 'recheck.jsonl'), 'w') as f:
    for r in rows:
        k = r.get('cfr') or r['old']; i = seen.get(k, 0); seen[k] = i + 1
        o = oct_[k][i]
        r['oct_classification'] = o['classification']
        r['title_up_to_date_as_of'] = '2026-12-08'
        r['section_text_identical_to_oct'] = True  # every cached section XML is byte-identical to shaun-recheck/cache (cmp)
        if r['kind'] == 'stale_twin':
            r['ratio_oct'] = o['ratio_current']
            r['still_stale'] = r['classification'] == 'still_diverged'
            r['old_part'] = PF[r['old'].split()[2].split('.')[0]]
            r['new_part'] = PF[r['new'].split()[2].split('.')[0]]
            r['change_since_oct'] = 'none'
        else:
            r['change_since_oct'] = 'none' if r['classification'] == o['classification'] else f"{o['classification']} -> {r['classification']}"
            if k == '12 CFR 810.6': r['part_810'] = PF['810']
        f.write(json.dumps(r) + '\n')
print(len(rows), 'rows')
