"""data/*.json -> data.js, the one file the page loads.

  story.json     events, places, views, firms, sources, cues (hand-written)
  letters.json   the two UN letters, from tools/extract_letters.py
  buildings.json Overture footprints with their fate, from tools/when.py
  executions.json executions announced by region and year, from tools/executions.py

The build stops on anything the page could not show: an unknown place,
view or source, or letter cues that don't match the letter's paragraphs.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fail(msg):
    sys.exit('build: ' + msg)


def main():
    story = json.loads((ROOT / 'data/story.json').read_text())
    letters = json.loads((ROOT / 'data/letters.json').read_text())
    buildings = json.loads((ROOT / 'data/buildings.json').read_text())
    executions = json.loads((ROOT / 'data/executions.json').read_text())   # tools/executions.py
    ids = {e['id'] for e in story['events']}

    for e in story['events']:
        if e['view'] not in story['views']:
            fail(f"{e['id']}: no view {e['view']}")
        for p in e.get('focus', []):
            if p not in story['places']:
                fail(f"{e['id']}: no place {p}")
        for s in e['src']:
            if s not in story['sources']:
                fail(f"{e['id']}: no source {s}")
    dates = [e['date'] for e in story['events']]
    if dates != sorted(dates):
        fail('events are not in date order')

    for l in letters:
        cues = story['cues'][l['ref']]
        if len(cues) != len(l['parts']):
            fail(f"{l['ref']}: {len(cues)} cues for {len(l['parts'])} paragraphs")
        for part, cue in zip(l['parts'], cues):
            if cue and cue not in ids:
                fail(f"{l['ref']}: no event {cue}")
            part['cue'] = cue

    data = dict(story, letters=letters, buildings=buildings, executions=executions)
    data.pop('cues')
    (ROOT / 'data.js').write_text('window.DATA = ' + json.dumps(data, separators=(',', ':'), ensure_ascii=False) + ';\n')
    print(f"data.js: {len(story['events'])} events, {len(buildings)} buildings, {sum(len(l['parts']) for l in letters)} letter paragraphs")


if __name__ == '__main__':
    main()
