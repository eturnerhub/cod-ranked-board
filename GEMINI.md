# CoD Ranked Board: everything in one file (Modern Warfare 4 Ranked Play)

This file has every callout and objective on the board, plus the job for Antigravity or Gemini.

## Your job (Antigravity / Gemini)

The first pass is done for all 8 maps (see `research/review.md`). The next job, whenever Ethan asks:

1. Research more callouts that pros and the competitive community actually use on each map: CDL broadcasts and pro listen-ins, YouTube callout guides, Reddit callout maps, and location names the game shows on screen.
2. Look for a second source for anything in the "Held back" table of `research/review.md`.
3. Only include names you actually found being used. Never invent a name, a link or a timestamp. Every callout needs a real source.
4. Skip names already on the board (listed below and in `callouts/`).
5. Use each map's grid image `grid/<map>-grid.jpg` to pick the cell and spot, and place each spot on the thing it names.

Write the results the same way as last time: `research/proposed-callouts.csv` (`map,name,cell,spot,x,y,what_it_is,source,sure`) and `research/proposed-renames.csv` (`map,old_name,new_name,source`). Spot is center, N, NE, E, SE, S, SW, W or NW inside the cell. Sure is high, medium or low.

**Only add files in `research/`.** Do not edit `callouts/`, `objectives.csv`, `board/` or this file. Push to a new branch and open a pull request; Claude checks every name against the map and its sources, then updates the board and the CSVs.

## How the grid works

Each map uses the in game tac map with north up and a grid on top. Columns are letters A to J from west (left) to east (right); every map has 10 columns. Rows are numbers from 1 at the top (north) going south; squares are square, so tall maps have more rows. If you cannot see the image, use the existing callouts and their cells below as landmarks to place new ones.

## Lotus

Modes: Hardpoint, Search & Destroy, Hijack. Grid: columns A to J, rows 1 to 8. Grid image: `grid/lotus-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/lotus-grid.jpg)

Callouts already on the board (37):

* Concrete: B1 S
* Flowers: B2 SE
* Milk Truck: F2 SW
* Water: G2 center
* Spawn Tank: D3 NW
* Kitchen: E3 S
* Sushi: E3 W
* Top Sushi: E3 N
* Balcony: F3 S
* Fire Crates: G3 center
* Fire: H3 S
* L: B4 center
* Boxes: D4 center
* Gate: E4 NE
* Aquarium: F4 center
* Fish: F4 SE
* Fish Window: F4 S
* Top Fish: F4 NE
* Docks: G4 N
* Top Fire: H4 E
* Benches: I4 NE
* Broken: I4 S
* Red: D5 SW
* Top Red: D5 center
* Mid Cut: E5 SE
* Mid Tank: E5 NE
* Mid Street: F5 center
* Top Tank: H5 W
* Street: I5 NW
* Gun: E6 SW
* Planters: E6 NW
* Top Shed: F6 S
* White Truck: G6 N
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

Callouts already on the board (36):

* Street: C1 S
* Convoy: E1 SE
* Nuke: G1 SW
* Heli: C2 NW
* Hangar: D2 S
* Top Hangar: D2 center
* Bottom TV: E2 S
* Hop Up: E2 E
* Top TV: E2 W
* Office: F2 SE
* Pipes: F2 SW
* Courtyard: G2 S
* Hut: G2 E
* Gens: H2 E
* Side Road: H2 N
* 18-Wheeler: C3 S
* Crane: C3 NE
* Oil Tanker: C3 NW
* Balcony: E3 W
* Low Bridge: E3 E
* Mid Window: E3 SE
* Square: E3 SW
* Top Bridge: E3 NE
* Basement: F3 center
* Mid Street: G3 SW
* Mid Truck: G3 E
* Gate: H3 SW
* Shack: H3 center
* Water Tower: C4 SE
* Crate: D4 NE
* Fences: D4 W
* Missile Room: E4 E
* Open: F4 NE
* Ramp: F4 SE
* Loading: G4 E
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

Callouts already on the board (29):

* Cat: D1 SE
* Low Pit: C2 SW
* Pit: C2 N
* Top Cat: D2 N
* Refinery: E2 S
* Tarp: F2 SE
* Water: G2 NE
* Gens: I2 SW
* Lockers: D3 NE
* Bridge: G3 S
* Underpass: G3 N
* Silos: B4 W
* Water Ramp: G4 N
* Ramp: H4 W
* Washroom: H4 NE
* Dumpster: I4 W
* Gate: J4 NW
* L: C5 NW
* Fire: E5 NW
* Main Road: F5 N
* Short: F5 S
* Jeep: G5 N
* Yellow Crate: H5 W
* Forklift: D6 NE
* Dozer: E6 center
* Packing: F6 NE
* Long: G6 W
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

Callouts already on the board (41):

* Engine: G2 W
* Printer: H3 center
* Office: I3 W
* Top Office: I3 E
* Entrance: E4 N
* L: E4 S
* Top L: E4 E
* Server: C5 SW
* Top Server: C5 NE
* Mid Hop: E6 SW
* Pillars: I6 NE
* Mid Cut: E7 N
* Mid: F7 S
* Dock: G7 N
* Gens: I7 W
* Dark: B8 NW
* Top Ring: C8 SE
* Water: C8 N
* Reactor: D8 center
* Yellow: E8 E
* Big Door: F8 center
* Outer: B9 SW
* Boxes: D9 SW
* Broken: D9 E
* Top Lockers: E9 S
* Alley: G9 NE
* Balcony: H9 S
* Forklift: I9 N
* Shed: I9 SW
* Lights: C10 S
* Lockers: E10 center
* Blue: G10 S
* Top Blue: G10 N
* Top Shed: I10 N
* Pump Station: B11 S
* Con: D11 NE
* Train: F11 N
* Plat: H11 SE
* Flood: C12 SE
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
* Start spawn North start (Engine, Office): F2 center
* Start spawn South start (Statue): F15 center

## Rooftops

Modes: Hardpoint, Search & Destroy. Grid: columns A to J, rows 1 to 5. Grid image: `grid/rooftops-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/rooftops-grid.jpg)

Callouts already on the board (35):

* Back Bar: E1 S
* Scaff: F1 E
* Parking Lot: A2 center
* Vents: B2 NE
* Fans: C2 SW
* Ramp: C2 NE
* Server: D2 S
* Bar: E2 E
* Patio: E2 NW
* Construction: F2 NE
* Pallets: F2 S
* L: G2 S
* Storage: G2 W
* Garden: I2 SW
* God Heady: C3 SE
* Plat: D3 W
* Laundry: E3 W
* Mid Steps: E3 SE
* Top Laundry: E3 N
* Mid: F3 SW
* Mid Cut: F3 N
* Tarp: F3 SE
* Boiler Room: G3 W
* Lights: G3 NE
* Pigeons: G3 SE
* Glass: H3 S
* Mid Ramp: I3 S
* Heli: B4 N
* Square: D4 NW
* Gens: E4 W
* AC: F4 W
* Water Tower: G4 W
* Catwalk: H4 N
* Balcony: I4 W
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

Callouts already on the board (35):

* Elbow: B1 SE
* Shack: D1 SW
* Green Roof: F1 W
* Barracks: G1 center
* Back Heli: J1 S
* Tanker: B2 SE
* Trees: C2 N
* Block: D2 W
* Green: G2 NW
* Top Green: G2 NE
* Open: H2 S
* Medical: J2 N
* Main Gate: A3 SW
* Driveway: C3 NW
* Containers: H3 center
* Heli: I3 NE
* Gate: B4 E
* White Truck: C4 N
* Control: D4 E
* Mid: E4 NE
* Broken: F4 center
* AC: H4 NW
* Gas Tanks: I4 NW
* Silos: D5 NE
* Dome: E5 SE
* Office: E5 NW
* Catwalk: F5 center
* Rails: F5 N
* Mid Alley: G5 N
* Vent: G5 NE
* Server: H5 SW
* Gens: I5 S
* Garage: C6 NW
* South Containers: D6 NW
* Bridge: F6 NW

Objectives:

* Hardpoint P1 "Mid": E3 SE
* Hardpoint P2 "Green": G2 NW
* Hardpoint P3 "Bridge": F5 SW
* Hardpoint P4 "White Truck": C3 S
* Hardpoint P5 "AC": H4 NW
* Start spawn West start (Gate): A3 SE
* Start spawn South-east start: J4 SW

## Coal

Modes: Search & Destroy. Grid: columns A to J, rows 1 to 15. Grid image: `grid/coal-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/coal-grid.jpg)

Callouts already on the board (34):

* Tractors: G1 E
* Broken: D2 SE
* Spawn Truck: F3 SE
* Statue: H3 W
* Beach: A4 E
* Trench: C4 NW
* Bricks: E4 SW
* Barrels: B5 SE
* Open: D6 center
* Coal: H6 SE
* Top Crates: B7 E
* Mid: E7 NE
* Connector: F7 E
* Coal Truck: H7 N
* Top Coal: I7 W
* Steps: A8 E
* Crates: B8 N
* Stockpiles: B8 SE
* Mid Truck: E8 E
* Overpass: H8 W
* Outer: I8 N
* Bottom Tracks: D9 center
* Top Window: E9 SW
* Bridge: F9 NW
* Top Bridge: G9 E
* Secret: H9 S
* Under Bridge: F10 N
* Bed: H10 center
* Underpass: I10 N
* White Cut: B11 E
* Trucks: E11 NE
* White: C12 SW
* Green: F12 SW
* Useless: C14 center

Objectives:

* Search & Destroy A bomb site: H10 N
* Search & Destroy B bomb site: B10 NE
* Start spawn North-east start: G2 NE
* Start spawn South start: E14 SW

## Silkworm

Modes: Search & Destroy. Grid: columns A to J, rows 1 to 12. Grid image: `grid/silkworm-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/silkworm-grid.jpg)

Callouts already on the board (26):

* Court: E2 center
* Storage: F2 E
* Karaoke: E3 S
* Barbecue: G3 W
* Pillars: H3 SE
* Alley Steps: C4 SW
* Bar: H4 W
* Dumpster: A5 center
* Mid Cut: F5 S
* White Truck: G5 SE
* Game Room: I5 SW
* Bricks: B6 N
* Ramp: C6 SE
* Mid Car: E6 W
* Subway: F6 S
* Open: G6 SE
* Alley: B7 center
* Mid Street: E7 NW
* Yellow Brick Road: G7 SE
* Zig: C8 N
* Store: H8 NE
* Long: B9 center
* Short: D9 S
* Crab: F9 SW
* Useless: A10 NE
* Parking Lot: G11 center

Objectives:

* Search & Destroy A bomb site: C6 S
* Search & Destroy B bomb site: I6 N
* Start spawn North-west start: C2 center
* Start spawn South start: F11 NE

## Sources for the current callouts

Gemini research (see `research/`), Gemini research (see `research/`), RankKD MW4 map guide and hill names, the community callout map on Reddit r/modernwarfare4 ("Map callouts - all 6v6 maps"), and the official tac maps on callofduty.com. The exact source for each callout is in the CSV files in callouts/.
