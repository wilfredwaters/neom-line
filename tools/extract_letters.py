"""UN letters (PDF) -> data/letters.json: the paragraphs the reader shows.

Each letter keeps the part that tells what happened, from its opening to the
experts' first statement of concern. Footnotes, page numbers and the legal
annex are left out.
"""
import json, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LETTERS = [
    # file, reference, date, from this text, up to and including the paragraph starting with this text
    ('AL_SAU_11_2020.pdf', 'AL SAU 11/2020', '10 August 2020', 'In this connection', 'While we do not wish to prejudge'),
    ('UA_SAU_2_2023.pdf', 'UA SAU 2/2023', '28 April 2023', 'In this connection', 'While we do not wish to prejudge'),
]
HEADINGS = {'According to the information received:', 'Persecution of Howeitat tribe members resisting the NEOM project',
            'The NEOM Project'}


def paragraphs(pdf):
    text = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True, text=True, check=True).stdout
    text = text.replace('\f', '\n')
    out, cur = [], []
    for line in text.split('\n'):
        s = line.strip()
        if re.fullmatch(r'\d{1,2}', s):           # page number
            continue
        if not s:
            if cur:
                out.append(' '.join(cur))
                cur = []
            continue
        cur.append(s)
    if cur:
        out.append(' '.join(cur))
    out = [re.sub(r'\s+', ' ', p).replace('Merssrs.', 'Messrs.') for p in out]
    return [re.sub(r'(\w)- (\w)', r'\1-\2', p) for p in out]   # words hyphenated across lines


def main():
    letters = []
    for name, ref, date, first, last in LETTERS:
        ps = paragraphs(ROOT / 'data/un' / name)
        a = next(i for i, p in enumerate(ps) if p.startswith(first))
        b = next(i for i, p in enumerate(ps) if p.startswith(last))
        while not ps[b].rstrip().endswith('.'):   # the last paragraph runs onto the next page
            ps[b] += ' ' + ps.pop(b + 1)
        keep = []
        for p in ps[a:b + 1]:
            if re.match(r'^\d+ (See|Ibid|Article|OL )', p) or len(p) < 25 and p not in HEADINGS and not p.startswith('The case'):
                continue
            if p.startswith('The case of') or p in HEADINGS:
                keep.append({'h': p.rstrip(':')})
            elif keep and 'p' in keep[-1] and not keep[-1]['p'].endswith(('.', ':', '”', '"')):
                keep[-1]['p'] += ' ' + p          # a paragraph split by a page break
            else:
                keep.append({'p': p})
        letters.append({'ref': ref, 'date': date, 'parts': keep})
    (ROOT / 'data/letters.json').write_text(json.dumps(letters, indent=1, ensure_ascii=False))
    for l in letters:
        print(l['ref'], len(l['parts']))
        for i, x in enumerate(l['parts']):
            print(' ', i, ('## ' + x['h']) if 'h' in x else x['p'][:110])


if __name__ == '__main__':
    sys.exit(main())
