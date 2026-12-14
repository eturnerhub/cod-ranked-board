# CoD Ranked Board (Modern Warfare 4)

**AI assistants (Antigravity, Gemini): read [GEMINI.md](GEMINI.md). It has every callout and the job. New research goes in a pull request.**

Map callouts and objectives for every map in the Modern Warfare 4 Ranked Play / CDL pool, used by a phone-friendly map board for a small squad.

Ranked modes and maps:

| Map | Modes | Callouts |
|---|---|---|
| Lotus | Hardpoint, Search & Destroy, Hijack | [lotus.csv](callouts/lotus.csv) · [grid map](grid/lotus-grid.jpg) |
| Munition | Hardpoint, Search & Destroy, Hijack | [munition.csv](callouts/munition.csv) · [grid map](grid/munition-grid.jpg) |
| Lithium | Hardpoint, Hijack | [lithium.csv](callouts/lithium.csv) · [grid map](grid/lithium-grid.jpg) |
| Reactor U92 | Hardpoint, Search & Destroy | [reactor-u92.csv](callouts/reactor-u92.csv) · [grid map](grid/reactor-u92-grid.jpg) |
| Rooftops | Hardpoint, Search & Destroy | [rooftops.csv](callouts/rooftops.csv) · [grid map](grid/rooftops-grid.jpg) |
| Sentry | Hardpoint | [sentry.csv](callouts/sentry.csv) · [grid map](grid/sentry-grid.jpg) |
| Coal | Search & Destroy | [coal.csv](callouts/coal.csv) · [grid map](grid/coal-grid.jpg) |
| Silkworm | Search & Destroy | [silkworm.csv](callouts/silkworm.csv) · [grid map](grid/silkworm-grid.jpg) |

Hardpoints, bomb sites, Hijack objectives and start spawns for every map are in [objectives.csv](objectives.csv).

## How positions work

Every map image in `grid/` is the board's own map, **north up**, with a grid on top:

* Columns are letters **A to J** from west to east. Every map has 10 columns.
* Rows are numbers from **1** at the top, going south. Rows are the same size as columns, so tall maps have more rows.
* Yellow dots with names are the callouts already on the board.

Each callout row in the CSVs has:

| Column | Meaning |
|---|---|
| `name` | The callout as players say it |
| `cell` | Grid square, like `D7` |
| `spot` | Where inside that square: `center`, `N`, `NE`, `E`, `SE`, `S`, `SW`, `W` or `NW` |
| `x`, `y` | Exact position as a fraction of the map image (0 = left/top, 1 = right/bottom) |
| `source` | Where the name comes from |

## For Gemini: adding callouts

If you are an AI assistant helping with this board, this is the job:

1. Open the map's CSV in `callouts/` and its image in `grid/` to see what is already on the board.
2. Research the callouts that pros and the competitive community actually use on that map: CDL broadcasts and pro POVs, YouTube callout guides, Reddit callout maps, and the location names the game shows on screen.
3. **Only include names you found being used. Do not invent names.** Every callout needs a source.
4. Skip anything that is already in the CSV under the same name.

Reply with one line per new callout, in exactly this format:

```
Name | Cell | Spot | What it is | Source | Sure
```

* **Cell** and **Spot** use the grid above, read off the `grid/` image for that map.
* **What it is**: a few words, like `window over B site` or `stairs up to Garage`.
* **Source**: a link, or the video and timestamp where the callout is said.
* **Sure**: `high`, `medium` or `low`.

Then list any existing callouts that pros call something else:

```
Rename | Old name | New name | Source
```

New callouts are checked against the map and their sources before they are added, so unsourced or low-confidence names may be held back.

## Updating callouts

`callouts/*.csv` is the single source of truth. To add, rename, or move a callout:

1. Edit `callouts/<map>.csv` (place `x,y` on the feature, or leave blank to compute from `cell` + `spot`).
2. Run `python3 build.py` to automatically regenerate `board/index.html`, `grid/*-grid.jpg`, `GEMINI.md`, and `gemini.txt`.
3. Merge to `main` — `.github/workflows/pages.yml` automatically deploys `board/` to GitHub Pages.

## Sources for the current callouts

* **RankKD MW4 map guides** (rankkd.com): core callouts on Lotus, Munition, Lithium, Reactor U92, Rooftops and Sentry, plus Hardpoint names.
* **TacMaps.gg (MW4)** (tacmaps.gg) & **CDL 2027 Kickoff Classic** broadcasts/listen-ins: competitive location callouts across all 8 maps, especially Coal and Silkworm.
* **Official tac maps** (callofduty.com): in-game area names and reference map imagery.
* **Community callout maps**: the Reddit post "Map callouts - all 6v6 maps" (r/modernwarfare4), as collected in the MW4 Callout Atlas (github.com/Emad4770/mw4-callout-atlas).
* **Objectives**: Hardpoint, bomb site and spawn positions come from CDL map data. **Hijack Data Spike and Comm Station positions are estimates** and have not been confirmed in game yet.

## The board

Live board (once GitHub Pages is enabled in **Settings → Pages → Source: GitHub Actions**): `https://eturnerhub.github.io/cod-ranked-board/`

[`board/`](board/) holds the self-contained web app (`index.html` plus the map images). It updates whenever `python3 build.py` runs.

Map images are cropped from Activision's official Modern Warfare 4 tac maps and are used here only as a reference for callouts.
