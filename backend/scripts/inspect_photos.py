"""Private photo-price pipeline helper. Never publishes photos or raw GPS coordinates.

Usage:
  python3 backend/scripts/inspect_photos.py scan <PHOTO_DIR> <OUT_JSON>
      Reads EXIF date + GPS via exiftool, groups nearby GPS coordinates into local
      cluster IDs (C01, C02, ...), and writes a private manifest JSON.

  python3 backend/scripts/inspect_photos.py export <MANIFEST_JSON> <AGENT_RESULTS_JSON> <OUT_DIR>
      Joins agent-detected product/price records with EXIF dates (and optional private
      cluster->store labels) and writes:
        - <OUT_DIR>/all_inspected.csv       (private: includes filename, cluster, rejected items)
        - <OUT_DIR>/supermarket_prices.csv  (public-ready facts only: no filenames, no GPS, no non-supermarket items)
"""
import csv, json, math, pathlib, subprocess, sys

def haversine_m(lat1, lon1, lat2, lon2):
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def cluster_gps(rows, radius_m=150.0):
    """Greedy clustering of GPS points within radius_m (purely local, for grouping visits)."""
    clusters = []  # list of [lat_sum, lon_sum, count, members]
    for r in rows:
        lat, lon = r.get("gps_lat"), r.get("gps_lon")
        if lat is None or lon is None:
            r["cluster"] = ""
            continue
        best = None
        for idx, c in enumerate(clusters):
            if haversine_m(lat, lon, c[0] / c[2], c[1] / c[2]) <= radius_m:
                best = idx
                break
        if best is None:
            clusters.append([lat, lon, 1, [r]])
        else:
            c = clusters[best]
            c[0] += lat; c[1] += lon; c[2] += 1; c[3].append(r)
    clusters.sort(key=lambda c: -c[2])
    summary = []
    for i, c in enumerate(clusters, 1):
        cid = f"C{i:02d}"
        for r in c[3]:
            r["cluster"] = cid
        summary.append({"cluster": cid, "count": c[2], "lat": round(c[0] / c[2], 5), "lon": round(c[1] / c[2], 5)})
    return summary

def scan(photo_dir, out_json):
    pdir = pathlib.Path(photo_dir).resolve()
    raw = subprocess.check_output(
        ["exiftool", "-json", "-n", "-FileName", "-DateTimeOriginal", "-CreateDate",
         "-GPSLatitude", "-GPSLongitude", "-ImageWidth", "-ImageHeight", str(pdir)],
        text=True,
    )
    items = json.loads(raw)
    rows = []
    for it in sorted(items, key=lambda x: (x.get("DateTimeOriginal") or x.get("CreateDate") or "", x.get("FileName") or "")):
        dt_str = (it.get("DateTimeOriginal") or it.get("CreateDate") or "").strip()
        day = dt_str[:10].replace(":", "-") if len(dt_str) >= 10 else ""
        rows.append({
            "file": it.get("FileName", ""),
            "path": str(pdir / it.get("FileName", "")),
            "day": day,
            "datetime": dt_str,
            "gps_lat": it.get("GPSLatitude"),
            "gps_lon": it.get("GPSLongitude"),
            "width": it.get("ImageWidth"),
            "height": it.get("ImageHeight"),
        })
    clusters = cluster_gps(rows)
    out = pathlib.Path(out_json)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"photo_dir": str(pdir), "total": len(rows), "clusters": clusters, "photos": rows}, indent=1), encoding="utf-8")
    print(f"Scanned {len(rows)} photos -> {out}")
    print(f"With GPS: {sum(1 for r in rows if r['cluster'])} | Clusters (<=150m): {len(clusters)}")
    for c in clusters[:12]:
        print(f"  {c['cluster']}: {c['count']} photos")

def export_results(manifest_json, results_json, out_dir, store_map_json=None):
    manifest = json.loads(pathlib.Path(manifest_json).read_text(encoding="utf-8"))
    by_file = {p["file"]: p for p in manifest["photos"]}
    results = json.loads(pathlib.Path(results_json).read_text(encoding="utf-8"))
    store_map = json.loads(pathlib.Path(store_map_json).read_text(encoding="utf-8")) if store_map_json and pathlib.Path(store_map_json).exists() else {}

    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    all_fields = ["file", "day", "cluster", "is_supermarket_food", "reject_reason", "store", "product", "size", "price", "regular_price", "deal", "per_unit", "confidence", "notes"]
    pub_fields = ["day", "store", "product", "size", "price", "regular_price", "deal", "per_unit", "currency", "confidence", "source"]

    all_rows, pub_rows = [], []
    for r in results:
        meta = by_file.get(r.get("file", ""), {})
        cluster = meta.get("cluster", "")
        store = r.get("store_hint") or store_map.get(cluster, "")
        day = meta.get("day", "")
        all_rows.append({
            "file": r.get("file", ""),
            "day": day,
            "cluster": cluster,
            "is_supermarket_food": bool(r.get("is_supermarket_food")),
            "reject_reason": r.get("reject_reason", ""),
            "store": store,
            "product": r.get("product", ""),
            "size": r.get("size", ""),
            "price": r.get("price") if r.get("price") is not None else "",
            "regular_price": r.get("regular_price") if r.get("regular_price") is not None else "",
            "deal": r.get("deal", ""),
            "per_unit": r.get("per_unit", ""),
            "confidence": r.get("confidence", ""),
            "notes": r.get("notes", ""),
        })
        if r.get("is_supermarket_food") and r.get("price") is not None:
            pub_rows.append({
                "day": day,
                "store": store or "Store not shown",
                "product": r.get("product", ""),
                "size": r.get("size", ""),
                "price": r.get("price"),
                "regular_price": r.get("regular_price") if r.get("regular_price") is not None else "",
                "deal": r.get("deal", ""),
                "per_unit": r.get("per_unit", ""),
                "currency": "CAD",
                "confidence": r.get("confidence", ""),
                "source": "owner shelf photo",
            })

    with open(out / "all_inspected.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, all_fields); w.writeheader(); w.writerows(all_rows)
    with open(out / "supermarket_prices.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, pub_fields); w.writeheader(); w.writerows(pub_rows)
    print(f"Exported {len(all_rows)} inspected rows ({len(pub_rows)} supermarket prices, {len(all_rows) - len(pub_rows)} filtered out) -> {out}")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "scan" and len(sys.argv) == 4:
        scan(sys.argv[2], sys.argv[3])
    elif cmd == "export" and len(sys.argv) in (5, 6):
        export_results(*sys.argv[2:])
    else:
        raise SystemExit(__doc__)
