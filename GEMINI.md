# CoD Ranked Board: everything in one file (Modern Warfare 4 Ranked Play)

This file has every callout and objective on the board, plus the job for Antigravity or Gemini.

## Your job (Antigravity / Gemini)

The board now uses the TacMaps.gg + CDL rebuild from PR #1 for all 8 maps (see `research/review.md`). The next job, whenever Ethan asks:

1. Research more callouts that pros and the competitive community actually use on each map: TacMaps.gg, CDL broadcasts and pro listen-ins, YouTube callout guides, Reddit callout maps, and location names the game shows on screen.
2. Only include names you actually found being used. Never invent a name, a link or a timestamp. Every callout needs a real source.
3. Skip names already on the board (listed below and in `callouts/`).
4. Use each map's grid image `grid/<map>-grid.jpg` to pick the cell and spot, and put each spot on the thing it names (not just the middle of the grid square).

Write the results like last time: `proposed-callouts.csv` (`map,name,cell,spot,x,y,what_it_is,source,sure`) and `proposed-renames.csv` (`map,old_name,new_name,source`) at the top of the repo, on a new branch, and open a pull request. Old names must match the current `callouts/*.csv`. Spot is center, N, NE, E, SE, S, SW, W or NW inside the cell. Sure is high, medium or low.

Do not edit `callouts/`, `objectives.csv`, `board/`, `grid/` or this file. Claude applies the pull request and rebuilds those.

## How the grid works

Each map uses the in game tac map with north up and a grid on top. Columns are letters A to J from west (left) to east (right); every map has 10 columns. Rows are numbers from 1 at the top (north) going south; squares are square, so tall maps have more rows. If you cannot see the image, use the existing callouts and their cells below as landmarks to place new ones.

## Lotus

Modes: Hardpoint, Search & Destroy, Hijack. Grid: columns A to J, rows 1 to 8. Grid image: `grid/lotus-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/lotus-grid.jpg)

Callouts already on the board (33):

* Flowers: B2 SE
* Yellow Street: C2 center
* Landing: D2 N
* Fish Truck: F2 SW
* Water: G2 center
* Houses: B3 NW
* Spawn Tank: D3 NW
* Kitchen: E3 S
* Sushi: E3 W
* Boat: H3 NW
* Fire: H3 S
* L: B4 center
* Parking: C4 center
* Boxes: D4 center
* Gate: E4 NE
* Fish: F4 SE
* Docks: G4 N
* Benches: I4 NE
* Broken: I4 S
* Red: D5 SW
* Mid Cut: E5 SE
* Mid Tank: E5 NE
* Mid Street: F5 center
* T1: H5 W
* Street: I5 NW
* Planters: D6 SE
* Gun: E6 SW
* White Truck: G6 N
* Market: H6 NW
* Statue: H6 S
* Alley: E7 E
* Shed: F7 N
* Coffee: G7 W

Objectives:

* Hardpoint P1 "Fish": F4 E
* Hardpoint P2 "Red": D5 W
* Hardpoint P3 "Fire": H3 S
* Hardpoint P4 "Gun": E6 W
* Hardpoint P5 "Sushi": E3 NW
* Hardpoint P6 "Statue": H6 S
* Search & Destroy A bomb site: G3 SE
* Search & Destroy B bomb site: F6 SW
* Hijack Data Spike: E4 NE (estimate, not confirmed in game)
* Hijack Comm Station (team starting North-west): C2 center (estimate, not confirmed in game)
* Hijack Comm Station (team starting East): I5 center (estimate, not confirmed in game)
* Start spawn North-west start: B2 NE
* Start spawn East start: I5 E

## Munition

Modes: Hardpoint, Search & Destroy, Hijack. Grid: columns A to J, rows 1 to 5. Grid image: `grid/munition-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/munition-grid.jpg)

Callouts already on the board (33):

* Chopper: C1 S
* Convoy: E1 SE
* Missile Truck: G1 SW
* Nuke: C2 SE
* Hangar: D2 S
* Hop Up: E2 E
* Showers: E2 S
* Top TV: E2 W
* Maps: F2 SE
* Courtyard: G2 S
* Hut: G2 E
* Gens: H2 E
* L: H2 SW
* Side Road: H2 N
* 18-Wheeler: C3 S
* Crane: C3 NE
* Oil Tanker: C3 NW
* Balc: E3 W
* Low Bridge: E3 E
* P2 Window: E3 SE
* Top Bridge: E3 NE
* Basement: F3 center
* Mid Street: G3 SW
* Mid Truck: G3 E
* Gate: H3 SW
* Shack: H3 center
* Water Tower: C4 SE
* Crate: D4 NE
* Fences: D4 S
* Missile Room: E4 E
* Loading: G4 E
* Ramp: G4 SE
* Statue: H4 E

Objectives:

* Hardpoint P1 "Convoy": E1 E
* Hardpoint P2 "Missile Room": E4 NE
* Hardpoint P3 "Shack": H3 N
* Hardpoint P4 "Top Bridge": E2 SE
* Hardpoint P5 "Hut": G2 NE
* Hardpoint P6 "Water Tower": C4 E
* Search & Destroy A bomb site: F4 N
* Search & Destroy B bomb site: E1 SW
* Hijack Data Spike: E4 E (estimate, not confirmed in game)
* Hijack Comm Station (team starting South-east): H5 NE (estimate, not confirmed in game)
* Hijack Comm Station (team starting South-west): C4 center (estimate, not confirmed in game)
* Start spawn South-east start (Statue): I5 NW
* Start spawn South-west start (Water Tower): C4 W

## Lithium

Modes: Hardpoint, Hijack. Grid: columns A to J, rows 1 to 7. Grid image: `grid/lithium-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/lithium-grid.jpg)

Callouts already on the board (33):

* Cat: D1 SE
* Cat Stairs: D1 SE
* Pit: C2 N
* Refinery: E2 S
* Water Stairs: E2 N
* Tarp: F2 SE
* Water Hop: F2 NW
* Water: G2 NE
* Gens: I2 SW
* Pit Ramp: B3 NE
* Pit Box: C3 W
* Lockers: D3 NE
* Fans: F3 NE
* Bridge: G3 S
* Underpass: G3 N
* Silos: B4 W
* Metal Truck: C4 NE
* Blue: H4 NE
* Ramp: H4 W
* Gate: J4 NW
* L: C5 NW
* Fire: E5 NW
* Admin: F5 SE
* Main Road: F5 N
* Jeep: G5 N
* Dumpster: H5 S
* Yellow Crate: H5 W
* Forklift: D6 NE
* Pallets: D6 S
* Dozer: E6 center
* Packing: F6 NE
* Back Alley: H6 S
* Garage: E7 NW

Objectives:

* Hardpoint P1: E2 S
* Hardpoint P2: F6 center
* Hardpoint P3: H3 S
* Hardpoint P4: D6 NE
* Hardpoint P5: H5 NW
* Hardpoint P6: D4 center
* Hijack Data Spike: F4 W (estimate, not confirmed in game)
* Hijack Comm Station (team starting East): I4 E (estimate, not confirmed in game)
* Hijack Comm Station (team starting West): B4 NW (estimate, not confirmed in game)
* Start spawn East start (Gate): J4 SW
* Start spawn West start (Silos): A4 NE

## Reactor U92

Modes: Hardpoint, Search & Destroy. Grid: columns A to J, rows 1 to 16. Grid image: `grid/reactor-u92-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/reactor-u92-grid.jpg)

Callouts already on the board (40):

* Engine: G2 W
* Admin: I3 W
* Entrance: E4 N
* L: E4 S
* Street: F4 center
* Control Stairs: B5 S
* Control: C5 SW
* Street Cut: G5 S
* Sign: I5 N
* Printer: D6 N
* Pillars: I6 NE
* Control Plat: C7 NW
* Mid Cut: E7 N
* Mid: F7 S
* Dock: G7 N
* Gens: I7 W
* Dark: B8 NW
* Pool: C8 N
* Reactor: D8 center
* Big Door: F8 center
* Cans: B9 NE
* Maintenance: B9 SW
* Boxes: D9 SW
* Broken: D9 E
* Desk: E9 S
* Alley: G9 NE
* Balc: H9 S
* Forklift: I9 N
* Shed: I9 SW
* Zig: D10 S
* Lockers: E10 center
* Blue: G10 S
* Pump Station: B11 S
* Con: D11 NE
* Train: F11 N
* Flood: C12 SE
* Caution: D12 S
* Waste: G12 SW
* Barrels: H12 S
* Statue: F14 N

Objectives:

* Hardpoint P1 "Reactor": D8 N
* Hardpoint P2 "Barrels": H12 center
* Hardpoint P3 "Mid": F7 N
* Hardpoint P4 "Flood": C12 E
* Hardpoint P5 "Gens": I7 NW
* Search & Destroy A bomb site: C9 center
* Search & Destroy B bomb site: I10 NE
* Start spawn North start (Engine, Admin): F2 center
* Start spawn South start (Statue): F15 center

## Rooftops

Modes: Hardpoint, Search & Destroy. Grid: columns A to J, rows 1 to 5. Grid image: `grid/rooftops-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/rooftops-grid.jpg)

Callouts already on the board (37):

* Scaff: F1 E
* Parking Lot: A2 center
* Cones: B2 S
* Elevator: B2 NW
* Vents: B2 NE
* Fans: C2 SW
* Ramp: C2 NE
* Electrical: D2 S
* Bar: E2 E
* Patio: E2 NW
* Construction: F2 NE
* Pallets: F2 S
* L: G2 S
* Storage: G2 SE
* Sandbags: H2 NW
* Garden: I2 SW
* Chopper: B3 SE
* Zig: C3 S
* Plat: D3 W
* Bins: E3 E
* Conn: E3 SE
* Laundry: E3 W
* Stairwell: E3 SW
* Mid: F3 SW
* Tarp: F3 SE
* Boiler Room: G3 W
* Lights: G3 NE
* Dark: H3 N
* Glass: H3 S
* Square: D4 NW
* Gens: E4 W
* AC: F4 W
* Water Tower: G4 W
* Dish: H4 center
* Balcony: I4 W
* Paint: I4 SE
* Graffiti: J4 W

Objectives:

* Hardpoint P1 "Laundry": E3 W
* Hardpoint P2 "Fans": C2 W
* Hardpoint P3 "Garden": I2 SW
* Hardpoint P4 "AC": F4 NW
* Hardpoint P5 "Bar": E2 NE
* Hardpoint P6 "Glass": G3 SE
* Search & Destroy A bomb site: F2 NW
* Search & Destroy B bomb site: E4 NE
* Start spawn West start (Parking Lot): A3 E
* Start spawn East start (Graffiti): J3 SW

## Sentry

Modes: Hardpoint. Grid: columns A to J, rows 1 to 6. Grid image: `grid/sentry-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/sentry-grid.jpg)

Callouts already on the board (42):

* Elbow: B1 SE
* Shack: D1 SW
* Overhang: E1 E
* Barracks: G1 center
* Fridge: H1 W
* Back Meds: J1 S
* Tanker: B2 SE
* Block: D2 W
* Trees: D2 NW
* Mid Street: F2 S
* Green: G2 NW
* Freezer: H2 NW
* Med Stairs: H2 center
* Medical: J2 N
* Main Gate: A3 SW
* Driveway: C3 NW
* Square: F3 center
* Util: G3 SE
* Containers: H3 center
* Heli: I3 NE
* Crash: B4 E
* White Truck: C4 N
* Control: D4 E
* Mid: E4 NE
* Broken: F4 center
* AC: H4 NW
* Tarp: H4 SE
* Gas Tanks: I4 NW
* Trailer: A5 NE
* Silos: D5 NE
* Dome: E5 SE
* Office: E5 NW
* Secret Hole: E5 W
* Catwalk: F5 center
* Mid Alley: G5 N
* Vent: G5 NE
* Server: H5 SW
* Gens: I5 S
* Garage: C6 NW
* Green Crates: D6 NW
* Bridge: F6 NW
* Zig: H6 NW

Objectives:

* Hardpoint P1 "Mid": E3 SE
* Hardpoint P2 "Green": G2 NW
* Hardpoint P3 "Bridge": F5 SW
* Hardpoint P4 "White Truck": C3 S
* Hardpoint P5 "AC": H4 NW
* Start spawn West start (Crash): A3 SE
* Start spawn South-east start: J4 SW

## Coal

Modes: Search & Destroy. Grid: columns A to J, rows 1 to 15. Grid image: `grid/coal-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/coal-grid.jpg)

Callouts already on the board (36):

* Kitchen: D2 SE
* Bricks: F3 SE
* Statue: H3 W
* Mud: B4 W
* Trench: C4 NW
* Tube: E4 SW
* Plat: H4 NE
* Barrels: B5 SE
* Radio: E5 center
* Dry: G6 center
* Garage: H6 SE
* Gate: D7 E
* Mid Street: E7 NE
* Lockers: F7 E
* Metal: H7 S
* Loading: B8 N
* Stockpiles: B8 SE
* Cat: C8 SW
* Conn Steps: D8 S
* Fork: F8 N
* Skaffold: G8 NW
* Overpass: H8 W
* Garage Alley: I8 NE
* Ramp: C9 W
* Bridge: F9 NW
* Under Bridge: F9 S
* Posters: D10 SE
* Truck Hop: F10 NW
* Under Structure: I10 N
* Red: B11 E
* Trucks: E11 NE
* Trash: F11 S
* Sorting: C12 SW
* Wood: E12 center
* Blue: F12 SW
* Office: C14 center

Objectives:

* Search & Destroy A bomb site: H10 N
* Search & Destroy B bomb site: B10 NE
* Start spawn North-east start: G2 NE
* Start spawn South start: E14 SW

## Silkworm

Modes: Search & Destroy. Grid: columns A to J, rows 1 to 12. Grid image: `grid/silkworm-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/silkworm-grid.jpg)

Callouts already on the board (33):

* Court: E2 center
* Warehouse: F2 E
* L: G3 SW
* Pillars: H3 SE
* Secret: I3 NW
* Bricks Steps: C4 SW
* KTV: E4 NW
* Dumpster: A5 center
* Triple: D5 NW
* Bench: E5 S
* Back Truck: G5 SE
* Game Room: I5 SW
* Bricks: B6 N
* Ramp: C6 SE
* ATM: E6 E
* Main Truck: E6 W
* Subway: F6 S
* Music: I6 center
* Back Alley: B7 center
* Main Street: E7 NW
* Moka: F7 S
* Yellow: G7 SE
* Counter: I7 SE
* Zig: C8 N
* Store: H8 NE
* Long: B9 center
* Crab: F9 SW
* Bar: H9 NW
* Bar Alley: H9 SE
* Tents: I9 N
* Bikes: A10 NE
* Tank: F11 N
* Parking: G11 center

Objectives:

* Search & Destroy A bomb site: C6 S
* Search & Destroy B bomb site: I6 N
* Start spawn North-west start: C2 center
* Start spawn South start: F11 NE

## Sources for the current callouts

TacMaps.gg and CDL broadcasts (via Antigravity, see `research/review.md`), RankKD MW4 map guide and hill names, the community callout map on Reddit r/modernwarfare4 ("Map callouts - all 6v6 maps"), and the official tac maps on callofduty.com. The exact source for each callout is in the CSV files in `callouts/`.
