# CoD Ranked Board: everything in one file (Modern Warfare 4 Ranked Play)

This file has every callout and objective on the board, plus the workflow for Antigravity, Gemini, or Claude.

## Callout rules & workflow

`callouts/*.csv` is the single source of truth. When updating callouts:

1. Use physical, descriptive location names that are short and fast to say in comms.
2. Give generic features a landmark identifier (`Mid Steps` not `Steps`, `Medical Stairs` not `Stairs`, `Water Hop` / `Truck Hop` / `Mid Hop` not `Hop Up`, `Conveyor Ramp` / `Loading Ramp` / `Fans Ramp` / `Alley Ramp` not `Ramp`, `Storage Cut` not `Cut`).
3. Avoid bare colors on roads/streets (save colors for buildings/distinct objects) and avoid compass directions (`West Cut`, `North Alley`, etc.).
4. Avoid abbreviations, clipped slang, or cryptic shorthand (`Generators` not `Gens`, `Bulldozer` not `Dozer`, `Semi Truck` not `Semi`, `Balcony` not `Balc`, `Connector` not `Conn`, `Platform` not `Plat`, `Utility` not `Util`, `Scaffold` not `Scaff`; avoid `Zig`, `L`, `Moka`, `KTV`, `Admin`, `Dry`, `Long`, `Triple`).
5. Avoid hill/number codes (`P1`–`P6`, `T1`–`T3`) and redundant `Top`/`Bottom` variants of existing buildings unless genuinely distinct.
6. Only include names actually used by pros or the competitive community (TacMaps.gg, CDL broadcasts & pro listen-ins, RankKD, official tac maps). Every callout needs a real source.
7. Edit `callouts/<map>.csv` directly (place `x,y` on the actual feature, or leave blank to compute from `cell` + `spot`), then run `python3 build.py` to regenerate `board/index.html`, `grid/*-grid.jpg`, `GEMINI.md`, and `gemini.txt`.
8. Open a pull request against `main`. Merging to `main` automatically deploys `board/` to GitHub Pages.

## How the grid works

Each map uses the in game tac map with north up and a grid on top. Columns are letters A to J from west (left) to east (right); every map has 10 columns. Rows are numbers from 1 at the top (north) going south; squares are square, so tall maps have more rows. If you cannot see the image, use the existing callouts and their cells below as landmarks to place new ones.

## Lotus

Modes: Hardpoint, Search & Destroy, Hijack. Grid: columns A to J, rows 1 to 8. Grid image: `grid/lotus-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/lotus-grid.jpg)

Callouts already on the board (36):

* Flowers: B2 SE
* Spawn Street: C2 center
* Landing: D2 N
* Fish Truck: F2 SW
* Water: G2 center
* Houses: B3 NW
* Spawn Tank: D3 NW
* Kitchen: E3 S
* Sushi: E3 W
* Boat: H2 SW
* Fire: H3 S
* Courtyard: B4 center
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
* Street: I5 NW
* Planters: D6 SE
* Gun: E6 SW
* White Truck: G6 N
* Market: G6 SE
* Statue: H6 S
* Alley: E7 E
* Shed: F7 N
* Coffee: G7 W
* Hostel: B2 N
* Gardens: H7 NE
* Balcony: F3 S
* Fire Crates: G3 center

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

Callouts already on the board (37):

* Chopper: C1 S
* Convoy: E1 SE
* Missile Truck: G1 SW
* Nuke: C2 SE
* Hangar: D2 S
* Mid Hop: E2 E
* Showers: E2 S
* Top TV: E2 W
* Maps: F2 SE
* Courtyard: G2 S
* Hut: G2 E
* Generators: H2 E
* Side Road: H2 N
* Semi Truck: C3 S
* Crane: C3 NE
* Oil Tanker: C3 NW
* Balcony: E3 W
* Low Bridge: E3 E (under)
* Mid Window: E3 SE
* Top Bridge: E3 NE
* Basement: F3 center (under)
* Mid Street: G3 SW
* Mid Truck: G3 E
* Gate: H3 SW
* Shack: H3 E
* Water Tower: C4 SE
* Crate: D4 NE
* Fences: D4 S
* Missile Room: F4 NW
* Loading: G4 E
* Loading Ramp: G4 SE
* Statue: H4 E
* Garage: D4 NW
* Mural: I5 NW
* Pipes: F2 SW
* Ladder: F3 NE
* Square: E3 SW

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

Callouts already on the board (32):

* Catwalk: D1 SE
* Pit: C2 N
* Refinery: E2 SE
* Water Stairs: E2 N
* Tarp: F2 SE
* Water Hop: F2 NW
* Water: G2 NE
* Generators: I2 SW
* Pit Ramp: B3 NE
* Pit Box: C3 W
* Lockers: D3 NE
* Fans: F3 NE
* Bridge: G3 S
* Underpass: G3 N (under)
* Silos: B4 W
* Metal Truck: C4 NE
* Washroom: H3 S
* Bridge Ramp: H4 W
* Gate: J4 NW
* Silo Cut: C5 NW
* Fire: E5 NW
* Main Road: F5 N
* Jeep: G5 N
* Dumpster: H5 E
* Yellow Crate: H5 W
* Forklift: D6 NE
* Pallets: D6 S
* Bulldozer: E6 center
* Packing: F6 NE
* Back Alley: H6 S
* Garage: E7 NW
* Warehouse: D5 E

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
* Office: I3 W
* Entrance: E4 N
* Hallway: E4 S
* Street: F4 center
* Control Stairs: B5 S
* Control: C5 center
* Street Cut: G5 center
* Sign: I5 N
* Printer: D6 N
* Pillars: I6 NE
* Control Platform: C7 NW
* Mid Cut: E7 N
* Mid: F7 N
* Generators: H7 NE
* Dark: B8 NW (under)
* Pool: C8 N
* Reactor: D8 center
* Train Door: F8 center
* Cans: B9 NE
* Maintenance: B9 SW
* Boxes: D9 SW
* Broken: D9 E
* Desk: E9 S
* Alley: G9 NE
* Balcony: H9 S
* Forklift: I9 N
* Shed: I9 SW
* Lockers: E10 center
* Blue: G10 S
* Pumps: C11 S
* Connector: D11 NE
* Train: F11 N
* Flood: C12 SE
* Caution: E12 W
* Waste: G12 SW
* Barrels: H12 S
* Statue: F14 N
* Street Door: F5 S
* Blue Platform: H11 SE
* Lights: C10 S

Objectives:

* Hardpoint P1 "Reactor": D8 N
* Hardpoint P2 "Barrels": H12 center
* Hardpoint P3 "Mid": F7 N
* Hardpoint P4 "Flood": C12 E
* Hardpoint P5 "Generators": I7 NW
* Search & Destroy A bomb site: C9 center
* Search & Destroy B bomb site: I10 NE
* Start spawn North start (Engine, Office): F2 center
* Start spawn South start (Statue): F15 center

## Rooftops

Modes: Hardpoint, Search & Destroy. Grid: columns A to J, rows 1 to 5. Grid image: `grid/rooftops-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/rooftops-grid.jpg)

Callouts already on the board (42):

* Scaffold: F1 E
* Parking: A2 center
* Cones: B2 S
* Elevator: B2 NW
* Vents: B2 NE
* Fans: C2 SW
* Fans Ramp: C2 NE
* Electrical: D2 S
* Bar: E2 E
* Patio: E2 N
* Construction: G2 NW
* Pallets: F2 S
* Storage Cut: G2 S
* Storage: G2 SE
* Sandbags: H2 NW
* Garden: I2 SW
* Chopper: B3 S
* Platform: D3 W
* Bins: E3 E
* Connector: E3 SE (under)
* Laundry: E3 W
* Stairwell: E3 SW
* Mid: F3 SW
* Blue Tarp: F3 SE
* Boiler: G3 W
* Lights: G3 NE
* Dark: H3 N (under)
* Glass: H3 S
* Square: D4 NW
* Generators: E4 W
* AC: F4 W
* Water Tower: G4 center
* Dish: H4 center
* Balcony: I4 W
* Graffiti: J4 W
* HVAC: C4 center
* Tower: I4 N
* Mid Cut: F3 N
* Greenhouse: I2 W
* Skylight: H3 center
* Catwalk: H4 N
* Pigeons: G3 SE

Objectives:

* Hardpoint P1 "Laundry": E3 W
* Hardpoint P2 "Fans": C2 W
* Hardpoint P3 "Garden": I2 SW
* Hardpoint P4 "AC": F4 NW
* Hardpoint P5 "Bar": E2 NE
* Hardpoint P6 "Glass": G3 SE
* Search & Destroy A bomb site: F2 NW
* Search & Destroy B bomb site: E4 NE
* Start spawn West start (Parking): A3 E
* Start spawn East start (Graffiti): J3 SW

## Sentry

Modes: Hardpoint. Grid: columns A to J, rows 1 to 6. Grid image: `grid/sentry-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/sentry-grid.jpg)

Callouts already on the board (44):

* Elbow: B1 SE
* Shack: D1 SW
* Overhang: E1 E (under)
* Barracks: G1 center
* Fridge: H1 W
* Tanker: B2 SE
* Block: D2 W
* Trees: D2 NW
* Mid Street: F2 S
* Green: G2 NW
* Freezer: H2 NW
* Medical Stairs: H2 center
* Medical: J2 NW
* Main Gate: A3 SW
* Driveway: C3 NW
* Square: F3 center
* Utility: G3 SE
* Containers: H3 center
* Helipad: I3 NE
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
* Office Hole: E5 W
* Catwalk: F5 center
* Mid Alley: G5 N
* Vent: G5 NE (under)
* Server: H5 SW
* Generators: I5 SW
* Garage: C5 S
* Green Crates: D6 NW
* Bridge: F6 NW
* Depot: I4 NE
* Back Medical: J1 S
* Substation: J5 center
* Fuel: B3 N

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
* Platform: H4 NE
* Barrels: B5 SE
* Radio: E5 center
* Garage: H6 SE
* Gate: D7 E
* Mid Street: E7 NE
* Lockers: F7 E
* Loading: B8 N
* Stockpiles: B10 S
* Catwalk: C8 SW
* Mid Steps: D8 S
* Forklift: F8 W
* Scaffold: G8 NW
* Overpass: H8 W
* Garage Alley: I8 NE
* Conveyor Ramp: C9 center
* Conveyor: F9 NW
* Under Conveyor: F9 S (under)
* Posters: D10 SE
* Truck Hop: F10 NW
* Tunnel: H10 E (under)
* Red: B11 E
* Trucks: E11 NE
* Trash: F11 S
* Sorting: C12 SW
* Wood: E12 N
* Blue: F12 SW
* Office: C14 center
* Chute: D6 center
* Flood Plain: F14 NW

Objectives:

* Search & Destroy A bomb site: H10 N
* Search & Destroy B bomb site: B10 NE
* Start spawn North-east start: G2 NE
* Start spawn South start: E14 SW

## Silkworm

Modes: Search & Destroy. Grid: columns A to J, rows 1 to 12. Grid image: `grid/silkworm-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/silkworm-grid.jpg)

Callouts already on the board (34):

* Court: E2 center
* Warehouse: F2 E
* Pillars: H3 SE
* Secret: I3 NW
* Brick Steps: C4 W
* Dumpster: A5 E
* Bench: E5 S
* Back Truck: G6 NE
* Game Room: I5 SW
* Bricks: B6 N
* Alley Ramp: C6 SE
* ATM: E6 E
* Main Truck: E6 W
* Subway: F6 S (under)
* Music: I6 center
* Back Alley: B7 center
* Main Street: E7 NW
* Store Street: G7 SE
* Counter: I7 SE
* Store: H8 NE
* Crab: F9 SW
* Bar: H9 NW
* Bar Alley: H9 S
* Tents: I9 N
* Bikes: A10 NE
* Tank: F11 N
* Parking: G11 center
* Apartments: B8 center
* Crosswalk: D3 S
* Cars: E8 E
* Apartment Stairs: C8 SE
* Karaoke: E3 S
* Barbecue: G3 W
* Mid Cut: F5 S

Objectives:

* Search & Destroy A bomb site: C6 S
* Search & Destroy B bomb site: I6 N
* Start spawn North-west start: C2 center
* Start spawn South start: F11 NE

## Sources for the current callouts

RankKD MW4 map guides and hill names, TacMaps.gg (MW4), CDL 2027 Kickoff Classic broadcasts and listen-ins, the community callout map on Reddit r/modernwarfare4 ("Map callouts - all 6v6 maps"), and the official tac maps on callofduty.com. The exact source for each callout is in the CSV files in callouts/.
