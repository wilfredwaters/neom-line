# Add one village's buildings to data/buildings.json, judged the same way as
# the first three (see README): each footprint against Esri Wayback pictures.
#
# Run from a work folder holding vill.csv (Overture buildings, a `village`
# column; see fetch_buildings.sql). Tiles are cached in z17/ there.
#   python3 /path/to/tools/add_village.py maqna
import json, os, sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(TOOLS, '..', 'data', 'buildings.json')
VILLAGE = sys.argv[1]
T = 28                                   # contrast above this: a building stands out

# The tile fetch and the scoring, as change.py and when.py do them.
src = open(os.path.join(TOOLS, 'change.py')).read()
exec(src.split("REL={")[0])
exec(src[src.index('cache={}'):src.index('out=[]')])
SEQ = [('20753', '2020-11-18'), ('26083', '2022-02-02'), ('44988', '2022-10-12'), ('45134', '2022-12-14'), ('17632', '2023-08-10'),
       ('12457', '2023-11-01'), ('20337', '2024-09-19'), ('56450', '2024-10-10'), ('52304', '2025-09-04'), ('3692', '2026-11-18')]
OLD = '21485'                            # published 30 Jan 2020, before the evictions
with cf.ThreadPoolExecutor(32) as ex:
    bad = [b for b in ex.map(fetch, [(rel, t) for rel in [OLD] + [r for r, _ in SEQ] for t in need]) if b]
print('tiles failed', len(bad))

out = [b for b in json.load(open(DATA)) if b['v'] != VILLAGE]
counts = {}
for r in rows:
    old = score(OLD, r)[0]
    if old <= T:
        kind, gone = 'unclear', None
    else:
        seq = [score(rel, r)[0] for rel, _ in SEQ]
        # Gone from the first picture after which it never comes back.
        gone = next((SEQ[i][1] for i in range(len(SEQ)) if all(s <= T for s in seq[i:])), None)
        kind = 'erased' if gone else 'standing'
    g = json.loads(r['g'])
    ring = g['coordinates'][0] if g['type'] == 'Polygon' else g['coordinates'][0][0]
    b = {'v': VILLAGE, 'k': kind, 'src': 'osm' if r['ds'].startswith('Open') else 'ms', 'p': [round(c, 6) for pt in ring for c in pt]}
    if gone:
        b['gone'] = gone
    out.append(b)
    counts[kind] = counts.get(kind, 0) + 1
json.dump(out, open(DATA, 'w'), separators=(',', ':'))
print(VILLAGE, counts)
