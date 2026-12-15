# Erased for The Line: NEOM and the Howeitat

A replay of what UN human rights experts told Saudi Arabia about NEOM, 2017 to today: three
Howeitat villages cleared, one man killed, five men reportedly sentenced to death (three in
the UN letter of 2023, two more reported by ALQST), and The Line halted until at least after
2030. Semafor reports about $64 billion spent across NEOM, not on The Line alone. Play it as a story, or scroll the two UN letters and the map
follows the paragraph you read.

Static page, CesiumJS from a CDN. Serve the folder (`python3 -m http.server`) and open
`index.html`. `index.html#7.5` opens halfway through the 8th event; `#letters` opens the letters.

## Data

| File | What | Made by |
|---|---|---|
| `data/story.json` | events, places, views, firms, sources, letter cues | hand |
| `data/un/*.pdf` | UN letters AL SAU 11/2020 and UA SAU 2/2023 | spcommreports.ohchr.org |
| `data/letters.json` | the letters' account of the facts, by paragraph | `tools/extract_letters.py` |
| `data/overture_villages.csv` | Overture buildings, release 2026-11-18.0 | `tools/fetch_buildings.sql` (DuckDB) |
| `data/change.json`, `data/when.json` | each footprint against Esri Wayback pictures, 2020 to 2026 | `tools/change.py`, `tools/when.py` |
| `data/buildings.json` | footprints with their fate | see `tools/` |
| Maqna's buildings in `data/buildings.json` | the same test, Overture release 2026-11-18.0 | `tools/add_village.py maqna` |
| `data.js` | all of the above for the page | `python3 tools/build.py` |

How a building is judged no longer visible: in each Wayback picture (zoom 17) we compare the footprint's
mean color with a ring just outside it. A contrast above 28 means a building stands out. A
footprint that stood out in the picture published 30 Jan 2020 and stops for good is no longer
visible from the first picture in which it stops; a picture whose tile failed to load counts as
missing data, never as absence. That is a change in the imagery, not proof of demolition.
Automatic, not yet validated against a hand-checked sample, and wrong for some single buildings.
The 20,000 people is a reported estimate given to the UN, not a count from the buildings.

The tools need numpy and Pillow (`tools/requirements.txt`). Without installing them:
`uv run --with numpy --with pillow python tools/add_village.py maqna`, from a folder holding `vill.csv`.

Gayal is placed by us: a village by a salt lake on the line of The Line, no longer visible in
later pictures. No open map or source we found names that spot; treat it as unconfirmed.

UN letters are communications of allegations the experts ask a government to answer, not findings.

## Credits

Imagery: Esri World Imagery and Wayback (Esri, Maxar, Earthstar Geographics). Buildings: Overture
Maps Foundation, Microsoft, © OpenStreetMap contributors. Letters: UN Special Procedures.
In the manner of Bilawal Sidhu's God's Eye View; not affiliated.
