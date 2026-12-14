#!/usr/bin/env python3
"""Sync callouts/*.csv and objectives.csv to board/index.html, grid/*-grid.jpg, GEMINI.md, and gemini.txt.

Edit callouts/<map>.csv (leave x,y blank to auto-compute from cell+spot), then run:
    python3 build.py
"""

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


def regenerate_gemini_docs(all_callouts: dict[str, list[dict]], grid_rows: dict[str, int]) -> None:
    objs_by_map: dict[str, list[dict]] = {}
    with open(OBJECTIVES_CSV, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            objs_by_map.setdefault(r["map"].strip(), []).append(r)

    lines = [
        "# CoD Ranked Board: everything in one file (Modern Warfare 4 Ranked Play)",
        "",
        "This file has every callout and objective on the board, plus the workflow for Antigravity, Gemini, or Claude.",
        "",
        "## Callout rules & workflow",
        "",
        "`callouts/*.csv` is the single source of truth. When updating callouts:",
        "",
        "1. Use physical, descriptive location names that are short and fast to say in comms.",
        "2. Give generic features a landmark identifier (`Mid Steps` not `Steps`, `Medical Stairs` not `Stairs`, `Water Hop` / `Truck Hop` / `Mid Hop` not `Hop Up`, `Conveyor Ramp` / `Loading Ramp` / `Fans Ramp` / `Alley Ramp` not `Ramp`, `Storage Cut` not `Cut`).",
        "3. Avoid bare colors on roads/streets (save colors for buildings/distinct objects) and avoid compass directions (`West Cut`, `North Alley`, etc.).",
        "4. Avoid abbreviations, clipped slang, or cryptic shorthand (`Generators` not `Gens`, `Bulldozer` not `Dozer`, `Semi Truck` not `Semi`, `Balcony` not `Balc`, `Connector` not `Conn`, `Platform` not `Plat`, `Utility` not `Util`, `Scaffold` not `Scaff`; avoid `Zig`, `L`, `Moka`, `KTV`, `Admin`, `Dry`, `Long`, `Triple`).",
        "5. Avoid hill/number codes (`P1`–`P6`, `T1`–`T3`) and redundant `Top`/`Bottom` variants of existing buildings unless genuinely distinct.",
        "6. Only include names actually used by pros or the competitive community (TacMaps.gg, CDL broadcasts & pro listen-ins, RankKD, official tac maps). Every callout needs a real source.",
        "7. Edit `callouts/<map>.csv` directly (place `x,y` on the actual feature, or leave blank to compute from `cell` + `spot`), then run `python3 build.py` to regenerate `board/index.html`, `grid/*-grid.jpg`, `GEMINI.md`, and `gemini.txt`.",
        "8. Open a pull request against `main`. Merging to `main` automatically deploys `board/` to GitHub Pages.",
        "",
        "## How the grid works",
        "",
        "Each map uses the in game tac map with north up and a grid on top. Columns are letters A to J from west (left) to east (right); every map has 10 columns. Rows are numbers from 1 at the top (north) going south; squares are square, so tall maps have more rows. If you cannot see the image, use the existing callouts and their cells below as landmarks to place new ones.",
        "",
    ]

    for map_id, map_name, modes in MAPS:
        rows = all_callouts[map_id]
        nrows = grid_rows[map_id]
        lines.append(f"## {map_name}")
        lines.append("")
        lines.append(
            f"Modes: {', '.join(modes)}. Grid: columns A to J, rows 1 to {nrows}. "
            f"Grid image: `grid/{map_id}-grid.jpg` (https://raw.githubusercontent.com/eturnerhub/cod-ranked-board/main/grid/{map_id}-grid.jpg)"
        )
        lines.append("")
        lines.append(f"Callouts already on the board ({len(rows)}):")
        lines.append("")
        for r in rows:
            lvl = " (under)" if r["level"] == "under" else ""
            lines.append(f"* {r['name']}: {r['cell']} {r['spot']}{lvl}")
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
        "RankKD MW4 map guides and hill names, TacMaps.gg (MW4), CDL 2027 Kickoff Classic broadcasts and listen-ins, the community callout map on Reddit r/modernwarfare4 (\"Map callouts - all 6v6 maps\"), and the official tac maps on callofduty.com. The exact source for each callout is in the CSV files in callouts/.",
        "",
    ])

    text = "\n".join(lines)
    (ROOT / "GEMINI.md").write_text(text, encoding="utf-8")
    (ROOT / "gemini.txt").write_text(text, encoding="utf-8")


def main() -> None:
    all_callouts: dict[str, list[dict]] = {}
    grid_rows: dict[str, int] = {}
    for map_id, map_name, _ in MAPS:
        rows = load_callouts(map_id)
        all_callouts[map_id] = rows
        grid_rows[map_id] = draw_grid_image(map_id, map_name, rows)
        print(f"Built {map_id:12s}: {len(rows):2d} callouts, {grid_rows[map_id]:2d} grid rows")
    update_board_html(all_callouts)
    regenerate_gemini_docs(all_callouts, grid_rows)
    print("Updated board/index.html, grid/*-grid.jpg, GEMINI.md, and gemini.txt.")


if __name__ == "__main__":
    main()
