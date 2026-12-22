#!/usr/bin/env python3
"""Build labelled 5x4 contact sheets from a downloaded library.

    python3 scripts/make_contact_sheets.py --library ./library/2026 --out ./sheets

Each cell is labelled `MMDD-NNN` (album + file stem) in its bottom-left
corner, matching the numbering used in references/image-index.md.
Requires ffmpeg on PATH.
"""
import argparse
import concurrent.futures
import json
import os
import subprocess

CW, CH = 384, 288
COLS, ROWS = 5, 4
PER_SHEET = COLS * ROWS
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
]


def pick_font(explicit=None):
    if explicit:
        return explicit
    for path in FONT_CANDIDATES:
        if os.path.exists(path):
            return path
    raise SystemExit("no bold font found; pass --font /path/to/font.ttf")


def albums_from_json(json_path, key):
    with open(json_path, encoding="utf-8") as f:
        return [it["title"] for it in json.load(f)[key]]


def make_cell(task):
    src, label, out = task
    vf = (
        f"scale={CW-4}:{CH-4}:force_original_aspect_ratio=decrease,"
        f"pad={CW}:{CH}:(ow-iw)/2:(oh-ih)/2:color=0x141414,"
        f"drawtext=fontfile={FONT}:text='{label}':x=6:y=h-26:"
        f"fontsize=17:fontcolor=white:box=1:boxcolor=black@0.72:boxborderw=4"
    )
    p = subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", src,
         "-vf", vf, "-frames:v", "1", "-q:v", "4", out],
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
    )
    return out, p.returncode == 0, p.stderr.decode()[:200]


def build_sheet(cells, out):
    while len(cells) < PER_SHEET:
        cells.append(cells[-1])
    args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
    for c in cells:
        args += ["-i", c]
    layout = "|".join(
        f"{(i % COLS) * CW}_{(i // COLS) * CH}" for i in range(PER_SHEET)
    )
    fc = "".join(f"[{i}:v]" for i in range(PER_SHEET))
    fc += f"xstack=inputs={PER_SHEET}:layout={layout}:fill=0x141414[out]"
    args += ["-filter_complex", fc, "-map", "[out]", "-frames:v", "1", "-q:v", "3", out]
    p = subprocess.run(args, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    if p.returncode != 0:
        print("sheet failed", out, p.stderr.decode()[:300])
    return p.returncode == 0


def main():
    global FONT
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--library", default="./library/2026", help="dir holding <album>/<file>")
    ap.add_argument("--out", default="./sheets", help="output dir for contact sheets")
    ap.add_argument("--cells", default="./cells", help="cache dir for single cells")
    ap.add_argument("--json", help="oss_data_cache.json, used to discover album names")
    ap.add_argument("--key", default="endfielddesign")
    ap.add_argument("--font", help="path to a bold TTF")
    ap.add_argument("albums", nargs="*", help="album ids to build (default: all)")
    args = ap.parse_args()

    FONT = pick_font(args.font)
    albums = args.albums
    if not albums:
        if args.json:
            albums = albums_from_json(args.json, args.key)
        else:
            albums = sorted(
                d for d in os.listdir(args.library)
                if os.path.isdir(os.path.join(args.library, d))
            )
    os.makedirs(args.out, exist_ok=True)
    os.makedirs(args.cells, exist_ok=True)

    for album in albums:
        album_dir = os.path.join(args.library, album)
        files = sorted(
            f for f in os.listdir(album_dir)
            if not f.startswith("cover.") and not f.endswith(".part")
        )
        tasks = []
        for fn in files:
            label = f"{album}-{os.path.splitext(fn)[0]}"
            tasks.append((
                os.path.join(album_dir, fn),
                label,
                os.path.join(args.cells, f"{label}.jpg"),
            ))
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            results = list(ex.map(make_cell, tasks))
        cells = [out for out, ok, _ in results if ok]
        for _, ok, err in results:
            if not ok:
                print("cell failed:", err)
        print(f"{album}: {len(cells)} cells", flush=True)
        for i in range(0, len(cells), PER_SHEET):
            out = os.path.join(args.out, f"{album}_s{i // PER_SHEET + 1:02d}.jpg")
            build_sheet(cells[i:i + PER_SHEET], out)
            print("  ->", out, flush=True)


if __name__ == "__main__":
    main()
