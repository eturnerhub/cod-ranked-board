#!/usr/bin/env python3
"""Sync callouts/*.csv and objectives.csv to board/index.html, grid/*-grid.jpg, GEMINI.md, and gemini.txt.

Edit callouts/<map>.csv (leave x,y blank to auto-compute from cell+spot), then run:
    python3 build.py
"""

import argparse
from collections import deque
import csv
import json
import math
import os
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
CALLOUTS_DIR = ROOT / "callouts"
BOARD_HTML = ROOT / "board" / "index.html"
MAPS_DIR = ROOT / "board" / "maps"
GRID_DIR = ROOT / "grid"
OBJECTIVES_CSV = ROOT / "objectives.csv"

MAPS = [
    ("lotus", "Lotus", ["Hardpoint", "Search & Destroy", "Hijack"]),
    ("munition", "Munition", ["Hardpoint", "Search & Destroy", "Hijack"]),
    ("lithium", "Lithium", ["Hardpoint", "Hijack"]),
    ("reactor-u92", "Reactor U92", ["Hardpoint", "Search & Destroy"]),
    ("rooftops", "Rooftops", ["Hardpoint", "Search & Destroy"]),
    ("sentry", "Sentry", ["Hardpoint"]),
    ("coal", "Coal", ["Search & Destroy"]),
    ("silkworm", "Silkworm", ["Search & Destroy"]),
]

DX = {"W": 0.17, "NW": 0.17, "SW": 0.17, "center": 0.50, "N": 0.50, "S": 0.50, "E": 0.83, "NE": 0.83, "SE": 0.83}
DY = {"N": 0.17, "NW": 0.17, "NE": 0.17, "center": 0.50, "W": 0.50, "E": 0.50, "S": 0.83, "SW": 0.83, "SE": 0.83}

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
]


def load_font(size: int):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def cell_to_xy(map_id: str, cell: str, spot: str) -> tuple[float, float]:
    with Image.open(MAPS_DIR / f"{map_id}.jpg") as im:
        rows_exact = im.height / (im.width / 10.0)
    col = ord(cell[0].upper()) - 65
    row = int(cell[1:]) - 1
    x = max(0.01, min(0.99, (col + DX[spot]) / 10.0))
    y = max(0.01, min(0.99, (row + DY[spot]) / rows_exact))
    return round(x, 4), round(y, 4)


def load_callouts(map_id: str) -> list[dict]:
    path = CALLOUTS_DIR / f"{map_id}.csv"
    rows = []
    seen = set()
    dirty = False
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            name = r["name"].strip()
            cell = r["cell"].strip().upper()
            spot = r["spot"].strip()
            if name.lower() in seen:
                raise ValueError(f"Duplicate callout '{name}' in {path}")
            seen.add(name.lower())
            if spot not in DX:
                raise ValueError(f"Invalid spot '{spot}' for '{name}' in {path}")
            if not r["x"].strip() or not r["y"].strip():
                x, y = cell_to_xy(map_id, cell, spot)
                r["x"], r["y"] = f"{x:.4f}", f"{y:.4f}"
                dirty = True
            else:
                x, y = round(float(r["x"]), 4), round(float(r["y"]), 4)
            w_raw = (r.get("weight") or "2").strip()
            weight = int(w_raw) if w_raw in ("1", "2", "3") else 2
            level = (r.get("level") or "").strip().lower()
            if level not in ("", "under"):
                raise ValueError(f"Invalid level '{level}' for '{name}' in {path}")
            rows.append({
                "name": name,
                "cell": cell,
                "spot": spot,
                "x": x,
                "y": y,
                "weight": weight,
                "level": level,
                "source": r["source"].strip(),
            })
    if dirty:
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["name", "cell", "spot", "x", "y", "weight", "level", "source"])
            w.writeheader()
            for r in rows:
                w.writerow({
                    "name": r["name"],
                    "cell": r["cell"],
                    "spot": r["spot"],
                    "x": f"{r['x']:.4f}",
                    "y": f"{r['y']:.4f}",
                    "weight": str(r["weight"]),
                    "level": r["level"],
                    "source": r["source"],
                })
    return rows


def update_board_html(all_callouts: dict[str, list[dict]]) -> None:
    html = BOARD_HTML.read_text(encoding="utf-8")
    m = re.search(r"(const DATA = )(\{.*?\})(;\s*$)", html, flags=re.M)
    if not m:
        raise RuntimeError("Could not find 'const DATA = {...};' in board/index.html")
    data = json.loads(m.group(2))
    for map_id, rows in all_callouts.items():
        if map_id in data["maps"]:
            data["maps"][map_id]["callouts"] = [
                (
                    [r["name"], round(r["x"], 4), round(r["y"], 4), r["weight"], r["level"]]
                    if r["level"]
                    else [r["name"], round(r["x"], 4), round(r["y"], 4), r["weight"]]
                )
                for r in rows
            ]
            data["maps"][map_id].pop("lanes", None)
    data["order"] = sorted(data["order"], key=lambda k: data["maps"][k]["name"].lower())
    new_json = json.dumps(data, separators=(",", ":"), ensure_ascii=False)
    html = html[: m.start(2)] + new_json + html[m.end(2) :]
    BOARD_HTML.write_text(html, encoding="utf-8")


def draw_grid_image(map_id: str, map_name: str, rows: list[dict]) -> int:
    """Render grid/<map_id>-grid.jpg matching the repo's 1512 x (H + 166) layout."""
    with Image.open(MAPS_DIR / f"{map_id}.jpg") as base:
        base = base.convert("RGB")
        mw, mh = base.size

    pad_x = 56
    pad_top = 110
    pad_bot = 56
    cw, ch = mw + pad_x * 2, mh + pad_top + pad_bot
    cell_px = mw / 10.0
    num_rows = math.ceil(mh / cell_px)

    canvas = Image.new("RGB", (cw, ch), (12, 14, 16))
    canvas.paste(base, (pad_x, pad_top))

    overlay = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)

    # Grid lines
    for c in range(11):
        gx = int(round(pad_x + c * cell_px))
        odraw.line([(gx, pad_top), (gx, pad_top + mh)], fill=(255, 255, 255, 95), width=1)
    for r in range(num_rows + 1):
        gy = int(round(pad_top + min(mh, r * cell_px)))
        odraw.line([(pad_x, gy), (pad_x + mw, gy)], fill=(255, 255, 255, 95), width=1)

    canvas = Image.alpha_composite(canvas.convert("RGBA"), overlay).convert("RGB")
    draw = ImageDraw.Draw(canvas)

    f_title = load_font(34)
    f_axis = load_font(28)
    f_lbl = load_font(21)

    header = f"{map_name.upper()}   north is up   yellow = callouts already on the board"
    draw.text((pad_x, 16), header, font=f_title, fill=(245, 185, 45))

    # Column letters (top and bottom)
    for c in range(10):
        ch_lbl = chr(65 + c)
        cx = pad_x + (c + 0.5) * cell_px
        bbox = draw.textbbox((0, 0), ch_lbl, font=f_axis)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((cx - tw / 2, pad_top - 42), ch_lbl, font=f_axis, fill=(235, 235, 230))
        draw.text((cx - tw / 2, pad_top + mh + 12), ch_lbl, font=f_axis, fill=(235, 235, 230))

    # Row numbers (left and right)
    for r in range(num_rows):
        r_lbl = str(r + 1)
        ry_top = pad_top + r * cell_px
        ry_bot = pad_top + min(mh, (r + 1) * cell_px)
        cy = (ry_top + ry_bot) / 2
        bbox = draw.textbbox((0, 0), r_lbl, font=f_axis)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        draw.text((pad_x / 2 - tw / 2, cy - th / 2 - 2), r_lbl, font=f_axis, fill=(235, 235, 230))
        draw.text((pad_x + mw + pad_x / 2 - tw / 2, cy - th / 2 - 2), r_lbl, font=f_axis, fill=(235, 235, 230))

    # Place callout dots + non-overlapping labels
    placed_boxes: list[tuple[float, float, float, float]] = []

    def overlaps(box):
        x0, y0, x1, y1 = box
        if x0 < pad_x + 2 or x1 > pad_x + mw - 2 or y0 < pad_top + 2 or y1 > pad_top + mh - 2:
            return 10_000
        area = 0.0
        for bx0, by0, bx1, by1 in placed_boxes:
            ox = max(0.0, min(x1, bx1) - max(x0, bx0))
            oy = max(0.0, min(y1, by1) - max(y0, by0))
            area += ox * oy
        return area

    # Draw dots first, reserve dot boxes so labels don't cover dots
    pts = []
    for row in rows:
        px = pad_x + row["x"] * mw
        py = pad_top + row["y"] * mh
        pts.append((row["name"], px, py))
        placed_boxes.append((px - 7, py - 7, px + 7, py + 7))

    for name, px, py in pts:
        # Yellow dot with dark border
        draw.ellipse((px - 6, py - 6, px + 6, py + 6), fill=(250, 190, 35), outline=(0, 0, 0), width=2)

    for name, px, py in pts:
        bbox = draw.textbbox((0, 0), name, font=f_lbl)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        candidates = [
            (px + 10, py - th / 2 - 2),         # right
            (px - tw - 10, py - th / 2 - 2),    # left
            (px - tw / 2, py - th - 11),        # above
            (px - tw / 2, py + 9),              # below
            (px + 10, py - th - 8),             # NE
            (px + 10, py + 7),                  # SE
            (px - tw - 10, py - th - 8),        # NW
            (px - tw - 10, py + 7),             # SW
        ]
        best_xy = candidates[0]
        best_pen = float("inf")
        for cx, cy in candidates:
            box = (cx - 3, cy - 2, cx + tw + 3, cy + th + 2)
            pen = overlaps(box)
            if pen < best_pen:
                best_pen = pen
                best_xy = (cx, cy)
                if pen == 0:
                    break
        tx, ty = best_xy
        placed_boxes.append((tx - 3, ty - 2, tx + tw + 3, ty + th + 2))
        draw.text(
            (tx, ty),
            name,
            font=f_lbl,
            fill=(255, 255, 255),
            stroke_width=3,
            stroke_fill=(0, 0, 0),
        )

    out_path = GRID_DIR / f"{map_id}-grid.jpg"
    canvas.save(out_path, quality=90, optimize=True)
    return num_rows


OFFICIAL_COD_POIS = {
    "coal": ["Conveyor", "Foreman's Office", "Garage", "Smokestack", "Stockpiles", "Trucks"],
    "lithium": ["Back Gate", "Excavator", "Refinery", "Silos"],
    "lotus": ["Alley", "Boathouse", "Fish Market", "Hostel", "Residential"],
    "munition": ["Convoy", "Garage", "Missile Cache", "Mural", "Research Room", "Water Tower"],
    "reactor-u92": ["Loading Dock", "Reactor Hall", "Statue", "Train Cars", "Train Engine", "Transformers"],
    "rooftops": ["Center", "HVAC", "Parking Lot", "Patio", "Skylight"],
    "sentry": ["Barracks", "Control Center", "Driveway", "Fuel Depot", "Generator"],
    "silkworm": ["Apartment Alley", "Basketball Court", "Convenience Store", "Game Room", "Main Street"],
}

BANNED_CALLOUTS = {
    "gens", "dozer", "semi", "steps", "stairs", "ramp", "cut", "hop", "hop up",
    "balc", "conn", "plat", "util", "scaff", "zig", "l", "moka", "ktv",
    "admin", "dry", "long", "short", "triple", "useless",
}
COMPASS_RE = re.compile(r"\b(north|south|east|west)\b", re.I)
CODE_RE = re.compile(r"\b([PT][1-6])\b")
SPAWN_RE = re.compile(r"\bspawn\b", re.I)


def xy_to_cell_spot(x: float, y: float, rows_exact: float) -> tuple[str, str]:
    col_f = x * 10.0
    row_f = y * rows_exact
    col = max(0, min(9, int(col_f)))
    row = max(0, min(int(math.ceil(rows_exact)) - 1, int(row_f)))
    fx, fy = col_f - col, row_f - row
    h = "W" if fx < 0.33 else ("E" if fx > 0.67 else "")
    v = "N" if fy < 0.33 else ("S" if fy > 0.67 else "")
    spot = (v + h) if (v or h) else "center"
    return f"{chr(65 + col)}{row + 1}", spot


def validate_callouts(map_id: str, rows: list[dict]) -> list[str]:
    """Validate callouts against the 6-rule naming system."""
    warnings: list[str] = []
    for r in rows:
        name = r["name"].strip()
        if name.lower() in BANNED_CALLOUTS:
            warnings.append(f"banned/clipped/generic name '{name}'")
        if COMPASS_RE.search(name):
            warnings.append(f"compass direction in '{name}'")
        if CODE_RE.search(name):
            warnings.append(f"hill/site code in '{name}'")
        if SPAWN_RE.search(name):
            warnings.append(f"spawn-based name '{name}' (spawns flip; use permanent landmark)")
    return warnings


def detect_coverage_gaps(
    map_id: str,
    rows: list[dict],
    objs: list[dict],
    min_dist_cells: float = 1.25,
    min_area: int = 12,
) -> list[dict]:
    """Detect uncovered playable areas directly from the map tac-image.

    Uses bright white/cyan map-perimeter flood-fill to exclude out-of-bounds areas,
    local stripe-contrast filtering to exclude unplayable hatched roofs, and playable
    reachability from existing callouts to ignore isolated rooftop skylights.
    """
    with Image.open(MAPS_DIR / f"{map_id}.jpg") as im:
        im = im.convert("RGB")
        mw, mh = im.size
        rows_exact = mh / (mw / 10.0)
        ww = 280
        wh = max(60, int(round(ww * mh / mw)))
        small = im.resize((ww, wh), Image.Resampling.BILINEAR)
        px = small.load()

    wall = [[False] * ww for _ in range(wh)]
    for y in range(wh):
        for x in range(ww):
            r, g, b = px[x, y]
            if (r + g + b) >= 420 or (b >= 175 and g >= 155):
                wall[y][x] = True

    ext = [[False] * ww for _ in range(wh)]
    q: deque[tuple[int, int]] = deque()
    for x in range(ww):
        for y in (0, wh - 1):
            if not wall[y][x] and not ext[y][x]:
                ext[y][x] = True
                q.append((x, y))
    for y in range(wh):
        for x in (0, ww - 1):
            if not wall[y][x] and not ext[y][x]:
                ext[y][x] = True
                q.append((x, y))
    while q:
        x0, y0 = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x1, y1 = x0 + dx, y0 + dy
            if 0 <= x1 < ww and 0 <= y1 < wh and not ext[y1][x1] and not wall[y1][x1]:
                ext[y1][x1] = True
                q.append((x1, y1))

    nx = 100
    ny = max(20, int(round(nx * mh / mw)))
    playable = [[False] * nx for _ in range(ny)]
    for gy in range(2, ny - 2):
        for gx in range(2, nx - 2):
            sx = int((gx + 0.5) / nx * ww)
            sy = int((gy + 0.5) / ny * wh)
            if sx < 3 or sx >= ww - 3 or sy < 3 or sy >= wh - 3 or ext[sy][sx]:
                continue
            rs = bs = cnt = diffs = dcnt = ext_cnt = 0
            for dy in range(-2, 3):
                for dx in range(-2, 3):
                    if ext[sy + dy][sx + dx]:
                        ext_cnt += 1
                    r, g, b = px[sx + dx, sy + dy]
                    rs += r
                    bs += b
                    cnt += 1
                    if dx < 2 and dy < 2:
                        r1, g1, b1 = px[sx + dx + 1, sy + dy]
                        r2, g2, b2 = px[sx + dx, sy + dy + 1]
                        diffs += (
                            abs(r - r1) + abs(g - g1) + abs(b - b1)
                            + abs(r - r2) + abs(g - g2) + abs(b - b2)
                        )
                        dcnt += 2
            if ext_cnt > 2:
                continue
            mr, mb = rs / cnt, bs / cnt
            avg_diff = diffs / dcnt
            if avg_diff < 34 and (mb >= mr + 2):
                playable[gy][gx] = True

    reach = [[False] * nx for _ in range(ny)]
    rq: deque[tuple[int, int]] = deque()
    for r in rows:
        gx = max(2, min(nx - 3, int(r["x"] * nx)))
        gy = max(2, min(ny - 3, int(r["y"] * ny)))
        for dy in range(-2, 3):
            for dx in range(-2, 3):
                if playable[gy + dy][gx + dx] and not reach[gy + dy][gx + dx]:
                    reach[gy + dy][gx + dx] = True
                    rq.append((gx + dx, gy + dy))
    while rq:
        x0, y0 = rq.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            x1, y1 = x0 + dx, y0 + dy
            if 0 <= x1 < nx and 0 <= y1 < ny and playable[y1][x1] and not reach[y1][x1]:
                reach[y1][x1] = True
                rq.append((x1, y1))

    pts = [(r["x"] * 10.0, r["y"] * rows_exact, r["name"]) for r in rows]
    for o in objs:
        if o["mode"].strip() == "Start spawn":
            pts.append((float(o["x"]) * 10.0, float(o["y"]) * rows_exact, o["objective"].strip()))

    far = [[False] * nx for _ in range(ny)]
    dist_map = [[0.0] * nx for _ in range(ny)]
    near_map = [[""] * nx for _ in range(ny)]
    for gy in range(2, ny - 2):
        for gx in range(2, nx - 2):
            if not reach[gy][gx]:
                continue
            if sum(reach[gy + dy][gx + dx] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))) < 3:
                continue
            cx = (gx + 0.5) / nx * 10.0
            cy = (gy + 0.5) / ny * rows_exact
            best_d, best_n = 999.0, ""
            for px_c, py_c, nm in pts:
                d = math.hypot(cx - px_c, cy - py_c)
                if d < best_d:
                    best_d, best_n = d, nm
            dist_map[gy][gx] = best_d
            near_map[gy][gx] = best_n
            if best_d >= min_dist_cells:
                far[gy][gx] = True

    vis = [[False] * nx for _ in range(ny)]
    gaps: list[dict] = []
    for gy in range(ny):
        for gx in range(nx):
            if not far[gy][gx] or vis[gy][gx]:
                continue
            cq: deque[tuple[int, int]] = deque([(gx, gy)])
            vis[gy][gx] = True
            comp = []
            while cq:
                x0, y0 = cq.popleft()
                comp.append((x0, y0))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    x1, y1 = x0 + dx, y0 + dy
                    if 0 <= x1 < nx and 0 <= y1 < ny and far[y1][x1] and not vis[y1][x1]:
                        vis[y1][x1] = True
                        cq.append((x1, y1))
            if len(comp) < min_area:
                continue
            best_pt = max(comp, key=lambda c: dist_map[c[1]][c[0]])
            fx = round((best_pt[0] + 0.5) / nx, 4)
            fy = round((best_pt[1] + 0.5) / ny, 4)
            cell, spot = xy_to_cell_spot(fx, fy, rows_exact)
            gaps.append({
                "cell": cell,
                "spot": spot,
                "x": fx,
                "y": fy,
                "dist": round(dist_map[best_pt[1]][best_pt[0]], 2),
                "area": len(comp),
                "nearest": near_map[best_pt[1]][best_pt[0]],
            })
    gaps.sort(key=lambda g: -g["dist"])
    return gaps


def regenerate_gemini_docs(
    all_callouts: dict[str, list[dict]],
    grid_rows: dict[str, int],
    objs_by_map: dict[str, list[dict]],
    gaps_by_map: dict[str, list[dict]],
) -> None:
    lines = [
        "# CoD Ranked Board: everything in one file (Modern Warfare 4 Ranked Play)",
        "",
        "This file has every callout and objective on the board, plus our unified naming system and workflow for Antigravity, Gemini, or Claude.",
        "",
        "## Unified Callout Naming System & Workflow",
        "",
        "`callouts/*.csv` is the single source of truth. Follow all 6 naming rules when adding or updating callouts:",
        "",
        "1. **Official CoD POIs & physical truth first:** Anchor major areas on the official Call of Duty tac-map POIs (`Smokestack`, `Conveyor`, `Excavator`, `Back Gate`, `Fuel Depot`, etc.) and physical structures actually visible in-game. Drop redundant filler words (`Basketball Court` -> `Court`, `Convenience Store` -> `Store`, `Foreman's Office` -> `Office`, `Parking Lot` -> `Parking`), never change what a spot actually is.",
        "2. **Full, plain English words — zero clipped slang or cryptic shorthand:** Never clip a word itself (`Generators` not `Gens`, `Excavator`/`Bulldozer` not `Dozer`, `Semi Truck` not `Semi`, `Balcony` not `Balc`, `Connector` not `Conn`, `Platform` not `Plat`, `Utility` not `Util`, `Scaffold` not `Scaff`). Avoid cryptic letters/jargon (`L`, `Zig`, `Moka`, `KTV`, `Admin`, `Dry`, `Long`, `Short`, `Triple`). Everyday acronyms (`AC`, `ATM`, `HVAC`, `TV`) and universal FPS `Mid` are fine.",
        "3. **Competitive connector grammar (`[Anchor] + [Feature]`):** Always prefix generic traversal features with their parent landmark or lane: `[Anchor] Stairs` / `[Anchor] Steps` (`Apartment Stairs`, `Control Stairs`, `Medical Stairs`, `Water Stairs`, `Mid Steps`, `Brick Steps`), `[Anchor] Ramp` (`Conveyor Ramp`, `Bridge Ramp`, `Loading Ramp`, `Pit Ramp`, `Fans Ramp`, `Alley Ramp`), `[Anchor] Cut` (`Mid Cut`, `Silo Cut`, `Storage Cut`, `Street Cut`), `[Anchor] Hop Up` (`Water Hop Up`, `Truck Hop Up`, `Mid Hop Up`), `[Anchor] Door` / `[Anchor] Window` (`Train Door`, `Street Door`, `Mid Window`), and `[Anchor] Alley` / `[Anchor] Street`.",
        "4. **Verticality & elevation (`Top`/`Bottom` vs. `level=under`):** Label multi-story buildings once on the map (`Red`, `Sushi`, `Office`, `Boiler`) and use spoken `Top [Location]` / `Bottom [Location]` in comms. Only add separate below-grade callouts for distinct tunnels, basements, or underpasses (`Under Conveyor`, `Tunnel`, `Underpass`, `Low Bridge`, `Basement`, `Subway`, `Dark`, `Connector`, `Vent`, `Overhang`) and tag them `level=under` so they render in the recessed dashed + downward-chevron style.",
        "5. **Anti-clutter & disambiguation:** No compass directions (`North`, `South`, `East`, `West`), no hill/site codes (`P1`–`P6`, `T1`–`T3`), no `Spawn`-based callout names (spawns flip — anchor on permanent landmarks like `Hostel Street` and `Sushi Tank`), no bare colors on roads/streets (save colors for buildings/objects like `Red`, `Blue`, `Green`, `White Truck`, `Yellow Crate`), and no cross-source duplicate synonyms.",
        "6. **Weight tiers & build validation:** Assign `weight` (`1` Main buildings, main streets, major areas, and top callouts; `2` Side streets, alleys, doorways/gates, stairs/ramps/cuts, and secondary spots; `3` Vehicles, boxes/crates, and smaller cover spots) and place `x,y` directly on the feature in `callouts/<map>.csv` (or leave blank to compute from `cell` + `spot`). Run `python3 build.py` to regenerate `board/index.html`, `grid/*-grid.jpg`, `GEMINI.md`, and `gemini.txt` — `build.py` automatically validates naming rules and scans every map image for uncovered playable areas (`--gap-dist` to tune sensitivity). Open a pull request against `main`; merging deploys `board/` to GitHub Pages.",
        "",
        "## How the grid works",
        "",
        "Each map uses the in game tac map with north up and a grid on top. Columns are letters A to J from west (left) to east (right); every map has 10 columns. Rows are numbers from 1 at the top (north) going south; squares are square, so tall maps have more rows. If you cannot see the image, use the existing callouts and their cells below as landmarks to place new ones.",
        "",
    ]

    for map_id, map_name, modes in MAPS:
        rows = all_callouts[map_id]
        nrows = grid_rows[map_id]
        pois = OFFICIAL_COD_POIS.get(map_id, [])
        lines.append(f"## {map_name}")
        lines.append("")
        lines.append(
            f"Modes: {', '.join(modes)}. Grid: columns A to J, rows 1 to {nrows}. "
            f"Official CoD POIs: {', '.join(pois)}. "
            f"Grid image: `grid/{map_id}-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/{map_id}-grid.jpg)"
        )
        lines.append("")
        lines.append(f"Callouts already on the board ({len(rows)}):")
        lines.append("")
        for r in rows:
            lvl = " (under)" if r["level"] == "under" else ""
            lines.append(f"* {r['name']}: {r['cell']} {r['spot']}{lvl}")
        lines.append("")
        gaps = gaps_by_map.get(map_id, [])
        if gaps:
            lines.append("Coverage gap scan candidates (playable floor far from any callout):")
            lines.append("")
            for g in gaps:
                lines.append(
                    f"* {g['cell']} {g['spot']} (`{g['x']:.4f}, {g['y']:.4f}`) — {g['dist']} grid cells from {g['nearest']}"
                )
            lines.append("")
        lines.append("Objectives:")
        lines.append("")
        for o in objs_by_map.get(map_id, []):
            mode = o["mode"].strip()
            obj = o["objective"].strip()
            hill = o["hill name"].strip()
            cell = o["cell"].strip()
            spot = o["spot"].strip()
            src = o["source"].strip()
            label = f"{mode} {obj}"
            if hill:
                label += f' "{hill}"'
            est = " (estimate, not confirmed in game)" if "ESTIMATE" in src.upper() else ""
            lines.append(f"* {label}: {cell} {spot}{est}")
        lines.append("")

    lines.extend([
        "## Sources for the current callouts",
        "",
        "Official Call of Duty MW4 map guides (callofduty.com), RankKD MW4 map guides and hill names, TacMaps.gg (MW4), CDL 2027 Kickoff Classic broadcasts and listen-ins, and the community callout map on Reddit r/modernwarfare4 (\"Map callouts - all 6v6 maps\"). The exact source for each callout is in the CSV files in callouts/.",
        "",
    ])

    text = "\n".join(lines)
    (ROOT / "GEMINI.md").write_text(text, encoding="utf-8")
    (ROOT / "gemini.txt").write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Rebuild CoD Ranked Board assets and run callout + coverage checks.")
    parser.add_argument("--gap-dist", type=float, default=1.25, help="Min grid-cell distance to flag an uncovered playable area (default: 1.25)")
    parser.add_argument("--check-only", action="store_true", help="Run naming rule & playable coverage gap scan without writing files")
    args = parser.parse_args()

    objs_by_map: dict[str, list[dict]] = {}
    with open(OBJECTIVES_CSV, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            objs_by_map.setdefault(r["map"].strip(), []).append(r)

    all_callouts: dict[str, list[dict]] = {}
    grid_rows: dict[str, int] = {}
    gaps_by_map: dict[str, list[dict]] = {}
    total_warnings = 0
    total_gaps = 0

    for map_id, map_name, _ in MAPS:
        rows = load_callouts(map_id)
        all_callouts[map_id] = rows
        warns = validate_callouts(map_id, rows)
        gaps = detect_coverage_gaps(map_id, rows, objs_by_map.get(map_id, []), min_dist_cells=args.gap_dist)
        gaps_by_map[map_id] = gaps
        total_warnings += len(warns)
        total_gaps += len(gaps)
        if not args.check_only:
            grid_rows[map_id] = draw_grid_image(map_id, map_name, rows)
            status = f"{grid_rows[map_id]:2d} grid rows"
        else:
            status = "checked"
        gap_note = f", {len(gaps)} coverage gap(s)" if gaps else ", 0 gaps"
        warn_note = f", {len(warns)} rule warning(s)" if warns else ""
        print(f"Built {map_id:12s}: {len(rows):2d} callouts, {status}{gap_note}{warn_note}")
        for w in warns:
            print(f"  [RULE] {map_id}: {w}")
        for g in gaps:
            print(f"  [GAP ] {map_id}: {g['cell']} {g['spot']} ({g['x']:.4f}, {g['y']:.4f}) — {g['dist']} cells from {g['nearest']} (area={g['area']})")

    if not args.check_only:
        update_board_html(all_callouts)
        regenerate_gemini_docs(all_callouts, grid_rows, objs_by_map, gaps_by_map)
        print("Updated board/index.html, grid/*-grid.jpg, GEMINI.md, and gemini.txt.")
    print(f"Audit summary: {sum(len(v) for v in all_callouts.values())} callouts, {total_warnings} rule warnings, {total_gaps} coverage gap candidates.")


if __name__ == "__main__":
    main()
