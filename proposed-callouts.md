# MW4 Ranked Board — Proposed Callouts & Renames (All 8 Maps)

Prepared for Claude Code to review and merge into `eturnerhub/cod-ranked-board` (`callouts/*.csv`, `board/index.html`, and `GEMINI.md`).

> **Validation:** Every new callout name is checked against existing `callouts/*.csv` (zero duplicates). Every rename's `old_name` matches an exact existing row in `callouts/*.csv`. Fractional `(x, y)` coordinates are pre-computed from `(cell, spot)` using each `board/maps/<map>.jpg`'s exact aspect ratio (`rows_exact = height / (width / 10)`), ready for visual verification against `grid/<map>-grid.jpg`.

## Summary

| Map | File | Existing | New | High | Med | Low | Renames |
|---|---|---:|---:|---:|---:|---:|---:|
| Lotus | `callouts/lotus.csv` | 22 | 15 | 11 | 4 | 0 | 0 |
| Munition | `callouts/munition.csv` | 26 | 10 | 7 | 3 | 0 | 7 |
| Lithium | `callouts/lithium.csv` | 21 | 8 | 3 | 5 | 0 | 1 |
| Reactor U92 | `callouts/reactor-u92.csv` | 28 | 14 | 12 | 1 | 1 | 2 |
| Rooftops | `callouts/rooftops.csv` | 23 | 13 | 6 | 6 | 1 | 3 |
| Sentry | `callouts/sentry.csv` | 27 | 9 | 5 | 3 | 1 | 1 |
| Coal | `callouts/coal.csv` | 16 | 20 | 13 | 5 | 2 | 11 |
| Silkworm | `callouts/silkworm.csv` | 9 | 17 | 11 | 6 | 0 | 6 |
| **Total** | | **172** | **106** | **68** | **33** | **5** | **31** |

## Sources Used

- **Harrz** — *The Secret to Winning in MW4: Complete Callout Guide!* (`https://www.youtube.com/watch?v=mph1d7T_myQ`) — all 8 maps
- **Alyus** — *MW4 Callouts for ALL Maps - Competitive Call of Duty* (`https://www.youtube.com/watch?v=_FdFdbdwNJk`) — Coal, Lotus, Munition, Reactor U92, Rooftops, Silkworm
- **SGP Syndicate** — Coal (`l4Gpl74yvDo`), Lotus (`Y69xSa9iqaQ`), Munition (`ca8dZPHoaDw`), Reactor U92 (`iR-ZBvlfbe4`)
- **CDL 2027 Kickoff Classic VODs & Pro Listen-Ins** (`@CODLeague`): `Qt5jn8a4twk`, `TFQfoGqT0pI`, `ujdEUJ3a1kY`, `mJszG9-zupo`, `Ymvx0nv7vjY`, `aG6B9PCLBxM`, `Qn5T4WrqfVE`, `r7NJMFJUgO8`, `2KIbHlVWUVg`, `niYYt337IdU`, `s7LNXiJizVg`, `047EZ7WBgGw`, `q2i2aMHR0rs`, plus Scump Watch Party (`YSn4NDfz-WU`)
- **Official Tac Maps & Community Radar Atlas** — `callofduty.com`, `github.com/Emad4770/mw4-callout-atlas`, `reddit.com/r/modernwarfare4/comments/1xg7i89/map_callouts_coal/`

## Special Notes for Review

- **Coal `Graffiti` (`B8 N`)**: The original r/modernwarfare4 poster (`u/Swag_Titties`) explicitly noted in the post body: *"Ignore 'graffiti' that was an accident."* Both Alyus and SGP Syndicate call that building **Crates** (`Top Crates` / `Steps`).
- **Lotus**: Current RankKD names (`Fish`, `Red`, `Sushi`, `Fire`, `Coffee`, `Gate`, `Mid Tank`) match live CDL pro comms; common guide aliases are `Market` (`Fish`), `Hotel`/`Hostel` (`Red`), and `Restaurant` (`Sushi`).
- **Munition**: `Top Bridge` / `Low Bridge` remain active in CDL casts (`Zig` is also used in S&D guides). `Missile Room` is also called `Garage` in CDL Hardpoint and `War` in S&D guides.
- **Lithium**: `Tractor` is heavily called `Dozer` in CDL casts (`Digger` in Harrz, `Excavator` on official tac map), though `Tractor` is still occasionally heard.
- **Silkworm**: `Convenience Store` is also called `7-Eleven` in CDL casts and `Gas` / `Gas Station` by Alyus; `Game Room` is also called `Vending` by Harrz.

## All New Callouts (CSV)

```csv
map,name,cell,spot,x,y,what_it_is,source,sure
lotus,Concrete,B1,S,0.1500,0.1118,far NW corner behind Flowers / NW spawn (also Walls),https://www.youtube.com/watch?v=_FdFdbdwNJk (2:51),medium
lotus,Milk Truck,F2,W,0.5170,0.2021,parked truck between Sushi and Water north of Gate,https://www.youtube.com/watch?v=_FdFdbdwNJk (3:22); https://www.youtube.com/watch?v=Y69xSa9iqaQ (2:01),high
lotus,Top Sushi,E3,N,0.4500,0.2924,upper floor of Sushi / Restaurant building,https://www.youtube.com/watch?v=Y69xSa9iqaQ (2:05),high
lotus,Kitchen,E3,SE,0.4830,0.3813,back kitchen room inside Sushi / Restaurant,"https://www.youtube.com/watch?v=mJszG9-zupo (6:35, KOI listen-in); https://www.youtube.com/watch?v=mph1d7T_myQ (20:32); https://www.youtube.com/watch?v=_FdFdbdwNJk (3:19)",high
lotus,Balcony,F3,S,0.5500,0.3813,balcony on north side of Fish / Market overlooking Water and Docks,https://www.youtube.com/watch?v=Y69xSa9iqaQ (1:50); https://www.youtube.com/watch?v=_FdFdbdwNJk (4:14),high
lotus,Fire Crates,G3,center,0.6500,0.3369,crates in courtyard between Docks and Fire by A site,https://www.youtube.com/watch?v=Y69xSa9iqaQ (1:45); https://www.youtube.com/watch?v=_FdFdbdwNJk (4:18),high
lotus,Top Fire,H3,N,0.7500,0.2924,upper floor of Fire / P3 building,"https://www.youtube.com/watch?v=mJszG9-zupo (6:20, listen-in); https://www.youtube.com/watch?v=mph1d7T_myQ (19:42); https://www.youtube.com/watch?v=Y69xSa9iqaQ (1:35)",high
lotus,Top Fish,F4,NE,0.5830,0.4271,upper floor of Fish / Market overlooking Mid and Water,https://www.youtube.com/watch?v=TFQfoGqT0pI (15:45); https://www.youtube.com/watch?v=mph1d7T_myQ (20:15),high
lotus,Aquarium,F4,W,0.5170,0.4716,west interior side of Fish / Market,https://www.youtube.com/watch?v=mph1d7T_myQ (20:09),medium
lotus,Fish Window,F4,SW,0.5170,0.5161,upper Fish window overlooking Mid Tank and Mid Street,https://www.youtube.com/watch?v=mph1d7T_myQ (20:17); https://www.youtube.com/watch?v=TFQfoGqT0pI (15:08),medium
lotus,Top Red,D5,center,0.3500,0.6064,second floor of Red / Hotel building over P2,https://www.youtube.com/watch?v=Qt5jn8a4twk (9:15); https://www.youtube.com/watch?v=TFQfoGqT0pI (13:02); https://www.youtube.com/watch?v=ujdEUJ3a1kY (9:19),high
lotus,Top Tank,H5,W,0.7170,0.6064,tank on east street outside Fire and East spawn,https://www.youtube.com/watch?v=mph1d7T_myQ (19:47); https://www.youtube.com/watch?v=Y69xSa9iqaQ (1:18),high
lotus,Planters,E6,NW,0.4170,0.6966,planters between Red / Mid Cut and Gun,https://www.youtube.com/watch?v=_FdFdbdwNJk (3:51),medium
lotus,Top Shed,F6,S,0.5500,0.7856,upper floor of Shed over B bomb site,https://www.youtube.com/watch?v=Y69xSa9iqaQ (1:00); https://www.youtube.com/watch?v=_FdFdbdwNJk (4:45),high
lotus,White Truck,G6,W,0.6170,0.7411,white truck parked between Shed and Statue,"https://www.youtube.com/watch?v=Y69xSa9iqaQ (1:06); https://www.youtube.com/watch?v=ujdEUJ3a1kY (6:11, M80 listen-in)",high
munition,Nuke,F1,S,0.5500,0.1766,long missile transporter east of Convoy / B site (also Missile),https://www.youtube.com/watch?v=_FdFdbdwNJk (8:43); https://www.youtube.com/watch?v=ca8dZPHoaDw (0:36),high
munition,Heli,C2,NW,0.2170,0.2489,NW corner area between Oil Tanker and Street,https://www.youtube.com/watch?v=mph1d7T_myQ (14:53),medium
munition,Top Hangar,D2,N,0.3500,0.2489,upper catwalk inside Hangar (also Top Catwalk),https://www.youtube.com/watch?v=ca8dZPHoaDw (1:42); https://www.youtube.com/watch?v=ujdEUJ3a1kY (40:39); https://www.youtube.com/watch?v=mph1d7T_myQ (15:15),high
munition,Bottom TV,E2,SW,0.4170,0.3894,lower decontamination room beneath Top TV (also Bottom Showers or Hazmat),"https://www.youtube.com/watch?v=_FdFdbdwNJk (7:51); https://www.youtube.com/watch?v=ujdEUJ3a1kY (33:08, 37:09)",high
munition,Pipes,F2,SW,0.5170,0.3894,"ladder connector between Top Bridge, Basement, and Maps (also Ladder)",https://www.youtube.com/watch?v=mph1d7T_myQ (15:45); https://www.youtube.com/watch?v=_FdFdbdwNJk (8:24); https://www.youtube.com/watch?v=ca8dZPHoaDw (2:20),high
munition,18-Wheeler,C3,S,0.2500,0.6021,semi-truck between Oil Tanker and Water Tower (also 18 or God Truck),"https://www.youtube.com/watch?v=ujdEUJ3a1kY (32:37, 36:24); https://www.youtube.com/watch?v=TFQfoGqT0pI (27:58, 30:30); https://www.youtube.com/watch?v=mph1d7T_myQ (14:36)",high
munition,Square,E3,SW,0.4170,0.6021,contested mid square south of Plat and west of Mid Window,https://www.youtube.com/watch?v=mph1d7T_myQ (15:35),medium
munition,Fences,D4,W,0.3170,0.7447,fence line between Water Tower and Crate,https://www.youtube.com/watch?v=ca8dZPHoaDw (1:01),medium
munition,Open,F4,center,0.5500,0.7447,open yard outside Missile Room / A site,https://www.youtube.com/watch?v=ca8dZPHoaDw (1:16); https://www.youtube.com/watch?v=_FdFdbdwNJk (9:10),high
munition,Ramp,F4,SE,0.5830,0.8149,sloped lane and truck connecting Statue / Loading to Missile Room,https://www.youtube.com/watch?v=_FdFdbdwNJk (6:55); https://www.youtube.com/watch?v=ca8dZPHoaDw (1:20),high
lithium,Top Cat,D2,N,0.3500,0.1735,upper catwalk north of Lockers overlooking Pit and Water,https://www.youtube.com/watch?v=mph1d7T_myQ (3:30),medium
lithium,Low Pit,C2,SW,0.2170,0.2714,lower ground in Pit west of Lockers,"https://www.youtube.com/watch?v=r7NJMFJUgO8 (51:34, OpTic listen-in)",medium
lithium,Refinery,E2,S,0.4500,0.2714,central P1 interior hall between Lockers and Tarp,https://www.callofduty.com/guides/modernwarfare4/multiplayer-maps/launch/lithium; https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md,high
lithium,Bridge,G3,S,0.6500,0.4197,elevated overpass over water by P3 (also Overpass),"https://www.youtube.com/watch?v=Qt5jn8a4twk (38:02); https://www.youtube.com/watch?v=Qn5T4WrqfVE (39:30, 54:16, Empire listen-in); https://www.youtube.com/watch?v=r7NJMFJUgO8 (51:40, OpTic listen-in); https://www.youtube.com/watch?v=mph1d7T_myQ (3:02)",high
lithium,Water Ramp,G4,N,0.6500,0.4701,ramp sloping down toward Water / Underpass,https://www.youtube.com/watch?v=047EZ7WBgGw (3:08),medium
lithium,Dumpster,I4,W,0.8170,0.5191,dumpster in sandy yard between Ramp and Gate,"https://www.youtube.com/watch?v=Qt5jn8a4twk (35:13, 36:01); https://www.youtube.com/watch?v=Qn5T4WrqfVE (52:29)",high
lithium,Short,F5,S,0.5500,0.7163,short north exit from P2 Packing toward Main Road,"https://www.youtube.com/watch?v=mph1d7T_myQ (4:08); https://www.youtube.com/watch?v=Qn5T4WrqfVE (55:12, Empire listen-in)",medium
lithium,Long,G6,W,0.6170,0.8157,long back lane east of P2 Packing toward Back Alley,https://www.youtube.com/watch?v=mph1d7T_myQ (4:08),medium
reactor-u92,Printer,H3,center,0.7500,0.1582,small side room off Office (also Copy or Printing Room),https://www.youtube.com/watch?v=_FdFdbdwNJk (11:44); https://www.youtube.com/watch?v=iR-ZBvlfbe4 (0:27); https://www.youtube.com/watch?v=mph1d7T_myQ (12:41),high
reactor-u92,Top Office,I3,E,0.8830,0.1582,second floor of Office overlooking Engine and Gens,https://www.youtube.com/watch?v=ujdEUJ3a1kY (22:55); https://www.youtube.com/watch?v=mph1d7T_myQ (12:38); https://www.youtube.com/watch?v=_FdFdbdwNJk (11:37); https://www.youtube.com/watch?v=iR-ZBvlfbe4 (0:24),high
reactor-u92,Top L,E4,E,0.4830,0.2215,upper window / level of L overlooking North spawn,https://www.youtube.com/watch?v=iR-ZBvlfbe4 (2:35); https://www.youtube.com/watch?v=_FdFdbdwNJk (11:26),high
reactor-u92,Top Server,C5,NE,0.2830,0.2639,upper level of Server / Lab overlooking Reactor hall,"https://www.youtube.com/watch?v=aG6B9PCLBxM (1:38, OpTic listen-in)",high
reactor-u92,Mid Hop,E6,SW,0.4170,0.3690,hop-up and stairs from Mid Cut into Server / Lab,https://www.youtube.com/watch?v=iR-ZBvlfbe4 (2:11),high
reactor-u92,Top Ring,C8,SE,0.2830,0.4956,elevated circular walkway around Reactor pool (also Top Island),"https://www.youtube.com/watch?v=mph1d7T_myQ (13:00, 13:39)",high
reactor-u92,Yellow,E8,E,0.4830,0.4747,giant yellow door between Reactor and Mid / Big Door (also Yellow Door),https://www.youtube.com/watch?v=iR-ZBvlfbe4 (2:00); https://www.youtube.com/watch?v=_FdFdbdwNJk (10:29); https://www.youtube.com/watch?v=aG6B9PCLBxM (5:22),high
reactor-u92,Top Lockers,E9,S,0.4500,0.5589,upper floor of Lockers next to Broken,"https://www.youtube.com/watch?v=mph1d7T_myQ (12:18); https://www.youtube.com/watch?v=aG6B9PCLBxM (1:45, OpTic listen-in)",high
reactor-u92,Balcony,H9,S,0.7500,0.5589,exterior balcony linking Top Blue and Shed (also Balk),https://www.youtube.com/watch?v=iR-ZBvlfbe4 (1:02); https://www.youtube.com/watch?v=_FdFdbdwNJk (9:54),high
reactor-u92,Top Shed,I9,SE,0.8830,0.5589,roof / top of Shed overlooking B site and Forklift,https://www.youtube.com/watch?v=iR-ZBvlfbe4 (0:59),high
reactor-u92,Top Blue,G10,N,0.6500,0.5804,upper floor of Blue building overlooking Train and Alley,https://www.youtube.com/watch?v=ujdEUJ3a1kY (16:27); https://www.youtube.com/watch?v=aG6B9PCLBxM (0:57); https://www.youtube.com/watch?v=_FdFdbdwNJk (9:52); https://www.youtube.com/watch?v=iR-ZBvlfbe4 (1:17),high
reactor-u92,Lights,C10,S,0.2500,0.6222,small room with window between Flood and A site / Boxes (also Small),https://www.youtube.com/watch?v=iR-ZBvlfbe4 (1:34); https://www.youtube.com/watch?v=mph1d7T_myQ (13:22),high
reactor-u92,Closet,D10,center,0.3500,0.6013,small closet / cubby between Con and Boxes,"https://www.youtube.com/watch?v=mph1d7T_myQ (13:14, 13:45)",low
reactor-u92,Plat,H11,SE,0.7830,0.6854,raised platform between Barrels and Forklift / B site,https://www.youtube.com/watch?v=mph1d7T_myQ (12:27); https://www.youtube.com/watch?v=Qn5T4WrqfVE (2:32),medium
rooftops,Back Bar,E1,S,0.4500,0.2014,back north lane behind Bar and Patio,https://www.youtube.com/watch?v=mJszG9-zupo (23:28); https://www.youtube.com/watch?v=mph1d7T_myQ (10:33),high
rooftops,Storage,G2,W,0.6170,0.3640,room east of Construction / L and north of Boiler Room,https://www.youtube.com/watch?v=mph1d7T_myQ (11:12); https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md,high
rooftops,God Heady,C3,SE,0.2830,0.6867,vent headglitch down Fan Steps between Fans and Square,https://www.youtube.com/watch?v=_FdFdbdwNJk (12:45),medium
rooftops,Top Laundry,E3,N,0.4500,0.5265,upper level of Laundry,https://www.youtube.com/watch?v=mJszG9-zupo (32:15),high
rooftops,Mid Kitchen,E3,E,0.4830,0.6066,kitchen room off Mid / Laundry,https://www.youtube.com/watch?v=mJszG9-zupo (24:39); https://www.youtube.com/watch?v=Ymvx0nv7vjY (17:40),low
rooftops,Mid Steps,E3,SE,0.4830,0.6867,steps between P4 / AC and Laundry,https://www.youtube.com/watch?v=mph1d7T_myQ (9:53),medium
rooftops,Mid Cut,F3,N,0.5500,0.5265,central cut between Pallets and Center / Laundry,https://www.youtube.com/watch?v=mJszG9-zupo (29:20),medium
rooftops,Pigeons,G3,SE,0.6830,0.6867,P6 hill / skylight area west of Glass,https://www.youtube.com/watch?v=mph1d7T_myQ (11:38); https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md,high
rooftops,Mid Ramp,I3,S,0.8500,0.6867,ramp from East spawn up toward Glass and Garden,https://www.youtube.com/watch?v=_FdFdbdwNJk (15:09),medium
rooftops,Heli,B4,N,0.1500,0.7692,SW area between Parking Lot and Gens / Square,https://www.youtube.com/watch?v=mph1d7T_myQ (9:32),medium
rooftops,Gens,E4,W,0.4170,0.8492,generators on south side west of B site / AC (also Gennies),"https://www.youtube.com/watch?v=mJszG9-zupo (21:43); https://www.youtube.com/watch?v=Ymvx0nv7vjY (18:35, 19:22); https://www.youtube.com/watch?v=mph1d7T_myQ (9:35); https://www.youtube.com/watch?v=_FdFdbdwNJk (13:50)",high
rooftops,Water Tower,G4,W,0.6170,0.8492,tower south of Blue Tarp / east of AC (also Tower or Top Tower),"https://www.youtube.com/watch?v=niYYt337IdU (4:49, 5:25, 5:38, KOI listen-in); https://www.youtube.com/watch?v=mph1d7T_myQ (11:30); https://www.youtube.com/watch?v=_FdFdbdwNJk (13:38)",high
rooftops,Catwalk,H4,N,0.7500,0.7692,elevated catwalk between Glass / P6 and Balcony / Graffiti,https://www.youtube.com/watch?v=mph1d7T_myQ (11:55),medium
sentry,Elbow,B1,SE,0.1830,0.1410,back NW elbow spawn corner behind Tanker,"https://www.youtube.com/watch?v=mJszG9-zupo (1:21:06, 1:21:36, 1:25:02); https://www.youtube.com/watch?v=Ymvx0nv7vjY (2:37, 7:28)",medium
sentry,Green Roof,F1,W,0.5170,0.0850,rooftop terrace on west side of Green / Barracks,https://www.youtube.com/watch?v=mph1d7T_myQ (7:28),medium
sentry,Back Heli,J1,S,0.9500,0.1410,back NE corner behind Medical and Heli,https://www.youtube.com/watch?v=mph1d7T_myQ (7:39),high
sentry,Trees,C2,N,0.2500,0.1988,tree cover on NW side near Block and Shack,"https://www.youtube.com/watch?v=Qt5jn8a4twk (49:37, 52:13, 55:23); https://www.youtube.com/watch?v=Ymvx0nv7vjY (8:46)",high
sentry,Top Green,G2,NE,0.6830,0.1988,second floor of Green / Barracks building over P2,https://www.youtube.com/watch?v=mph1d7T_myQ (7:15); https://www.youtube.com/watch?v=Qt5jn8a4twk (54:16),high
sentry,Open,H2,S,0.7500,0.3109,"open courtyard between Green, Containers, and Heli","https://www.youtube.com/watch?v=Qt5jn8a4twk (55:00, 55:45, KOI listen-in); https://www.youtube.com/watch?v=Ymvx0nv7vjY (4:01, KOI listen-in)",medium
sentry,Zig,G3,S,0.6500,0.4808,elevated zig-zag connector between Mid and AC / Containers,https://www.youtube.com/watch?v=Qt5jn8a4twk (52:37),low
sentry,Rails,F5,N,0.5500,0.7085,railed upper end of Catwalk entering Mid / P1,https://www.youtube.com/watch?v=mph1d7T_myQ (8:22),high
sentry,South Containers,D6,NW,0.3170,0.8784,two containers between Garage and P3 Bridge,https://www.youtube.com/watch?v=mph1d7T_myQ (8:54),high
coal,Tractors,G1,SE,0.6830,0.0564,vehicles at back of NE spawn,https://www.youtube.com/watch?v=mph1d7T_myQ (0:57),medium
coal,Spawn Truck,F3,center,0.5500,0.1697,angled truck outside NE spawn,https://www.youtube.com/watch?v=_FdFdbdwNJk (0:25),medium
coal,Beach,B4,W,0.1170,0.2376,far-west riverbank flank (also Sand or River),https://www.youtube.com/watch?v=l4Gpl74yvDo (0:25); https://www.youtube.com/watch?v=mph1d7T_myQ (1:15),high
coal,Plat,H4,NE,0.7830,0.2152,raised ledge beside Statue / NE spawn,https://www.youtube.com/watch?v=mph1d7T_myQ (2:36),low
coal,Open,D6,center,0.3500,0.3734,exposed yard west of Mid,https://www.youtube.com/watch?v=_FdFdbdwNJk (0:38); https://www.youtube.com/watch?v=l4Gpl74yvDo (0:39); https://www.youtube.com/watch?v=r7NJMFJUgO8 (24:00),high
coal,Top Crates,B7,SE,0.1830,0.4637,upper floor of Crates building (also Top Boxes),https://www.youtube.com/watch?v=l4Gpl74yvDo (0:39); https://www.youtube.com/watch?v=_FdFdbdwNJk (0:45),high
coal,Connector,F7,E,0.5830,0.4413,L-shaped room between Mid and Coal / Garage (also Con or L),"https://www.youtube.com/watch?v=_FdFdbdwNJk (0:58); https://www.youtube.com/watch?v=l4Gpl74yvDo (1:43, 2:06)",high
coal,Coal Truck,H7,NW,0.7170,0.4189,flatbed coal truck inside Garage / Coal,https://www.youtube.com/watch?v=l4Gpl74yvDo (2:06),high
coal,Top Coal,H7,NE,0.7830,0.4189,upper mezzanine inside Coal / Garage (also Upper Garage),https://www.youtube.com/watch?v=l4Gpl74yvDo (2:06); https://www.youtube.com/watch?v=YSn4NDfz-WU (15:33); https://www.youtube.com/watch?v=mph1d7T_myQ (2:23),high
coal,Steps,B8,NW,0.1170,0.4868,stairs leading up into Crates building,https://www.youtube.com/watch?v=l4Gpl74yvDo (0:45),high
coal,Mid Truck,E8,center,0.4500,0.5092,angled truck in middle of Service Road,https://www.youtube.com/watch?v=_FdFdbdwNJk (0:25),medium
coal,Outer,I8,N,0.8500,0.4868,far-east exterior lane and steps by Coal (also Outer Coal),https://www.youtube.com/watch?v=_FdFdbdwNJk (1:14); https://www.youtube.com/watch?v=l4Gpl74yvDo (1:55),high
coal,Bottom Tracks,D9,W,0.3170,0.5771,"lower west end of bridge into B site (also Bottom Bridge, Low Tracks, Bottom Cat)",https://www.youtube.com/watch?v=mph1d7T_myQ (1:33); https://www.youtube.com/watch?v=_FdFdbdwNJk (1:44); https://www.youtube.com/watch?v=l4Gpl74yvDo (0:50),high
coal,Top Window,E9,S,0.4500,0.5995,bridge window / hop-up overlooking Mid and Trucks,https://www.youtube.com/watch?v=aG6B9PCLBxM (23:22); https://www.youtube.com/watch?v=Qt5jn8a4twk (25:30); https://www.youtube.com/watch?v=_FdFdbdwNJk (2:31),medium
coal,Under Bridge,F9,S,0.5500,0.5995,ground-level pass-through under central bridge,https://www.youtube.com/watch?v=aG6B9PCLBxM (15:57),high
coal,Top Bridge,G9,E,0.6830,0.5771,upper east end of bridge over A site (also Top Tracks or Top Cat),"https://www.youtube.com/watch?v=aG6B9PCLBxM (15:41, 22:12); https://www.youtube.com/watch?v=r7NJMFJUgO8 (25:04); https://www.youtube.com/watch?v=YSn4NDfz-WU (12:03); https://www.youtube.com/watch?v=l4Gpl74yvDo (1:53)",high
coal,Secret,H9,S,0.7500,0.5995,climb-up route from A side into Top Bridge / Top Tracks,"https://www.youtube.com/watch?v=_FdFdbdwNJk (1:28); https://www.youtube.com/watch?v=YSn4NDfz-WU (9:41, 17:40)",medium
coal,Street,G10,W,0.6170,0.6450,lane between Mid / Trucks and A bomb site,https://www.youtube.com/watch?v=l4Gpl74yvDo (1:48); https://www.youtube.com/watch?v=aG6B9PCLBxM (14:44),low
coal,Bed,H10,center,0.7500,0.6450,A bomb site area under east structure (also Pillars in Hardpoint),https://www.youtube.com/watch?v=_FdFdbdwNJk (1:21); https://www.youtube.com/watch?v=l4Gpl74yvDo (1:50); https://www.youtube.com/watch?v=mph1d7T_myQ (2:10),high
coal,White Cut,B11,E,0.1830,0.7129,covered lane from B site to White / Sorting (also B Cut or Back Alley),https://www.youtube.com/watch?v=l4Gpl74yvDo (1:05); https://www.youtube.com/watch?v=aG6B9PCLBxM (16:31),high
silkworm,Storage,F2,E,0.5830,0.1354,building directly east of Basketball Court (also Boxes),https://www.youtube.com/watch?v=mph1d7T_myQ (5:51); https://www.youtube.com/watch?v=_FdFdbdwNJk (17:05),high
silkworm,Karaoke,E3,S,0.4500,0.2554,karaoke bar corner on Main Street south of Basketball Court,"https://www.youtube.com/watch?v=mph1d7T_myQ (5:39, 6:02)",medium
silkworm,Barbecue,G3,W,0.6170,0.2257,corner east of P5 between Storage and Pillars,https://www.youtube.com/watch?v=mph1d7T_myQ (5:59),medium
silkworm,Alley Steps,C4,SW,0.2170,0.3457,wide staircase linking Dumpster / west alley to Main Street (also Brick Steps),https://www.youtube.com/watch?v=mph1d7T_myQ (5:23); https://www.youtube.com/watch?v=_FdFdbdwNJk (16:12),high
silkworm,Bar,H4,W,0.7170,0.3159,bar counter area along east lane south of Pillars,"https://www.youtube.com/watch?v=Qt5jn8a4twk (1:15:43); https://www.youtube.com/watch?v=Qn5T4WrqfVE (18:57); https://www.youtube.com/watch?v=q2i2aMHR0rs (12:57, 16:54)",medium
silkworm,Mid Cut,F5,S,0.5500,0.4360,central glass-roofed cut through Subway / P1 linking Main Street to B side,https://www.youtube.com/watch?v=_FdFdbdwNJk (16:27); https://www.youtube.com/watch?v=q2i2aMHR0rs (21:11),high
silkworm,White Truck,G5,SE,0.6830,0.4360,angled white truck between Subway / Mid Cut and B site (also Milk),https://www.youtube.com/watch?v=_FdFdbdwNJk (16:30),high
silkworm,Bricks,B6,N,0.1500,0.4667,brick area between Dumpster and Ramp / A site,https://www.youtube.com/watch?v=_FdFdbdwNJk (16:08),medium
silkworm,Mid Car,E6,SW,0.4170,0.5262,angled cars parked in middle of Main Street outside Subway,"https://www.youtube.com/watch?v=_FdFdbdwNJk (15:45); https://www.youtube.com/watch?v=q2i2aMHR0rs (24:23, 29:16)",high
silkworm,Ramp,C6,SE,0.2830,0.5262,ramp right beside A bomb site / P2,https://www.youtube.com/watch?v=mph1d7T_myQ (5:16); https://www.youtube.com/watch?v=_FdFdbdwNJk (16:10); https://www.youtube.com/watch?v=Qt5jn8a4twk (1:16:20); https://www.youtube.com/watch?v=Qn5T4WrqfVE (22:32),high
silkworm,Open,G6,SE,0.6830,0.5262,"open plaza between Subway, Game Room / PC, and Convenience Store",https://www.youtube.com/watch?v=_FdFdbdwNJk (16:41),high
silkworm,Zig,C8,N,0.2500,0.6472,zig-zag walkway linking Main Street and Apartment Alley,https://www.youtube.com/watch?v=mph1d7T_myQ (5:06); https://www.youtube.com/watch?v=_FdFdbdwNJk (15:54); https://www.youtube.com/watch?v=Qn5T4WrqfVE (16:07),high
silkworm,Long,B9,center,0.1500,0.7672,long SW alleyway running north into Apartment Alley (also Deep Alley),https://www.youtube.com/watch?v=mph1d7T_myQ (4:53); https://www.youtube.com/watch?v=_FdFdbdwNJk (15:36); https://www.youtube.com/watch?v=Qt5jn8a4twk (1:18:23),high
silkworm,Short,D9,S,0.3500,0.7970,short SW cut beside Crab between South spawn and Long,https://www.youtube.com/watch?v=_FdFdbdwNJk (15:34),medium
silkworm,Crab,F9,SW,0.5170,0.7970,crab restaurant at south end of Main Street by South spawn (also Ramen),https://www.youtube.com/watch?v=mph1d7T_myQ (4:27); https://www.youtube.com/watch?v=_FdFdbdwNJk (15:23),high
silkworm,Useless,A10,NE,0.0830,0.8277,dead-end SW corner alcove off Long (also Square),https://www.youtube.com/watch?v=_FdFdbdwNJk (16:00),medium
silkworm,Parking Lot,G11,center,0.6500,0.9478,parking lot with cars at South spawn / P4,https://www.youtube.com/watch?v=mph1d7T_myQ (4:24); https://www.youtube.com/watch?v=_FdFdbdwNJk (15:30); https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md,high
```

## All Renames (CSV)

```csv
map,old_name,new_name,source
munition,Side Road,Curve,https://www.youtube.com/watch?v=ca8dZPHoaDw (0:19)
munition,Hut,L,https://www.youtube.com/watch?v=_FdFdbdwNJk (8:53); https://www.youtube.com/watch?v=ca8dZPHoaDw (0:24)
munition,Maps,Office,https://www.youtube.com/watch?v=_FdFdbdwNJk (8:35); https://www.youtube.com/watch?v=ca8dZPHoaDw (2:10)
munition,Basement,Lab,https://www.youtube.com/watch?v=mph1d7T_myQ (15:47)
munition,Plat,Balcony,https://www.youtube.com/watch?v=_FdFdbdwNJk (8:03); https://www.youtube.com/watch?v=ca8dZPHoaDw (1:53)
munition,Mid Window,P2 Window,https://www.youtube.com/watch?v=s7LNXiJizVg (14:23); https://www.youtube.com/watch?v=mph1d7T_myQ (14:21)
munition,Missile Room,War,https://www.youtube.com/watch?v=_FdFdbdwNJk (7:02); https://www.youtube.com/watch?v=ca8dZPHoaDw (1:08)
lithium,Tractor,Dozer,"https://www.youtube.com/watch?v=Qt5jn8a4twk (37:00, 37:15); https://www.youtube.com/watch?v=Qn5T4WrqfVE (32:02, 49:38, 51:33)"
reactor-u92,Server,Lab,https://www.youtube.com/watch?v=iR-ZBvlfbe4 (2:19); https://www.youtube.com/watch?v=_FdFdbdwNJk (11:13)
reactor-u92,Maintenance,Outer,https://www.youtube.com/watch?v=iR-ZBvlfbe4 (1:45); https://www.youtube.com/watch?v=_FdFdbdwNJk (10:50)
rooftops,Center,Mid,https://www.youtube.com/watch?v=mph1d7T_myQ (11:18); https://www.youtube.com/watch?v=_FdFdbdwNJk (13:53)
rooftops,Blue Tarp,Tarp,https://www.youtube.com/watch?v=niYYt337IdU (1:14:17); https://www.youtube.com/watch?v=mph1d7T_myQ (11:28)
rooftops,Garden,Greenhouse,https://www.youtube.com/watch?v=mph1d7T_myQ (10:57); https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md
sentry,White Truck,Flag,"https://www.youtube.com/watch?v=mph1d7T_myQ (6:55, 8:46)"
coal,Kitchen,Broken,https://www.youtube.com/watch?v=mph1d7T_myQ (1:05); https://www.youtube.com/watch?v=_FdFdbdwNJk (0:16); https://www.youtube.com/watch?v=l4Gpl74yvDo (0:20)
coal,Monument,Statue,https://www.youtube.com/watch?v=l4Gpl74yvDo (0:15); https://www.youtube.com/watch?v=mph1d7T_myQ (2:36)
coal,Smokestack,Bricks,https://www.youtube.com/watch?v=_FdFdbdwNJk (0:20); https://www.youtube.com/watch?v=l4Gpl74yvDo (0:17)
coal,Garage,Coal,https://www.youtube.com/watch?v=_FdFdbdwNJk (1:09); https://www.youtube.com/watch?v=l4Gpl74yvDo (2:00); https://www.youtube.com/watch?v=YSn4NDfz-WU (15:33)
coal,Service Road,Mid,"https://www.youtube.com/watch?v=Qt5jn8a4twk (19:55, 29:11); https://www.youtube.com/watch?v=aG6B9PCLBxM (14:40); https://www.youtube.com/watch?v=_FdFdbdwNJk (2:35); https://www.youtube.com/watch?v=l4Gpl74yvDo (1:41)"
coal,Graffiti,Crates,https://www.reddit.com/r/modernwarfare4/comments/1xg7i89/map_callouts_coal/ (OP notes graffiti was an accident); https://www.youtube.com/watch?v=l4Gpl74yvDo (0:34); https://www.youtube.com/watch?v=_FdFdbdwNJk (0:45)
coal,Conveyor,Bridge,"https://www.youtube.com/watch?v=Qt5jn8a4twk (12:55, 14:36, 17:22); https://www.youtube.com/watch?v=aG6B9PCLBxM (15:41, 22:12); https://www.youtube.com/watch?v=r7NJMFJUgO8 (17:37, 25:04); https://www.youtube.com/watch?v=_FdFdbdwNJk (1:36)"
coal,Under Structure,Underpass,https://www.youtube.com/watch?v=mph1d7T_myQ (2:05)
coal,Sorting,White,https://www.youtube.com/watch?v=_FdFdbdwNJk (2:03); https://www.youtube.com/watch?v=l4Gpl74yvDo (1:05)
coal,Blue Conveyor,Green,https://www.youtube.com/watch?v=l4Gpl74yvDo (1:22); https://www.youtube.com/watch?v=_FdFdbdwNJk (2:12)
coal,Foreman's Office,Useless,https://www.youtube.com/watch?v=_FdFdbdwNJk (2:16); https://www.youtube.com/watch?v=l4Gpl74yvDo (1:17)
silkworm,Basketball Court,Court,https://www.youtube.com/watch?v=mph1d7T_myQ (5:47); https://www.youtube.com/watch?v=_FdFdbdwNJk (17:09); https://github.com/Emad4770/mw4-callout-atlas/blob/main/mw4_callouts/CALLOUTS.md
silkworm,Apartment Alley,Alley,https://www.youtube.com/watch?v=mph1d7T_myQ (4:58); https://www.youtube.com/watch?v=_FdFdbdwNJk (16:04); https://www.youtube.com/watch?v=Qt5jn8a4twk (1:07:20)
silkworm,Main Street,Mid Street,https://www.youtube.com/watch?v=Qn5T4WrqfVE (16:07); https://www.youtube.com/watch?v=q2i2aMHR0rs (24:07)
silkworm,Game Room,PC,"https://www.youtube.com/watch?v=_FdFdbdwNJk (16:38, 16:56)"
silkworm,Yellow Brick Road,Shopping,https://www.youtube.com/watch?v=mph1d7T_myQ (6:06)
silkworm,Convenience Store,Store,"https://www.youtube.com/watch?v=mph1d7T_myQ (6:33); https://www.youtube.com/watch?v=Qt5jn8a4twk (1:06:57, 1:12:38); https://www.youtube.com/watch?v=q2i2aMHR0rs (16:44, 28:37)"
```
