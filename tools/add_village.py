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
OLD, OLD_DATE = '21485', '2020-01-30'   # published before the evictions
with cf.ThreadPoolExecutor(32) as ex:
    bad = [b for b in ex.map(fetch, [(rel, t) for rel in [OLD] + [r for r, _ in SEQ] for t in need]) if b]
print('tiles failed', len(bad))

out = [b for b in json.load(open(DATA)) if b['v'] != VILLAGE]
counts = {}
for r in rows:
    old = score(OLD, r)[0]
    seen = gone = None
    if old is None or old <= T:
        # Not visible before the evictions, or its tile failed: no judgment.
        kind = 'unclear'
    else:
        # None = that picture's tile failed: missing data, not absence.
        seq = [score(rel, r)[0] for rel, _ in SEQ]
        for i in range(len(SEQ)):
            # First absent: below T here and in every later picture that has data.
            if seq[i] is not None and seq[i] <= T and all(x is None or x <= T for x in seq[i:]):
                gone = SEQ[i][1]
                break
        # Last visible: the latest picture before that in which it stands out.
        upto = SEQ.index(next(q for q in SEQ if q[1] == gone)) if gone else len(SEQ)
        seen = next((SEQ[i][1] for i in reversed(range(upto)) if seq[i] is not None and seq[i] > T), OLD_DATE)
        kind = 'erased' if gone else 'standing'
    g = json.loads(r['g'])
    ring = g['coordinates'][0] if g['type'] == 'Polygon' else g['coordinates'][0][0]
    b = {'v': VILLAGE, 'k': kind, 'src': 'osm' if r['ds'].startswith('Open') else 'ms', 'p': [round(c, 6) for pt in ring for c in pt]}
    if gone:
        b['seen'], b['gone'] = seen, gone   # last visible, first absent
    out.append(b)
    counts[kind] = counts.get(kind, 0) + 1
json.dump(out, open(DATA, 'w'), separators=(',', ':'))
print(VILLAGE, counts)
