# For each footprint present in 2020: the first Wayback release in which it is gone.
import json
exec(open('change.py').read().split("REL={")[0])
SEQ=[('20753','2020-11-18'),('26083','2022-02-02'),('44988','2022-10-12'),('45134','2022-12-14'),('17632','2023-08-10'),('12457','2023-11-01'),('20337','2024-09-19'),('56450','2024-10-10'),('52304','2025-09-04'),('3692','2026-11-18')]
with cf.ThreadPoolExecutor(32) as ex: bad=[b for b in ex.map(fetch,[(rel,t) for rel,_ in SEQ for t in need]) if b]
print('failed',len(bad))
src=open('change.py').read()
exec(src[src.index('cache={}'):src.index('out=[]')])
T=28
ch={c['id']:c for c in json.load(open('change.json'))}
res={}
for r in rows:
  c=ch[r['id']]
  if c['old'] is None or c['old']<=T: continue   # unscored or never visible
  seq=[score(rel,r)[0] for rel,_ in SEQ]
  # gone from the first release after which it never comes back; None = tile failed, not absence
  gone=None
  for i in range(len(SEQ)):
    if seq[i] is not None and seq[i]<=T and all(s is None or s<=T for s in seq[i:]): gone=SEQ[i][1]; break
  res[r['id']]={'gone':gone,'seq':[None if s is None else round(s) for s in seq]}
json.dump(res,open('when.json','w'))
import collections
print(collections.Counter((ch[k]['village'],v['gone']) for k,v in res.items()))
