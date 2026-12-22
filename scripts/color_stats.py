#!/usr/bin/env python3
"""Per-image colour statistics for the reference library.

Decodes every image to a 40x40 RGB grid with ffmpeg (no numpy / Pillow needed)
and reports luminance distribution, vivid-pixel share, dominant colours, accent
hues and a k-means palette.

    python3 scripts/color_stats.py --library ./library/2026 --out color_stats.json

These are the numbers quoted in references/palette.md (median vivid share 6.6%,
light 39% / mid 36% / dark 25%, ...).
"""
import argparse
import colorsys
import concurrent.futures
import json
import os
import random
import subprocess

S = 40  # sample grid


def ffprobe_size(path):
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height", "-of", "csv=p=0:s=x", path],
        capture_output=True, text=True,
    )
    try:
        w, h = p.stdout.strip().split("x")[:2]
        return int(w), int(h)
    except Exception:
        return 0, 0


def decode(path):
    p = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={S}:{S}:flags=area",
         "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True,
    )
    return p.stdout if len(p.stdout) >= S * S * 3 else None


def analyze(task):
    album, fn, lib = task
    path = os.path.join(lib, album, fn)
    raw = decode(path)
    if raw is None:
        return None
    w, h = ffprobe_size(path)
    px = [(raw[i], raw[i + 1], raw[i + 2]) for i in range(0, S * S * 3, 3)]
    n = len(px)

    lums, sats, hues = [], [], []
    dark = mid = light = vivid = 0
    accent_bins = {}
    for (r, g, b) in px:
        hh, ss, vv = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
        lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
        lums.append(lum)
        sats.append(ss)
        if lum < 64:
            dark += 1
        elif lum > 180:
            light += 1
        else:
            mid += 1
        if ss > 0.35 and vv > 0.25:
            vivid += 1
            hues.append(hh * 360)
            key = (r >> 4, g >> 4, b >> 4)
            accent_bins[key] = accent_bins.get(key, 0) + 1

    bins = {}
    for (r, g, b) in px:
        key = (r >> 3, g >> 3, b >> 3)
        bins[key] = bins.get(key, 0) + 1
    top_colors = [
        {"hex": "#%02x%02x%02x" % (r * 8 + 4, g * 8 + 4, b * 8 + 4),
         "share": round(c / n, 3)}
        for (r, g, b), c in sorted(bins.items(), key=lambda kv: -kv[1])[:6]
    ]

    hue_hist = [0] * 12
    for hh in hues:
        hue_hist[int(hh // 30) % 12] += 1
    accents = sorted(accent_bins.items(), key=lambda kv: -kv[1])[:4]

    return {
        "album": album, "file": fn, "w": w, "h": h,
        "aspect": round(w / h, 3) if h else 0,
        "mean_lum": round(sum(lums) / n, 1),
        "mean_sat": round(sum(sats) / n, 3),
        "dark": round(dark / n, 3),
        "mid": round(mid / n, 3),
        "light": round(light / n, 3),
        "vivid_share": round(vivid / n, 3),
        "hue_hist": hue_hist,
        "top_colors": top_colors,
        "accent_colors": [
            {"hex": "#%02x%02x%02x" % (r * 16 + 8, g * 16 + 8, b * 16 + 8), "count": c}
            for (r, g, b), c in accents
        ],
    }


def kmeans(points, k, iters=14, seed=7):
    random.seed(seed)
    if len(points) <= k:
        return [(p, 1) for p in points]
    cs = [points[random.randrange(len(points))]]
    while len(cs) < k:
        best, bd = None, -1
        for _ in range(60):
            p = points[random.randrange(len(points))]
            d = min(sum((p[i] - c[i]) ** 2 for i in range(3)) for c in cs)
            if d > bd:
                bd, best = d, p
        cs.append(best)
    for _ in range(iters):
        groups = [[] for _ in range(k)]
        for p in points:
            bi = min(range(k), key=lambda i: sum((p[j] - cs[i][j]) ** 2 for j in range(3)))
            groups[bi].append(p)
        cs = [
            tuple(sum(p[j] for p in g) / len(g) for j in range(3)) if g else cs[i]
            for i, g in enumerate(groups)
        ]
    counts = [0] * k
    for p in points:
        bi = min(range(k), key=lambda i: sum((p[j] - cs[i][j]) ** 2 for j in range(3)))
        counts[bi] += 1
    tot = len(points)
    out = []
    for c, cnt in sorted(zip(cs, counts), key=lambda x: -x[1]):
        r, g, b = (int(round(v)) for v in c)
        out.append({"hex": "#%02x%02x%02x" % (r, g, b),
                    "rgb": [r, g, b], "share": round(cnt / tot, 4)})
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--library", default="./library/2026", help="dir holding <album>/<file>")
    ap.add_argument("--out", default="color_stats.json")
    ap.add_argument("--json", help="oss_data_cache.json used to enumerate albums")
    ap.add_argument("--key", default="endfielddesign")
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()

    lib = os.path.abspath(args.library)
    if args.json:
        with open(args.json, encoding="utf-8") as f:
            meta = {it["title"]: it for it in json.load(f)[args.key]}
        albums = list(meta)
    else:
        meta = None
        albums = sorted(d for d in os.listdir(lib) if os.path.isdir(os.path.join(lib, d)))

    items = []
    for album in albums:
        album_dir = os.path.join(lib, album)
        if meta:
            files = [
                u.split("/")[-1].split("?")[0] for u in meta[album]["images"]
            ]
        else:
            files = sorted(os.listdir(album_dir))
        for fn in files:
            if fn.startswith("cover."):
                continue
            if os.path.exists(os.path.join(album_dir, fn)):
                items.append((album, fn, lib))

    print("analyzing", len(items))
    res = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for r in ex.map(analyze, items):
            if r:
                res.append(r)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=1)
    print("wrote", len(res), "->", args.out)


if __name__ == "__main__":
    main()
