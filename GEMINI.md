# CoD Ranked Board: everything in one file (Modern Warfare 4 Ranked Play)

This file has every callout and objective on the board, plus our unified naming system and workflow for Antigravity, Gemini, or Claude.

## Unified Callout Naming System & Workflow

`callouts/*.csv` is the single source of truth. Follow all 6 naming rules when adding or updating callouts:

1. **Official CoD POIs & physical truth first:** Anchor major areas on the official Call of Duty tac-map POIs (`Smokestack`, `Conveyor`, `Excavator`, `Back Gate`, `Fuel Depot`, etc.) and physical structures actually visible in-game. Drop redundant filler words (`Basketball Court` -> `Court`, `Convenience Store` -> `Store`, `Foreman's Office` -> `Office`, `Parking Lot` -> `Parking`), never change what a spot actually is.
2. **Full, plain English words — zero clipped slang or cryptic shorthand:** Never clip a word itself (`Generators` not `Gens`, `Excavator`/`Bulldozer` not `Dozer`, `Semi Truck` not `Semi`, `Balcony` not `Balc`, `Connector` not `Conn`, `Platform` not `Plat`, `Utility` not `Util`, `Scaffold` not `Scaff`). Avoid cryptic letters/jargon (`L`, `Zig`, `Moka`, `KTV`, `Admin`, `Dry`, `Long`, `Short`, `Triple`). Everyday acronyms (`AC`, `ATM`, `HVAC`, `TV`) and universal FPS `Mid` are fine.
3. **Competitive connector grammar (`[Anchor] + [Feature]`):** Always prefix generic traversal features with their parent landmark or lane: `[Anchor] Stairs` / `[Anchor] Steps` (`Apartment Stairs`, `Control Stairs`, `Medical Stairs`, `Water Stairs`, `Mid Steps`, `Brick Steps`), `[Anchor] Ramp` (`Conveyor Ramp`, `Bridge Ramp`, `Loading Ramp`, `Pit Ramp`, `Fans Ramp`, `Alley Ramp`), `[Anchor] Cut` (`Mid Cut`, `Silo Cut`, `Storage Cut`, `Street Cut`), `[Anchor] Hop Up` (`Water Hop Up`, `Truck Hop Up`, `Mid Hop Up`), `[Anchor] Door` / `[Anchor] Window` (`Train Door`, `Street Door`, `Mid Window`), and `[Anchor] Alley` / `[Anchor] Street`.
4. **Verticality & elevation (`level=over` ↑ / `level=under` ↓):** Label multi-story buildings once on the map (`Red`, `Sushi`, `Office`, `Boiler`) and use spoken `Top [Location]` / `Bottom [Location]` in comms. When a two-story or split-level structure has distinct upper and lower callouts, tag elevated/upstairs spots `level=over` (renders with an upward chevron `^`) and below-grade tunnels, basements, or underpasses `level=under` (renders in the recessed dashed + downward chevron `v` style).
5. **Anti-clutter & disambiguation:** No compass directions (`North`, `South`, `East`, `West`), no hill/site codes (`P1`–`P6`, `T1`–`T3`), no `Spawn`-based callout names (spawns flip — anchor on permanent landmarks like `Hostel Street` and `Sushi Tank`), no bare colors on roads/streets (save colors for buildings/objects like `Red`, `Blue`, `Green`, `White Truck`, `Yellow Crate`), and no cross-source duplicate synonyms.
6. **Weight tiers & build validation:** Assign `weight` (`1` Main buildings, main streets, major areas, and top callouts; `2` Side streets, alleys, doorways/gates, stairs/ramps/cuts, and secondary spots; `3` Vehicles, boxes/crates, and smaller cover spots) and place `x,y` directly on the feature in `callouts/<map>.csv` (or leave blank to compute from `cell` + `spot`). Run `python3 build.py` to regenerate `board/index.html`, `grid/*-grid.jpg`, `GEMINI.md`, and `gemini.txt` — `build.py` automatically validates naming rules and scans every map image for uncovered playable areas (`--gap-dist` to tune sensitivity). Open a pull request against `main`; merging deploys `board/` to GitHub Pages.

## How the grid works

Each map uses the in game tac map with north up and a grid on top. Columns are letters A to J from west (left) to east (right); every map has 10 columns. Rows are numbers from 1 at the top (north) going south; squares are square, so tall maps have more rows. If you cannot see the image, use the existing callouts and their cells below as landmarks to place new ones.

## Lotus

Modes: Hardpoint, Search & Destroy, Hijack. Grid: columns A to J, rows 1 to 8. Official CoD POIs: Alley, Boathouse, Fish Market, Hostel, Residential. Grid image: `grid/lotus-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/lotus-grid.jpg)

Callouts already on the board (36):

* Flowers: B2 SE
* Hostel Street: C2 center
* Landing: D2 N
* Fish Truck: F2 SW
* Water: G2 center
* Houses: B3 NW
* Sushi Tank: D3 N
* Kitchen: E3 S
* Sushi: E3 center
* Boat: H2 SW
* Fire: H4 N
* Courtyard: B4 center
* Parking: C4 S
* Boxes: D4 center
* Gate: E4 NE
* Fish: F4 SE
* Docks: G4 N
* Benches: I4 NE
* Broken: I4 S
* Red: D5 center
* Mid Cut: F5 W
* Mid Tank: E4 S
* Mid Street: F5 center
* Street: I5 NW
* Planters: D6 SE
* Gun: E6 W
* White Truck: G6 N
* Statue: H6 S
* Alley: E7 E
* Shed: F7 N
* Coffee: G7 W
* Hostel: B2 N
* Gardens: I7 NW
* Balcony: F3 S (over)
* Dock Crates: G3 center
* Fire Tank: H5 W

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

Modes: Hardpoint, Search & Destroy, Hijack. Grid: columns A to J, rows 1 to 5. Official CoD POIs: Convoy, Garage, Missile Cache, Mural, Research Room, Water Tower. Grid image: `grid/munition-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/munition-grid.jpg)

Callouts already on the board (37):

* Chopper: C1 SE
* Convoy: E1 S
* Missile Truck: F1 SE
* Nuke: C2 E
* Hangar: D2 S
* Mid Hop Up: E2 E
* Showers: E2 SW (under)
* Top TV: E2 W (over)
* Maps: F2 SE (over)
* Courtyard: G2 S
* Hut: G2 E
* Generators: H2 SE
* Side Road: H2 NE
* Semi Truck: C3 S
* Crane: C2 SE
* Oil Tanker: C3 NW
* Balcony: E3 NW (over)
* Low Bridge: E2 SE (under)
* Mid Window: E3 SE (over)
* Top Bridge: E2 SE (over)
* Basement: F3 NE (under)
* Mid Street: G3 S
* Mid Truck: G3 center
* Gate: H3 SW
* Shack: H3 E
* Water Tower: C4 SE
* Crate: D4 NE
* Fences: D4 S
* Missile Room: E4 NE
* Loading: G4 E
* Loading Ramp: H4 S
* Statue: H4 E
* Garage: D4 NW
* Mural: I5 NW
* Pipes: F2 S (under)
* Ladder: F3 NE
* Square: E3 W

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

Modes: Hardpoint, Hijack. Grid: columns A to J, rows 1 to 7. Official CoD POIs: Back Gate, Excavator, Refinery, Silos. Grid image: `grid/lithium-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/lithium-grid.jpg)

Callouts already on the board (32):

* Catwalk: D1 SE (over)
* Pit: C2 N
* Refinery: E2 SE
* Water Stairs: E2 N
* Tarp: G2 SW
* Water Hop Up: F2 N
* Water: G2 NE
* Generators: I2 SW
* Pit Ramp: B3 NE
* Pit Box: C3 W
* Lockers: D3 NE
* Fans: G3 W
* Bridge: G3 S (over)
* Underpass: G3 N (under)
* Silos: B4 W
* Metal Truck: C4 NE
* Washroom: H3 S
* Bridge Ramp: H4 W
* Back Gate: J4 W
* Silo Cut: C5 N
* Fire: E5 NW
* Main Road: F5 N
* Jeep: G5 N
* Dumpster: I5 W
* Yellow Crate: H5 W
* Forklift: D6 NE
* Pallets: D6 S
* Scoop: E6 center
* Packing: F6 NE
* Back Alley: H6 S
* Garage: E7 center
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
* Start spawn East start (Back Gate): J4 SW
* Start spawn West start (Silos): A4 NE

## Reactor U92

Modes: Hardpoint, Search & Destroy. Grid: columns A to J, rows 1 to 16. Official CoD POIs: Loading Dock, Reactor Hall, Statue, Train Cars, Train Engine, Transformers. Grid image: `grid/reactor-u92-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/reactor-u92-grid.jpg)

Callouts already on the board (39):

* Engine: G2 W
* Office: I3 W
* Entrance: E4 N
* Hallway: E4 S
* Street: F4 center
* Control Stairs: B6 NW
* Control: C5 center
* Street Cut: G5 center
* Sign: I5 N
* Printer: D6 N
* Pillars: I6 NE
* Control Platform: C7 NW (over)
* Mid Cut: E7 N
* Mid: F7 center
* Generators: H7 NE
* Dark: B8 NW (under)
* Pool: C8 N
* Reactor: D8 center
* Train Door: F8 center
* Cans: B9 NE
* Maintenance: B9 S
* Boxes: D9 SW
* Broken: D9 E
* Desk: E9 S
* Alley: H9 NW
* Balcony: H9 S (over)
* Forklift: I9 NW
* Shed: H9 SE
* Lockers: E10 center
* Blue: G11 center
* Connector: D11 NE
* Train: F11 N
* Flood: C12 N
* Caution: E12 W
* Barrels: G12 E
* Statue: F14 N
* Street Door: F5 S
* Blue Platform: H11 SE (over)
* Lights: C10 S

Coverage gap scan candidates (playable floor far from any callout):

* B11 W (`0.1050, 0.6614`) — 1.56 grid cells from Maintenance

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

Modes: Hardpoint, Search & Destroy. Grid: columns A to J, rows 1 to 5. Official CoD POIs: Center, HVAC, Parking Lot, Patio, Skylight. Grid image: `grid/rooftops-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/rooftops-grid.jpg)

Callouts already on the board (40):

* Scaffold: F1 E (over)
* Parking: A2 E
* Cones: B2 S
* Elevator: B2 NW
* Vents: C2 NW
* Fans: C2 S
* Fans Ramp: D2 NW
* Electrical: D2 S
* Bar: F2 W
* Patio: E2 N
* Construction: G2 center
* Pallets: F2 S
* Storage Cut: G2 S
* Storage: G2 SE
* Sandbags: H2 center
* Garden: I2 SW
* Chopper: B3 SE
* Platform: D3 center
* Bins: F3 W
* Connector: E3 SE (under)
* Laundry: E3 N
* Stairwell: D3 SE
* Mid: F3 SW
* Blue Tarp: F3 SE
* Boiler: G3 W
* Lights: H3 NW
* Dark: H3 N (under)
* Glass: H3 S
* Square: D4 NE
* Generators: E4 center
* AC: F4 W
* Water Tower: G4 E
* Dish: H4 center
* Balcony: I4 center (over)
* Graffiti: J4 W
* HVAC: C4 center
* Tower: I4 N
* Mid Cut: F3 N
* Catwalk: H4 N (over)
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

Modes: Hardpoint. Grid: columns A to J, rows 1 to 6. Official CoD POIs: Barracks, Control Center, Driveway, Fuel Depot, Generator. Grid image: `grid/sentry-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/sentry-grid.jpg)

Callouts already on the board (40):

* Elbow: B1 SE
* Shack: D1 SW
* Overhang: E1 E (under)
* Barracks: F1 S
* Fridge: H1 W
* Tanker: B2 E
* Block: C2 SE
* Trees: D2 center
* Mid Street: F2 S
* Freezer: G2 E
* Medical Stairs: H2 center
* Medical: I2 N
* Main Gate: A3 S
* Driveway: C3 SW
* Jeep: C3 N
* Square: F3 E
* Utility: G3 S
* Containers: H3 NW
* Helipad: J2 SW
* Crash: B4 N
* White Truck: C4 NE
* Mid: E4 center
* Broken: F4 E
* AC: H4 NW
* Tarp: I4 S
* Trailer: A5 center
* Silos: D5 NW
* Office: F5 NW
* Office Hole: E5 W
* Catwalk: F5 E (over)
* Mid Alley: G5 N
* Vent: G5 E (under)
* Server: H5 SW
* Generators: I5 center
* Garage: C5 SW
* Green Crates: D6 N
* Bridge: F6 W
* Fuel Depot: I4 E
* Back Medical: J1 S
* Substation: J5 center

Objectives:

* Hardpoint P1 "Mid": E3 SE
* Hardpoint P2 "Barracks": G2 NW
* Hardpoint P3 "Bridge": F5 SW
* Hardpoint P4 "White Truck": C3 S
* Hardpoint P5 "AC": H4 NW
* Start spawn West start (Crash): A3 SE
* Start spawn South-east start: J4 SW

## Coal

Modes: Search & Destroy. Grid: columns A to J, rows 1 to 15. Official CoD POIs: Conveyor, Foreman's Office, Garage, Smokestack, Stockpiles, Trucks. Grid image: `grid/coal-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/coal-grid.jpg)

Callouts already on the board (36):

* Kitchen: D2 SE
* Bricks: F3 SE
* Statue: H4 NW
* Mud: B4 W
* Trench: C4 NW
* Smokestack: E4 center
* Platform: I4 W
* Barrels: C5 NW
* Radio: E5 center
* Garage: I7 W
* Gate: E7 W
* Mid Street: E7 NE
* Lockers: G7 W
* Loading: B7 SE
* Stockpiles: B10 E
* Catwalk: C8 center (over)
* Mid Steps: D8 S
* Mid Truck: E8 E
* Scaffold: G8 NW (over)
* Overpass: H8 SW (over)
* Garage Alley: I8 E
* Conveyor Ramp: C9 center
* Conveyor: E9 center (over)
* Under Conveyor: G9 W (under)
* Posters: D10 SE
* Truck Hop Up: F10 NW
* Tunnel: H10 center (under)
* Red: B11 E
* Trucks: E11 NE
* Trash: F11 S
* Sorting: C12 W
* Wood: E12 N
* Blue: F12 center
* Office: C14 E
* Chute: D6 W
* Flood Plain: F14 center

Objectives:

* Search & Destroy A bomb site: H10 N
* Search & Destroy B bomb site: B10 NE
* Start spawn North-east start: G2 NE
* Start spawn South start: E14 SW

## Silkworm

Modes: Search & Destroy. Grid: columns A to J, rows 1 to 12. Official CoD POIs: Apartment Alley, Basketball Court, Convenience Store, Game Room, Main Street. Grid image: `grid/silkworm-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/silkworm-grid.jpg)

Callouts already on the board (34):

* Court: E2 center
* Warehouse: F2 E
* Pillars: H3 SE
* Secret: I3 NW
* Brick Steps: C4 W
* Dumpster: B5 W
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
* Counter: I7 W
* Store: H7 SE
* Crab: F9 SW
* Bar: H8 SE
* Bar Alley: H9 S
* Tents: I9 N
* Bikes: A10 center
* Tank: F11 N
* Parking: H11 W
* Apartments: B8 center
* Crosswalk: D3 S
* Cars: E8 E
* Apartment Stairs: D8 W
* Karaoke: E3 S
* Barbecue: G3 W
* Mid Cut: F5 S

Objectives:

* Search & Destroy A bomb site: C6 S
* Search & Destroy B bomb site: I6 N
* Start spawn North-west start: C2 center
* Start spawn South start: F11 NE

## Sources for the current callouts

Official Call of Duty MW4 map guides (callofduty.com), RankKD MW4 map guides and hill names, TacMaps.gg (MW4), CDL 2027 Kickoff Classic broadcasts and listen-ins, and the community callout map on Reddit r/modernwarfare4 ("Map callouts - all 6v6 maps"). The exact source for each callout is in the CSV files in callouts/.
