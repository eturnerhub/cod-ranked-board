# MW4 Ranked Board — Proposed Callouts & Renames (All 8 Maps)

Rebuilt cleanly for Claude Code to review and merge into `eturnerhub/cod-ranked-board` (`callouts/*.csv`, `board/index.html`, and `GEMINI.md`).

## Selection Rules Applied

- **Primary sources only**: Visually verified directly off **[tacmaps.gg](https://www.tacmaps.gg/)** (accounting for rotated maps on Lotus, Reactor U92, Coal, and Silkworm) and cross-checked with **CDL 2027 Kickoff Classic broadcasts & live pro listen-ins** (`@CODLeague`) plus official tac maps.
- **No one-off launch YouTuber filler**: Dropped quirky single-creator early-launch inventions (e.g., Coal `Green`/`Useless`/`Bed`/`Tractors`, Silkworm `Barbecue`/`PC`, Rooftops `God Heady`/`Pigeons`, Sentry `Flag`).
- **No redundant `Top X` / `Bottom X` clutter**: Left off vertical variants when the base location is already named (only kept genuinely distinct areas like `Under Bridge` on Coal and `Showers` on Munition).
- **Actual named locations only**: Skipped generic/vague filler (`Outer`, `Open`, `Back Spawn`, `Front P2`, `Side Door`, `P1`–`P6`, `A/B Bomb`).
- **Validated**: Zero duplicate names against existing `callouts/*.csv`; every rename `old_name` matches an exact row in `callouts/*.csv`; `(x, y)` pre-computed from `(cell, spot)` using each `board/maps/<map>.jpg`'s exact aspect ratio.

## Summary

| Map | File | Existing | New | High | Med | Low | Renames |
|---|---|---:|---:|---:|---:|---:|---:|
| Lotus | `callouts/lotus.csv` | 22 | 11 | 11 | 0 | 0 | 0 |
| Munition | `callouts/munition.csv` | 26 | 7 | 7 | 0 | 0 | 3 |
| Lithium | `callouts/lithium.csv` | 21 | 12 | 12 | 0 | 0 | 2 |
| Reactor U92 | `callouts/reactor-u92.csv` | 28 | 14 | 14 | 0 | 0 | 3 |
| Rooftops | `callouts/rooftops.csv` | 23 | 14 | 14 | 0 | 0 | 3 |
| Sentry | `callouts/sentry.csv` | 27 | 15 | 14 | 1 | 0 | 1 |
| Coal | `callouts/coal.csv` | 16 | 20 | 20 | 0 | 0 | 7 |
| Silkworm | `callouts/silkworm.csv` | 9 | 24 | 24 | 0 | 0 | 4 |
| **Total** | | **172** | **117** | **116** | **1** | **0** | **23** |

## Review Notes

- **Coal `Graffiti` (`B8 N`)**: The original r/modernwarfare4 poster (`u/Swag_Titties`) explicitly noted *"Ignore 'graffiti' that was an accident."* TacMaps.gg labels that building **Loading** (with **Cat** beside it).
- **Coal `Blue Conveyor` (`F12 SW`)**: Renamed to **Blue** per TacMaps.gg (matches the blue building).
- **Sentry `Gate` (`B4 E`)**: Renamed to **Crash** per TacMaps.gg so it doesn't collide with `Main Gate` (`A3 SW`).
- **Silkworm `Convenience Store` (`H8 NE`)**: Renamed to **Store** per CDL casts (also called `7-Eleven` in CDL casts `q2i2aMHR0rs` 17:22, 25:24).

## All New Callouts (CSV)

```csv
map,name,cell,spot,x,y,what_it_is,source,sure
lotus,Yellow Street,C2,SW,0.2170,0.2466,road curving from NW spawn past Flowers toward Spawn Tank,https://www.tacmaps.gg/,high
lotus,Landing,D2,N,0.3500,0.1577,north shoreline boat landing behind Spawn Tank and Sushi,https://www.tacmaps.gg/,high
lotus,Fish Truck,F2,W,0.5170,0.2021,truck parked between Sushi and Water north of Gate,https://www.tacmaps.gg/,high
lotus,Houses,B3,NW,0.1170,0.2924,small houses on west side of NW spawn road,https://www.tacmaps.gg/,high
lotus,Kitchen,E3,SE,0.4830,0.3813,back kitchen room inside Sushi / Restaurant,"https://www.youtube.com/watch?v=mJszG9-zupo (6:35, KOI listen-in)",high
lotus,Boat,H3,NW,0.7170,0.2924,waterfront boat edge on north side of Fire / A site,https://www.tacmaps.gg/,high
lotus,Parking,C4,center,0.2500,0.4716,parking lot and truck between L and Boxes,https://www.tacmaps.gg/,high
lotus,T1,H5,W,0.7170,0.6064,tank on east street outside Fire and East spawn,https://www.tacmaps.gg/,high
lotus,Market,H6,NW,0.7170,0.6966,"building block between Mid Street, Street, and Statue",https://www.tacmaps.gg/,high
lotus,White Truck,G6,W,0.6170,0.7411,truck in alley between Shed and Statue (Drinks on TacMaps),"https://www.youtube.com/watch?v=ujdEUJ3a1kY (6:11, M80 listen-in); https://www.tacmaps.gg/",high
lotus,Planters,D6,SE,0.3830,0.7856,planter boxes along SW wall behind Gun,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=_FdFdbdwNJk (3:51),high
munition,Missile Truck,F1,S,0.5500,0.1766,long missile transporter east of Convoy / B site,https://www.tacmaps.gg/,high
munition,Nuke,C2,SE,0.2830,0.3894,circular tanks north of Crane and west of Hangar,https://www.tacmaps.gg/,high
munition,Showers,E2,SW,0.4170,0.3894,decontamination / shower room beneath Top TV,"https://www.youtube.com/watch?v=ujdEUJ3a1kY (33:08, 37:09)",high
munition,L,H2,SW,0.7170,0.3894,L-shaped room east of Hut and north of Shack,https://www.tacmaps.gg/,high
munition,18-Wheeler,C3,S,0.2500,0.6021,semi-truck between Oil Tanker and Water Tower (also 18),"https://www.youtube.com/watch?v=ujdEUJ3a1kY (32:37, 36:24); https://www.youtube.com/watch?v=TFQfoGqT0pI (27:58, 30:30)",high
munition,Fences,D4,S,0.3500,0.8149,fenced SW boundary between Water Tower and Missile Room,https://www.tacmaps.gg/,high
munition,Ramp,G4,SE,0.6830,0.8149,sloped ramp and truck between Loading and Statue,https://www.tacmaps.gg/,high
lithium,Cat Stairs,D1,NW,0.3170,0.0252,stairs behind Cat along north perimeter,https://www.tacmaps.gg/,high
lithium,Water Stairs,E2,N,0.4500,0.1735,stairs on north side of P1 leading down to Water,https://www.tacmaps.gg/,high
lithium,Refinery,E2,S,0.4500,0.2714,central P1 refinery hall between Lockers and Tarp (P1/Hall on TacMaps),https://www.callofduty.com/guides/modernwarfare4/multiplayer-maps/launch/lithium; https://www.tacmaps.gg/,high
lithium,Water Hop,F2,NW,0.5170,0.1735,hop-up between Water and P1 / Tarp,https://www.tacmaps.gg/,high
lithium,Pit Ramp,B3,NE,0.1830,0.3218,ramp SW of Pit leading down toward Silos,https://www.tacmaps.gg/,high
lithium,Pit Box,C3,W,0.2170,0.3708,alcove between Pit Ramp and Lockers,https://www.tacmaps.gg/,high
lithium,Fans,F3,NE,0.5830,0.3218,east room of central building between Tarp and Bridge,https://www.tacmaps.gg/,high
lithium,Bridge,G3,S,0.6500,0.4197,elevated bridge over Underpass into P3 / Washroom,"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qt5jn8a4twk (38:02); https://www.youtube.com/watch?v=Qn5T4WrqfVE (39:30, 54:16, Empire listen-in); https://www.youtube.com/watch?v=r7NJMFJUgO8 (51:40, OpTic listen-in)",high
lithium,Metal Truck,C4,center,0.2500,0.5191,angled truck parked between Silos and P6,https://www.tacmaps.gg/,high
lithium,Admin,F5,SE,0.5830,0.7163,side office doorway between Packing and Back Alley,https://www.tacmaps.gg/,high
lithium,Dumpster,H5,S,0.7500,0.7163,dumpster at south end of P5 below Yellow Crate,"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qt5jn8a4twk (35:13, 36:01); https://www.youtube.com/watch?v=Qn5T4WrqfVE (52:29)",high
lithium,Pallets,D6,S,0.3500,0.8646,south half of P4 warehouse below Forklift,https://www.tacmaps.gg/,high
reactor-u92,Street,F4,center,0.5500,0.2215,north street between Engine / Office and Mid,https://www.tacmaps.gg/,high
reactor-u92,Sign,I5,N,0.8500,0.2639,overhead pipe corner between Office and Pillars / Gens,https://www.tacmaps.gg/,high
reactor-u92,Control Stairs,B5,S,0.1500,0.3057,west stairs leading up into Server / Control,https://www.tacmaps.gg/,high
reactor-u92,Street Cut,G5,S,0.6500,0.3057,cut connecting north Street east into Gens and Dock,https://www.tacmaps.gg/,high
reactor-u92,Printer,D6,N,0.3500,0.3272,side room on east edge of Server / Control near Mid Cut,https://www.tacmaps.gg/,high
reactor-u92,Control Plat,C7,NW,0.2170,0.3905,elevated platform south of Server / Control overlooking Pool,https://www.tacmaps.gg/,high
reactor-u92,Cans,B9,NE,0.1830,0.5171,corner north of Maintenance west of A bomb site,https://www.tacmaps.gg/,high
reactor-u92,Yellow Boxes,C9,SE,0.2830,0.5589,yellow boxes between Pool / A site and Boxes,https://www.tacmaps.gg/,high
reactor-u92,Desk,E9,S,0.4500,0.5589,north front room of Lockers beside Broken,https://www.tacmaps.gg/,high
reactor-u92,Balc,H9,S,0.7500,0.5589,balcony linking Blue and Shed overlooking B site,https://www.tacmaps.gg/,high
reactor-u92,Blue Boxes,C10,N,0.2500,0.5804,blue boxes between Maintenance and Con / Boxes,https://www.tacmaps.gg/,high
reactor-u92,Zig,D10,S,0.3500,0.6222,hallway connecting Con / Boxes and Lockers,https://www.tacmaps.gg/,high
reactor-u92,Caution,D12,S,0.3500,0.7487,corner exit south of Flood leading toward Statue,https://www.tacmaps.gg/,high
reactor-u92,Waste,G12,SW,0.6170,0.7487,"south corner between Train, Blue, and Statue",https://www.tacmaps.gg/; https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md,high
rooftops,Elevator,B2,NW,0.1170,0.2839,elevator shaft NE of Parking Lot and west of Vents,https://www.tacmaps.gg/,high
rooftops,Cones,B2,SE,0.1830,0.4440,cones area between Parking Lot and Fans,https://www.tacmaps.gg/,high
rooftops,Sandbags,H2,NW,0.7170,0.2839,sandbag headglitch on north lane between Construction and Garden,https://www.tacmaps.gg/,high
rooftops,Storage,G2,SE,0.6830,0.4440,storage room east of L and north of Lights,https://www.tacmaps.gg/; https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md,high
rooftops,Chopper,B3,SE,0.1830,0.6867,SW pad between Parking Lot and Zig,https://www.tacmaps.gg/,high
rooftops,Zig,C3,S,0.2500,0.6867,zig-zag cut south of Fans leading into Square,https://www.tacmaps.gg/,high
rooftops,Stairwell,E3,SW,0.4170,0.6867,stairwell on SW corner of Laundry,https://www.tacmaps.gg/,high
rooftops,Bins,E3,E,0.4830,0.6066,bins on east side of Laundry facing Mid,https://www.tacmaps.gg/,high
rooftops,Conn,E3,SE,0.4830,0.6867,connector between Laundry and AC / B site,https://www.tacmaps.gg/,high
rooftops,Dark,H3,NW,0.7170,0.5265,dark lower room beneath Storage / Balc north of P6,"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=niYYt337IdU (5:22, KOI listen-in)",high
rooftops,Gens,E4,W,0.4170,0.8492,generators west of B site / AC (Box on TacMaps),"https://www.youtube.com/watch?v=mJszG9-zupo (21:43); https://www.youtube.com/watch?v=Ymvx0nv7vjY (18:35, 19:22); https://www.tacmaps.gg/",high
rooftops,Water Tower,G4,W,0.6170,0.8492,tower south of Blue Tarp / east of AC (Water on TacMaps; Tower in CDL),"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=niYYt337IdU (4:49, 5:25, 5:38, KOI listen-in)",high
rooftops,Dish,H4,center,0.7500,0.8492,satellite dish platform between Glass and Balcony,https://www.tacmaps.gg/,high
rooftops,Paint,I4,SE,0.8830,0.9293,paint area south of Graffiti,https://www.tacmaps.gg/,high
sentry,Elbow,B1,SE,0.1830,0.1410,back NW spawn corner behind Tanker,"https://www.youtube.com/watch?v=mJszG9-zupo (1:21:06, 1:21:36, 1:25:02); https://www.youtube.com/watch?v=Ymvx0nv7vjY (2:37, 7:28)",medium
sentry,Overhang,E1,E,0.4830,0.0850,overhang rooftop terrace on west side of Green / Barracks,https://www.tacmaps.gg/,high
sentry,Fridge,H1,NW,0.7170,0.0289,NE room of Barracks / Green,https://www.tacmaps.gg/,high
sentry,Back Meds,J1,S,0.9500,0.1410,back NE corner behind Medical and Heli,https://www.tacmaps.gg/,high
sentry,Trees,D2,NW,0.3170,0.1988,tree cover north of Block near Shack,"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qt5jn8a4twk (49:37, 52:13, 55:23); https://www.youtube.com/watch?v=Ymvx0nv7vjY (8:46)",high
sentry,Freezer,G2,E,0.6830,0.2549,SE room of Green / Barracks,https://www.tacmaps.gg/,high
sentry,Med Stairs,H2,center,0.7500,0.2549,stairs on east side of Green / Barracks facing Heli,https://www.tacmaps.gg/,high
sentry,Mid Street,F2,S,0.5500,0.3109,street between Green / Barracks and Mid / P1,https://www.tacmaps.gg/,high
sentry,Square,F3,center,0.5500,0.4248,square room on NE side of Mid / P1,https://www.tacmaps.gg/,high
sentry,Util,G3,SE,0.6830,0.4808,elevated utility bridge connecting Mid / Broken to AC / P5,https://www.tacmaps.gg/,high
sentry,Tarp,H4,SE,0.7830,0.6507,tarp area SE of AC / P5 and west of Gens,https://www.tacmaps.gg/,high
sentry,Trailer,B5,NW,0.1170,0.7085,trailer along SW wall north of Garage,https://www.tacmaps.gg/,high
sentry,Secret Hole,E5,W,0.4170,0.7646,crawl hole beneath Office / Control between Silos and Dome,https://www.tacmaps.gg/,high
sentry,Green Crates,D6,NW,0.3170,0.8784,two containers between Garage and Dome / Bridge,https://www.tacmaps.gg/,high
sentry,Zig,H6,NW,0.7170,0.8784,zig-zag back lane south of Server leading to Bridge,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qt5jn8a4twk (52:37),high
coal,Bricks,F3,center,0.5500,0.1697,rubble and angled truck between Smokestack / Tube and Statue,https://www.tacmaps.gg/,high
coal,Mud,B4,W,0.1170,0.2376,far-west muddy riverbank flank west of Trench and Barrels,https://www.tacmaps.gg/,high
coal,Plat,H4,NE,0.7830,0.2152,raised platform east of Statue north of Garage,https://www.tacmaps.gg/,high
coal,Radio,E5,center,0.4500,0.3055,square tower / radio base south of Smokestack / Tube,https://www.tacmaps.gg/,high
coal,Garage Alley,I6,center,0.8500,0.3734,far-east exterior alley behind Garage,https://www.tacmaps.gg/,high
coal,Lockers,F7,center,0.5500,0.4413,west side room of Garage overlooking Mid Street,https://www.tacmaps.gg/,high
coal,Dry,G6,center,0.6500,0.3734,interior room between Lockers and main Garage,https://www.tacmaps.gg/,high
coal,Gate,D7,E,0.3830,0.4413,fence / gate line along west side of Mid Street,https://www.tacmaps.gg/,high
coal,Metal,H7,S,0.7500,0.4637,south exit of Garage leading onto Overpass / Bridge,https://www.tacmaps.gg/,high
coal,Skaffold,G8,NW,0.6170,0.4868,scaffolding between Garage / Overpass and Mid,https://www.tacmaps.gg/,high
coal,Fork,F8,N,0.5500,0.4868,forklift spot in Mid west of Skaffold,https://www.tacmaps.gg/,high
coal,Cat,C8,SW,0.2170,0.5316,elevated catwalk between Loading and B site / Stockpiles,"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=aG6B9PCLBxM (19:50, 24:02)",high
coal,Conn Steps,D8,S,0.3500,0.5316,stairs on north side of Bridge leading up from Mid,https://www.tacmaps.gg/,high
coal,Ramp,C9,W,0.2170,0.5771,ramp directly beside B site / P3,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=aG6B9PCLBxM (19:42),high
coal,Under Bridge,F9,S,0.5500,0.5995,ground-level pass-through under central Bridge (P1 Under on TacMaps),https://www.tacmaps.gg/; https://www.youtube.com/watch?v=aG6B9PCLBxM (15:57),high
coal,Truck Hop,F10,NW,0.5170,0.6226,truck hop-up into Bridge / P1 from Trucks,https://www.tacmaps.gg/,high
coal,Posters,D10,SE,0.3830,0.6674,building south of Bridge and west of Trucks,https://www.tacmaps.gg/,high
coal,Red,B11,E,0.1830,0.7129,covered red corridor linking B site / P3 south to Sorting / P5,https://www.tacmaps.gg/,high
coal,Trash,F11,S,0.5500,0.7353,debris corner north of Wood and Blue,https://www.tacmaps.gg/,high
coal,Wood,E12,center,0.4500,0.7808,covered wooden passage between Sorting / P5 and Blue,https://www.tacmaps.gg/,high
silkworm,Warehouse,F2,E,0.5830,0.1354,building directly east of Basketball Court,https://www.tacmaps.gg/,high
silkworm,L,G3,SW,0.6170,0.2554,L-shaped corner between Warehouse / P5 and Pillars,https://www.tacmaps.gg/,high
silkworm,Secret,I3,NW,0.8170,0.1959,back NE alcove behind north end of Pillars,https://www.tacmaps.gg/,high
silkworm,KTV,E4,NW,0.4170,0.2861,karaoke storefront corner on Main Street south of Court,https://www.tacmaps.gg/,high
silkworm,Bricks Steps,C4,SW,0.2170,0.3457,wide stairs linking west Dumpster alley to Main Street,https://www.tacmaps.gg/,high
silkworm,Triple,D5,NW,0.3170,0.3764,three parked cars along north half of Main Street,https://www.tacmaps.gg/,high
silkworm,Bench,E5,S,0.4500,0.4360,bench cover outside NW corner of Subway,https://www.tacmaps.gg/,high
silkworm,Back Truck,G5,SE,0.6830,0.4360,angled truck east of Subway between Pillars and Game Room,https://www.tacmaps.gg/,high
silkworm,Main Truck,D6,SE,0.3830,0.5262,angled truck in middle of Main Street outside Subway,https://www.tacmaps.gg/,high
silkworm,ATM,E6,E,0.4830,0.4965,ATM wall on west side of Subway facing Main Street,https://www.tacmaps.gg/,high
silkworm,Bricks,B6,N,0.1500,0.4667,brick corner between Dumpster and Ramp / A site,https://www.tacmaps.gg/,high
silkworm,Ramp,C6,SE,0.2830,0.5262,ramp directly beside A bomb site / P2,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qt5jn8a4twk (1:16:20); https://www.youtube.com/watch?v=Qn5T4WrqfVE (22:32),high
silkworm,Music,I6,center,0.8500,0.4965,music shop south of Game Room at B bomb site,"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=q2i2aMHR0rs (17:56, 25:24)",high
silkworm,Moka,F7,S,0.5500,0.6165,cafe corner at south end of Subway,https://www.tacmaps.gg/,high
silkworm,Counter,I7,SE,0.8830,0.6165,counter inside Convenience Store,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=q2i2aMHR0rs (29:00),high
silkworm,Zig,C8,N,0.2500,0.6472,zig-zag walkway linking Main Street and Apartment Alley,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qn5T4WrqfVE (16:07),high
silkworm,Bar,H9,NW,0.7170,0.7375,bar corner south of Convenience Store / Yellow,"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qt5jn8a4twk (1:15:43); https://www.youtube.com/watch?v=Qn5T4WrqfVE (18:57); https://www.youtube.com/watch?v=q2i2aMHR0rs (12:57, 16:54)",high
silkworm,Tents,I9,N,0.8500,0.7375,tents directly south of Convenience Store,https://www.tacmaps.gg/,high
silkworm,Bar Alley,H9,SE,0.7830,0.7970,alley running behind Bar toward Parking,https://www.tacmaps.gg/,high
silkworm,Crab,F9,SW,0.5170,0.7970,crab shop at south end of Main Street beside South spawn,https://www.tacmaps.gg/,high
silkworm,Long,B9,center,0.1500,0.7672,long SW alleyway running north into Apartment Alley,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qt5jn8a4twk (1:18:23),high
silkworm,Bikes,A10,NE,0.0830,0.8277,bike alcove in far SW corner off Long,https://www.tacmaps.gg/,high
silkworm,Tank,F11,center,0.5500,0.9478,vehicle / tank in south street at South spawn,https://www.tacmaps.gg/,high
silkworm,Parking,G11,center,0.6500,0.9478,parking lot with cars at South spawn / P4,https://www.tacmaps.gg/; https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md,high
```

## All Renames (CSV)

```csv
map,old_name,new_name,source
munition,Street,Chopper,https://www.tacmaps.gg/
munition,Plat,Balc,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=_FdFdbdwNJk (8:03); https://www.youtube.com/watch?v=ca8dZPHoaDw (1:53)
munition,Mid Window,P2 Window,https://www.youtube.com/watch?v=s7LNXiJizVg (14:23); https://www.youtube.com/watch?v=mph1d7T_myQ (14:21)
lithium,Tractor,Dozer,"https://www.youtube.com/watch?v=Qt5jn8a4twk (37:00, 37:15); https://www.youtube.com/watch?v=Qn5T4WrqfVE (32:02, 49:38, 51:33)"
lithium,Washroom,Blue,https://www.tacmaps.gg/
reactor-u92,Server,Control,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=mph1d7T_myQ (12:53); https://www.youtube.com/watch?v=iR-ZBvlfbe4 (2:19)
reactor-u92,Office,Admin,https://www.tacmaps.gg/; https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md
reactor-u92,Water,Pool,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=mph1d7T_myQ (13:34)
rooftops,Center,Mid,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=mph1d7T_myQ (11:18); https://www.youtube.com/watch?v=_FdFdbdwNJk (13:53)
rooftops,Server,Electrical,https://www.tacmaps.gg/; https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md
rooftops,Blue Tarp,Tarp,https://www.youtube.com/watch?v=niYYt337IdU (1:14:17); https://www.youtube.com/watch?v=mph1d7T_myQ (11:28)
sentry,Gate,Crash,https://www.tacmaps.gg/
coal,Monument,Statue,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=l4Gpl74yvDo (0:15); https://www.youtube.com/watch?v=mph1d7T_myQ (2:36)
coal,Smokestack,Tube,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=l4Gpl74yvDo (0:17)
coal,Service Road,Mid Street,"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qt5jn8a4twk (19:55, 29:11); https://www.youtube.com/watch?v=aG6B9PCLBxM (14:40)"
coal,Graffiti,Loading,https://www.tacmaps.gg/; https://www.reddit.com/r/modernwarfare4/comments/1xg7i89/map_callouts_coal/ (OP confirmed graffiti was accidental)
coal,Conveyor,Bridge,"https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qt5jn8a4twk (12:55, 14:36, 17:22); https://www.youtube.com/watch?v=aG6B9PCLBxM (15:41, 22:12); https://www.youtube.com/watch?v=r7NJMFJUgO8 (17:37, 25:04)"
coal,Blue Conveyor,Blue,https://www.tacmaps.gg/
coal,Foreman's Office,Office,https://www.tacmaps.gg/
silkworm,Basketball Court,Court,https://www.tacmaps.gg/; https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md
silkworm,Apartment Alley,Back Alley,https://www.tacmaps.gg/; https://www.youtube.com/watch?v=Qn5T4WrqfVE (13:53)
silkworm,Yellow Brick Road,Yellow,https://www.tacmaps.gg/
silkworm,Convenience Store,Store,"https://www.youtube.com/watch?v=Qt5jn8a4twk (1:06:57, 1:12:38); https://www.youtube.com/watch?v=q2i2aMHR0rs (16:44, 28:37)"
```
