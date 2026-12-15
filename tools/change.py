import csv,json,math,os,urllib.request,concurrent.futures as cf
import numpy as np
from PIL import Image, ImageDraw
Z=17; N=2**Z
WB="https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/%s/%d/%d/%d"
def px(lon,lat): return (lon+180)/360*N*256, (1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*N*256
rows=[r for r in csv.DictReader(open('vill.csv')) if r['village']]
for r in rows:
  g=json.loads(r['g']); ring=g['coordinates'][0] if g['type']=='Polygon' else g['coordinates'][0][0]
  r['px']=[px(*c) for c in ring]
need=set()
for r in rows:
  for x,y in r['px']: 
    for dx in (-12,0,12):
      for dy in (-12,0,12): need.add((int((x+dx)//256),int((y+dy)//256)))
os.makedirs('z17',exist_ok=True)
def fetch(a):
  rel,(x,y)=a; f=f'z17/{rel}_{x}_{y}.jpg'
  if not os.path.exists(f):
    try: open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(WB%(rel,Z,y,x),headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
    except Exception as e: return a
REL={'old':'21485','new':'3692'}
with cf.ThreadPoolExecutor(32) as ex: bad=[b for b in ex.map(fetch,[(rel,t) for rel in REL.values() for t in need]) if b]
print('tiles',len(need),'failed',len(bad))
cache={}
def tileimg(rel,x,y):
  k=(rel,x,y)
  if k not in cache:
    try: cache[k]=np.asarray(Image.open(f'z17/{rel}_{x}_{y}.jpg').convert('RGB'),dtype=float)
    except Exception: cache[k]=np.full((256,256,3),np.nan)   # missing tile: no data, never black
  return cache[k]
def patch(rel,x0,y0,w,h):
  out=np.full((h,w,3),np.nan)
  for ty in range(y0//256,(y0+h)//256+1):
    for tx in range(x0//256,(x0+w)//256+1):
      t=tileimg(rel,tx,ty); ax=max(x0,tx*256); ay=max(y0,ty*256); bx=min(x0+w,tx*256+256); by=min(y0+h,ty*256+256)
      out[ay-y0:by-y0,ax-x0:bx-x0]=t[ay-ty*256:by-ty*256,ax-tx*256:bx-tx*256]
  return out
def score(rel,r):
  xs=[p[0] for p in r['px']]; ys=[p[1] for p in r['px']]; P=10
  x0=int(min(xs))-P; y0=int(min(ys))-P; w=int(max(xs))-x0+P+1; h=int(max(ys))-y0+P+1
  im=patch(rel,x0,y0,w,h)
  m=Image.new('L',(w,h)); ImageDraw.Draw(m).polygon([(x-x0,y-y0) for x,y in r['px']],fill=1)
  inside=np.asarray(m,bool)
  big=Image.new('L',(w,h)); d=ImageDraw.Draw(big); d.polygon([(x-x0,y-y0) for x,y in r['px']],fill=1,outline=1)
  from PIL import ImageFilter
  dil=np.asarray(big.filter(ImageFilter.MaxFilter(13)),bool); ring=dil&~np.asarray(big.filter(ImageFilter.MaxFilter(5)),bool)
  if inside.sum()<3 or ring.sum()<3: return 0,0
  a=im[inside]; b=im[ring]
  if np.isnan(a).any() or np.isnan(b).any(): return None,None   # touches a missing tile: unscored
  return float(np.linalg.norm(a.mean(0)-b.mean(0))), float(a.std())
def rnd(v): return None if v is None else round(v,1)
out=[]
for r in rows:
  so,to=score(REL['old'],r); sn,tn=score(REL['new'],r)
  out.append(dict(id=r['id'],village=r['village'],ds=r['ds'][:3],old=rnd(so),new=rnd(sn),told=rnd(to),tnew=rnd(tn)))
json.dump(out,open('change.json','w'))
import statistics
for v in ('khuraybah','sharma','gayal'):
  o=[x for x in out if x['village']==v]
  print(v,len(o),'old med',statistics.median(x['old'] for x in o if x['old'] is not None),'new med',statistics.median(x['new'] for x in o if x['new'] is not None))
