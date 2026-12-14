# Callouts on the board (2026-12-13)

The board uses Antigravity's TacMaps.gg + CDL rebuild from PR #1 (`gemini/proposed-callouts`, commit ccd3ab3), applied on top of the original callouts. It replaces the two earlier passes (the Gemini Coal list in `research/coal.md` and Antigravity's first proposal).

## Applied

* **All 23 renames** from `proposed-renames.csv`.
* **115 of 117 new callouts** from `proposed-callouts.csv`.

Callouts per map: Lotus 33, Munition 33, Lithium 33, Reactor U92 40, Rooftops 37, Sentry 42, Coal 36, Silkworm 33.

## Skipped

| Map | Callout | Why |
|---|---|---|
| Reactor U92 | Yellow Boxes | Too crowded: sits between Boxes, Cans and Maintenance, and names overlapped on wide screens |
| Reactor U92 | Blue Boxes | Same corner, same problem |

## Moved onto the thing they name

Antigravity's x and y come from the grid square, so these sat off the map, inside the wrong building or on top of another name:

| Map | Callouts |
|---|---|
| Lotus | Yellow Street, Fish Truck, Kitchen, White Truck |
| Munition | Missile Truck, Nuke, Showers |
| Lithium | Cat Stairs, Metal Truck |
| Rooftops | Cones, Dark, Paint |
| Sentry | Fridge, Back Meds, Freezer, Trailer |
| Coal | Bricks, Garage Alley, Lockers |
| Silkworm | Main Truck, Tank |

The `source` column in `callouts/*.csv` carries each callout's source from the proposal. Renamed callouts end with "(was OLD NAME)".
