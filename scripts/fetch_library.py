#!/usr/bin/env python3
"""Download the Endfield Design reference library (798 images, ~2 GB).

The reference site drives its gallery from a static JSON file, so this only
needs the Python standard library.

    python3 scripts/fetch_library.py --out ./library

WARNING: every image is copyrighted by Hypergryph. Download it for private
study only -- never redistribute the library or commit it to a repository.
"""
import argparse
import concurrent.futures
import json
import os
import sys
import threading
import time
import urllib.request

DEFAULT_INDEX = (
    "https://www.ignoredone.space/wp-content/plugins/"
    "ignoredone-oss-api/oss_data_cache.json"
)
DEFAULT_KEY = "endfielddesign"
UA = {"User-Agent": "Mozilla/5.0"}


def load_items(index_path, key, local_json):
    if local_json:
        with open(local_json, encoding="utf-8") as f:
            data = json.load(f)
    else:
        req = urllib.request.Request(index_path, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            data = json.load(r)
    items = data[key]
    print(f"albums: {len(items)} -> {[it['title'] for it in items]}", flush=True)
    return items


def build_jobs(items, root):
    jobs, seen = [], set()
    for it in items:
        title, year = it["title"], it.get("year", "2026")
        for url in it["images"]:
            fn = url.split("/")[-1].split("?")[0]
            dest = os.path.join(root, year, title, fn)
            if dest in seen:
                continue
            seen.add(dest)
            jobs.append((url, dest))
    return jobs


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="./library", help="library root (default: ./library)")
    ap.add_argument("--index", default=DEFAULT_INDEX, help="remote JSON index URL")
    ap.add_argument("--json", help="use a local copy of the JSON index instead")
    ap.add_argument("--key", default=DEFAULT_KEY, help="top-level key inside the JSON")
    ap.add_argument("--workers", type=int, default=10)
    args = ap.parse_args()

    items = load_items(args.index, args.key, args.json)
    jobs = build_jobs(items, os.path.abspath(args.out))
    print(f"total jobs: {len(jobs)}", flush=True)

    lock = threading.Lock()
    stats = {"done": 0, "ok": 0, "fail": 0, "bytes": 0}
    t0 = time.time()

    def fetch(job):
        url, dest = job
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if os.path.exists(dest) and os.path.getsize(dest) > 1000:
            return dest, True, 0
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers=UA)
                with urllib.request.urlopen(req, timeout=60) as r:
                    content = r.read()
                if len(content) < 500:
                    raise ValueError("too small")
                with open(dest + ".part", "wb") as f:
                    f.write(content)
                os.replace(dest + ".part", dest)
                return dest, True, len(content)
            except Exception:
                time.sleep(1 + attempt)
        return dest, False, 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for dest, good, n in ex.map(fetch, jobs):
            with lock:
                stats["done"] += 1
                if good:
                    stats["ok"] += 1
                    stats["bytes"] += n
                else:
                    stats["fail"] += 1
                    print("FAIL", dest, flush=True)
                if stats["done"] % 25 == 0 or stats["done"] == len(jobs):
                    print(
                        f'{stats["done"]}/{len(jobs)} ok={stats["ok"]} '
                        f'fail={stats["fail"]} MB={stats["bytes"]/1e6:.1f} '
                        f't={time.time()-t0:.0f}s',
                        flush=True,
                    )

    print("DONE", stats["ok"], stats["fail"], flush=True)
    return 1 if stats["fail"] else 0


if __name__ == "__main__":
    sys.exit(main())
