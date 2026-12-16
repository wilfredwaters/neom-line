"""The building test on made-up pictures: a bright roof on dark ground stands
out, bare ground does not, and a tile that failed to load gives no score
rather than a false "gone".

  uv run --with numpy --with pillow python tests/test_score.py
"""
import math, os, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

TOOLS = Path(__file__).resolve().parent.parent / 'tools'
T = 28                                    # the threshold change.py, when.py and add_village.py use


def scorer(tile_dir):
    """change.py's own px(), tileimg(), patch() and score(), reading tiles from tile_dir."""
    src = (TOOLS / 'change.py').read_text()
    g = {}
    exec('import math, numpy as np\nfrom PIL import Image, ImageDraw\nZ=17; N=2**Z\n' + src[src.index('def px'):src.index('rows=')], g)
    exec(src[src.index('cache={}'):src.index('out=[]')], g)
    os.chdir(tile_dir)
    return g


def footprint(g, lon, lat, size_deg):
    ring = [(lon, lat), (lon + size_deg, lat), (lon + size_deg, lat + size_deg), (lon, lat + size_deg), (lon, lat)]
    return {'px': [g['px'](*c) for c in ring]}


def tile_at(g, lon, lat):
    x, y = g['px'](lon, lat)
    return int(x // 256), int(y // 256)


def main():
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, 'z17'))
        g = scorer(d)
        lon, lat, size = 35.17, 28.07, 0.00012     # a building about 12 m across, in al-Khuraybah
        fp = footprint(g, lon, lat, size)
        tx, ty = tile_at(g, lon + size / 2, lat + size / 2)
        xs = [p[0] for p in fp['px']]; ys = [p[1] for p in fp['px']]
        # Every tile the footprint and its ring could touch.
        tiles = {(int(x // 256), int(y // 256)) for x in (min(xs) - 20, max(xs) + 20) for y in (min(ys) - 20, max(ys) + 20)}

        def paint(rel, roof):
            for (x, y) in tiles:
                im = np.full((256, 256, 3), 110, np.uint8)            # dark ground
                if roof:
                    for px_, py_ in [(px_, py_) for px_ in range(int(min(xs)), int(max(xs)) + 1) for py_ in range(int(min(ys)), int(max(ys)) + 1)]:
                        if x * 256 <= px_ < x * 256 + 256 and y * 256 <= py_ < y * 256 + 256:
                            im[py_ - y * 256, px_ - x * 256] = 240     # bright roof
                Image.fromarray(im).save(f'z17/{rel}_{x}_{y}.jpg', quality=95)

        paint('roof', True)
        paint('bare', False)
        roof = g['score']('roof', fp)[0]
        bare = g['score']('bare', fp)[0]
        missing = g['score']('none', fp)[0]
        fails = []
        if not roof > T: fails.append(f'a bright roof should stand out: {roof}')
        if not bare <= T: fails.append(f'bare ground should not: {bare}')
        if missing is not None: fails.append(f'a missing tile should give no score: {missing}')
        print(f'roof {roof:.1f}, bare {bare:.1f}, missing {missing}')
        os.chdir('/')
    if fails:
        sys.exit('FAIL: ' + '; '.join(fails))
    print('ok')


if __name__ == '__main__':
    main()
