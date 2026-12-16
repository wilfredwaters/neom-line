"""A hand-check sample for the building test, made blind.

Draws a fixed random sample of footprints the test judged (no longer visible,
or still standing), in equal numbers per village, shuffles them, and makes
contact sheets: each footprint outlined in yellow, in the Esri Wayback picture
published 30 Jan 2020 (left) and 18 Nov 2026 (right), at zoom 17, the
pictures the test scored (the 2020 release has no zoom 18), enlarged four times. A person marks each pair without seeing the test's
verdict, which is written apart, to sample_key.csv.

  uv run --with pillow python tools/validate_sample.py OUT_DIR [TILE_DIR]

Writes OUT_DIR/sheet-N.png, OUT_DIR/sample_key.csv (sample no, building
index, village, verdict). Tiles are read from TILE_DIR (default OUT_DIR/z17),
fetching any that are missing.
"""
import csv, json, math, os, random, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
Z = 17                                    # the zoom the test used
WB = 'https://wayback.maptiles.arcgis.com/arcgis/rest/services/World_Imagery/WMTS/1.0.0/default028mm/MapServer/tile/%s/%d/%d/%d'
BEFORE, AFTER = '21485', '3692'           # published 30 Jan 2020 and 18 Nov 2026
PER_VILLAGE = {'erased': 12, 'standing': 8}  # per village: 36 gone, 24 standing
VILLAGES = ['khuraybah', 'sharma', 'gayal']
SEED = 2026
CROP, SCALE, PER_SHEET, COLS = 40, 4, 20, 4


def px(lon, lat):
    n = 2 ** Z * 256
    return (lon + 180) / 360 * n, (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n


def tile(out, rel, x, y):
    f = TILES / f'{rel}_{x}_{y}.jpg'
    if not f.exists():
        req = urllib.request.Request(WB % (rel, Z, y, x), headers={'User-Agent': 'Mozilla/5.0'})
        f.write_bytes(urllib.request.urlopen(req, timeout=60).read())
    return f


def crop(out, rel, cx, cy):
    """CROP x CROP pixels centered on (cx, cy), from as many tiles as it spans."""
    x0, y0 = int(cx) - CROP // 2, int(cy) - CROP // 2
    im = Image.new('RGB', (CROP, CROP), (255, 0, 255))   # magenta: a tile that did not load
    for ty in range(y0 // 256, (y0 + CROP) // 256 + 1):
        for tx in range(x0 // 256, (x0 + CROP) // 256 + 1):
            try:
                t = Image.open(tile(out, rel, tx, ty)).convert('RGB')
            except Exception:
                continue
            im.paste(t, (tx * 256 - x0, ty * 256 - y0))
    return im.resize((CROP * SCALE, CROP * SCALE), Image.NEAREST), x0, y0


def main():
    global TILES
    out = Path(sys.argv[1])
    TILES = Path(sys.argv[2]) if len(sys.argv) > 2 else out / 'z17'
    TILES.mkdir(parents=True, exist_ok=True)
    bs = json.loads((ROOT / 'data/buildings.json').read_text())
    rng = random.Random(SEED)
    pick = []
    for v in VILLAGES:
        for k, n in PER_VILLAGE.items():
            pool = [i for i, b in enumerate(bs) if b['v'] == v and b['k'] == k and len(b['p']) >= 6]
            pick += [(i, v, k) for i in rng.sample(pool, n)]
    rng.shuffle(pick)
    with open(out / 'sample_key.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['no', 'building', 'village', 'verdict', 'gone'])
        for no, (i, v, k) in enumerate(pick, 1):
            w.writerow([no, i, v, k, bs[i].get('gone', '')])
    # Fetch every tile first, in parallel.
    need = set()
    for i, _, _ in pick:
        p = bs[i]['p']
        cx, cy = px(sum(p[0::2]) / (len(p) / 2), sum(p[1::2]) / (len(p) / 2))
        for dx in (-CROP, 0, CROP):
            for dy in (-CROP, 0, CROP):
                need.add((int((cx + dx) // 256), int((cy + dy) // 256)))
    with ThreadPoolExecutor(16) as ex:
        list(ex.map(lambda a: _try(out, *a), [(rel, x, y) for rel in (BEFORE, AFTER) for x, y in need]))
    cell_w, cell_h = CROP * SCALE * 2 + 6, CROP * SCALE + 18
    for s0 in range(0, len(pick), PER_SHEET):
        part = pick[s0:s0 + PER_SHEET]
        rows = math.ceil(len(part) / COLS)
        sheet = Image.new('RGB', (COLS * (cell_w + 10), rows * (cell_h + 10)), (20, 20, 20))
        d = ImageDraw.Draw(sheet)
        for j, (i, v, k) in enumerate(part):
            p = bs[i]['p']
            pts = [px(p[n], p[n + 1]) for n in range(0, len(p), 2)]
            cx, cy = sum(a for a, _ in pts) / len(pts), sum(b for _, b in pts) / len(pts)
            ox, oy = (j % COLS) * (cell_w + 10) + 5, (j // COLS) * (cell_h + 10) + 5
            d.text((ox, oy), f'#{s0 + j + 1}', fill=(255, 255, 255))
            for side, rel in enumerate((BEFORE, AFTER)):
                im, x0, y0 = crop(out, rel, cx, cy)
                ImageDraw.Draw(im).polygon([((a - x0) * SCALE, (b - y0) * SCALE) for a, b in pts], outline=(255, 230, 0))
                sheet.paste(im, (ox + side * (CROP * SCALE + 6), oy + 16))
        sheet.save(out / f'sheet-{s0 // PER_SHEET + 1}.png')
    print(len(pick), 'footprints;', math.ceil(len(pick) / PER_SHEET), 'sheets in', out)


def _try(out, rel, x, y):
    try:
        tile(out, rel, x, y)
    except Exception:
        pass


if __name__ == '__main__':
    main()
