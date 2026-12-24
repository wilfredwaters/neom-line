"""Executions Saudi Arabia announced, by region and year: python3 -I tools/executions.py ../saudi-executions/data/executions.csv

Reads the Put to Death app's record of Saudi Press Agency statements (one row a person, 2004 on) and writes
data/executions.json: for each region, its capital's position and, per year, how many were executed and how many
of them for terrorism. Rows naming several regions at once, or none, are counted apart: they have no place.
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Each region's capital, as the Put to Death app places it (saudi-executions/tools/build.py).
CAPITALS = {
    'Riyadh': (24.7136, 46.6753), 'Makkah': (21.4225, 39.8262), 'Madinah': (24.4686, 39.6142), 'Eastern Province': (26.4207, 50.0888),
    'Qassim': (26.3260, 43.9750), 'Asir': (18.2164, 42.5053), 'Tabuk': (28.3838, 36.5550), 'Hail': (27.5114, 41.7208),
    'Northern Borders': (30.9753, 41.0381), 'Jazan': (16.8892, 42.5511), 'Najran': (17.5656, 44.2289), 'Al-Baha': (20.0129, 41.4677),
    'Al-Jouf': (29.9697, 40.2064)}


def main():
    rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
    years = sorted({r['date'][:4] for r in rows})
    by = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for r in rows:
        k = r['region'] if r['region'] in CAPITALS else ('several' if r['region'] == 'Several regions' else 'none')
        c = by[k][r['date'][:4]]
        c[0] += 1
        c[1] += r['offense'] == 'Terrorism'
    out = {'years': years, 'first': min(r['date'] for r in rows), 'last': max(r['date'] for r in rows), 'regions': {}}
    for k, ys in by.items():
        out['regions'][k] = {'all': [ys[y][0] for y in years], 'terror': [ys[y][1] for y in years]}
        if k in CAPITALS:
            out['regions'][k]['lat'], out['regions'][k]['lon'] = CAPITALS[k]
    (ROOT / 'data/executions.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n')
    tot = {k: (sum(v['all']), sum(v['terror'])) for k, v in out['regions'].items()}
    print(len(rows), 'people;', sorted(tot.items(), key=lambda kv: -kv[1][1]))


if __name__ == '__main__':
    main()
