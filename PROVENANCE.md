# Provenance

Where every input came from, how each output was made, and how to check it. Written 16 Dec 2026.

## Inputs

| File | What | Retrieved | SHA-256 |
|---|---|---|---|
| `data/overture_villages.csv` | Overture Maps buildings, release `2026-11-18.0`, the three villages (the `vill.csv` the tools read) | 13 Dec 2026 | `3ea2730c416a1bb93c917c6de47e3f88e07458d84c5fda01c6e6fbc7ba5b58c2` |
| `data/overture_maqna.csv` | the same release, Maqna | 13 Dec 2026 | `5a3610375694f169fa476d4f4341a76562633d336539d6d0300685b2dc18c504` |
| `data/un/AL_SAU_11_2020.pdf` | UN letter AL SAU 11/2020 (spcommreports.ohchr.org, gId 25483) | 13 Dec 2026 | `db31e4a55d7dc7703651e4613fa44104b9cdb4ac63dbacdfbdceb7466e308317` |
| `data/un/UA_SAU_2_2023.pdf` | UN letter UA SAU 2/2023 (gId 27993) | 13 Dec 2026 | `8299dba22d63b3aee0daabbd54710de1011d81725b93d23e9c644b0088103023` |
| Esri World Imagery Wayback, zoom 17 | releases below; tiles not kept in the repository (Esri's terms) | 13 Dec 2026 | — |

Wayback releases used (id, published): 21485 30 Jan 2020 (baseline); 20753 18 Nov 2020; 26083 2 Feb 2022;
44988 12 Oct 2022; 45134 14 Dec 2022; 17632 10 Aug 2023; 12457 1 Nov 2023; 20337 19 Sep 2024;
56450 10 Oct 2024; 52304 4 Sep 2025; 3692 18 Nov 2026. Publication dates, not capture dates: a picture is
taken weeks to months before Esri publishes it. Every tile loaded: `change.json` and `when.json` hold no
missing scores (a footprint touching a failed tile is recorded as no score, never as gone).

UN letter recipients, 28 April 2023 (`story.json`, `states` and `firms`): each placed at its own address,
in `where`. Governments at their foreign ministry; firms at their headquarters in 2023, from company pages and
registers found by web search on 16 Dec 2026, geocoded with OpenStreetMap Nominatim the same day. Marked
approximate where only the street geocoded (Canberra, CSCEC, Samsung C&T) or the building did not (FCC, BCG).
Solar Water's 2023 registered office is from third-party register copies, not Companies House itself.

The Maqna query is not recorded: `tools/fetch_buildings.sql` covers the three villages only. Its file is
kept so the result can be rebuilt without it.

## Steps

```
duckdb < tools/fetch_buildings.sql          # writes vill.csv (= data/overture_villages.csv); DuckDB version then not recorded, v1.5.6 now
python3 tools/change.py                      # in a work folder with vill.csv: fetches z17 tiles, writes change.json
python3 tools/when.py                        # writes when.json: first picture each footprint stops standing out
python3 tools/add_village.py maqna           # Maqna, the same test, into data/buildings.json
python3 tools/extract_letters.py             # data/letters.json from the two UN PDFs
python3 -I tools/executions.py ../saudi-executions/data/executions.csv   # data/executions.json: executions announced by region and year
python3 tools/build.py                       # data.js, with checks on dates, places, views, sources, letter cues
uv run --with pillow python tools/validate_sample.py OUT [TILES]   # the blind hand-check sheets
uv run --with numpy --with pillow python tests/test_score.py      # the test on made-up pictures
```

Run on macOS with Python 3.13, numpy 2.5.5, Pillow 13.0.0 (`tools/requirements.txt`). The page loads
CesiumJS 1.148.1 from jsDelivr with integrity hashes; if jsDelivr ever changes or drops the file, the page
will refuse it rather than run something else.

## Outputs

| File | SHA-256 at this writing |
|---|---|
| `data/change.json` | `77c34c8405637fd978a1b7e40f3470c1b39a7b073cf962201d105be125209a3f` |
| `data/when.json` | `f7d3cfd60d4f7a6502d612cbf4d0ec4da64755cc188dcf0286cd79b8d6d51f2e` |
| `data/buildings.json` | `462e79d93bf20d49198e8f7550ee0a06dce0007bc1feb5e227b51ff7042f4e64` |
| `data/executions.json` | `490fafac7767882f97d7d169af2b823b4df79bbf33338eab4284111d7bb53d73` |
| `data/letters.json` | `cf95d501dd33eb96e3cb34cde638d83c8f4d3dea6e26f61ff22a5bad8d15478d` |
| `data/validation_sample.csv` | `45cc105d331acb9cdb03ed61b337be0b352ecac04aeb18d7f6eff7777d028e9d` |

## The hand check (`data/validation_sample.csv`)

60 footprints drawn with a fixed seed (2026): 12 judged gone and 8 judged unchanged per village. Shuffled;
each marked by eye (gone, standing, unclear) on the 2020 and 2026 pictures, enlarged four times, before the
test's verdict was read. One checker, 16 Dec 2026.

| Test said | Looked gone | Looked standing | Unclear |
|---|---|---|---|
| gone (36) | 27 | 3 | 6 |
| unchanged (24) | 13 | 6 | 5 |

The red count is a floor: precision is high (27 of 30 decided), recall is poor (13 of 19 decided
"unchanged" footprints looked gone). No adjusted total is published: the sample is too small.

## Sources a reader may not reach

- Wall Street Journal: paywalled; the app links gift links, which may lapse.
- OHCHR press releases: refuse some scripted requests (HTTP 403) but open in a browser.
- Semafor: some pages do not extract to text; the figures are attributed to Semafor, not verified here.
- "measured by us on Esri imagery": the cut and Hidden Marina; coordinates in `index.html`
  (`LINE_CUT`, `STRETCH_FROM`, `STRETCH_M`) and in About.

## Checks on every push

`.github/workflows/check.yml`: `data.js` rebuilds and matches; Python compiles; the page's JavaScript
parses; `tests/test_score.py` passes. No browser test: map interactions, layout and phones are checked by
hand.

## Where executions are announced (`data/executions.json`, step "Where they could die")

From the Put to Death app's record of Saudi Press Agency statements, 2004-08-13 to 2026-12-14: 2,736 people, with
gaps in 2010-13 where the archive is near empty. Each region's circle sits on its capital; 84 executed for terrorism
on days naming several regions and 48 with no region have no place on the map. "Likeliest place" is the region with
the most terrorism executions in that record (Riyadh, 139 of 373), not a prediction: no date has been announced.
