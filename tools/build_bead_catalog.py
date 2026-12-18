#!/usr/bin/env python3
"""Build assets/beads/catalog.js for Beadly Studio from your bead cutout images.

Run from the repository root:

    pip install pillow
    python tools/build_bead_catalog.py

Expected folder layout (category / colour / image):

    assets/beads/gems/blue/blue diamond gem.png
    assets/beads/spacers/gold/gold cube spacer.png
    assets/beads/charms/silver/silver cherry charm.png

Images must be PNGs with a transparent background, all photographed at the
same scale. The script measures each bead's visible pixels, converts them to
millimetres with PX_PER_MM, picks an average colour and writes catalog.js.

Hand edits survive a re-run: if catalog.js already exists, the fields `name`,
`kind`, `anchor`, `alongMm` and `tags` of each entry (matched by `file`) are
kept, as is the top-level `pxPerMm`. `mm` is kept if it was edited by hand or
entered in the studio's Add bead window (`mmLocked`);
otherwise it is re-measured, so changing `pxPerMm` rescales every bead.
"""
import hashlib
import json
import os
import re
import sys

try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow is required:  pip install pillow")

ROOT = os.path.join("assets", "beads")
OUT = os.path.join(ROOT, "catalog.js")
PX_PER_MM = 7.5          # default photo scale: a 60 px gem = 8 mm
ALPHA_MIN = 20           # alpha above this counts as part of the bead
KEEP = ("name", "kind", "anchor", "alongMm", "tags", "mmLocked")

CATEGORY_LABEL = {"gems": "Gems", "pearls": "Pearls", "spacers": "Spacers",
                  "charms": "Charms", "bails": "Bails", "roundglass": "Round Glass"}
COLOUR_TAGS = {
    "black": ["mono"], "white": ["mono", "pastel"], "clear": ["mono", "pastel"],
    "blue": ["ocean", "cool"], "green": ["earth", "ocean"], "pink": ["blush", "pastel"],
    "red": ["sunset", "jewel"], "violet": ["jewel", "cool"], "orange": ["sunset", "earth"],
    "cool": ["ocean", "pastel", "cool"], "warm": ["sunset", "earth", "blush"],
    "gold": ["gold"], "silver": ["silver"],
}


def load_existing():
    if not os.path.exists(OUT):
        return {}, None
    text = open(OUT, encoding="utf-8").read()
    m = re.search(r"=\s*(\{.*\})\s*;?\s*$", text, re.S)
    if not m:
        return {}, None
    try:
        data = json.loads(m.group(1))
    except json.JSONDecodeError:
        print("! catalog.js is not plain JSON any more; hand edits will not be kept")
        return {}, None
    old_px = data.get("pxPerMm") or PX_PER_MM
    beads = {}
    for b in data.get("beads", []):
        box = b.get("box") or [0, 0, 0, 0]
        measured = b.get("autoMm", round(max(box[2], box[3]) / old_px * 2) / 2)
        b["_mmEdited"] = "mm" in b and abs(b["mm"] - measured) > 1e-6
        beads[b["file"]] = b
    return beads, data.get("pxPerMm")


def title(stem):
    return " ".join(w if w.isupper() else w[:1].upper() + w[1:] for w in stem.split())


def analyse(path):
    im = Image.open(path)
    if "A" not in im.getbands():
        return None
    im = im.convert("RGBA")
    alpha = im.getchannel("A")
    mask = alpha.point(lambda v: 255 if v > ALPHA_MIN else 0)
    box = mask.getbbox()
    if not box:
        return None
    x0, y0, x1, y1 = box
    crop = im.crop(box)
    px = crop.load()
    r = g = b = n = 0
    for yy in range(crop.height):
        for xx in range(crop.width):
            pr, pg, pb, pa = px[xx, yy]
            if pa > 200:
                r += pr; g += pg; b += pb; n += 1
    colour = "#%02x%02x%02x" % (r // n, g // n, b // n) if n else "#999999"
    # where the hanging loop is: centre of opaque pixels in the top 6 % of rows
    band = max(3, int((y1 - y0) * 0.06))
    mpx = mask.load()
    xs = [x for y in range(y0, y0 + band) for x in range(x0, x1) if mpx[x, y]]
    ring_x = ((sum(xs) / len(xs)) - x0) / (x1 - x0) if xs else 0.5
    return {"box": [x0, y0, x1 - x0, y1 - y0], "img": [im.width, im.height],
            "color": colour, "ringX": round(ring_x, 2)}


def main():
    if not os.path.isdir(ROOT):
        sys.exit(f"Run this from the repository root (no {ROOT} folder here).")
    existing, px_override = load_existing()
    px_per_mm = px_override or PX_PER_MM
    beads, seen, skipped = [], {}, []
    for dirpath, _, files in sorted(os.walk(ROOT)):
        for fn in sorted(files):
            if not fn.lower().endswith(".png"):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            parts = rel.split("/")
            category = parts[0] if len(parts) > 1 else "beads"
            colour_dir = parts[1] if len(parts) > 2 else ""
            digest = hashlib.sha1(open(full, "rb").read()).hexdigest()
            if digest in seen:
                skipped.append(f"{rel} (duplicate of {seen[digest]})")
                continue
            info = analyse(full)
            if not info:
                skipped.append(f"{rel} (no transparent background)")
                continue
            seen[digest] = rel
            stem = os.path.splitext(fn)[0]
            low = stem.lower()
            if "bail" in low:
                kind, anchor = "dangle", [0.5, 0.3]
            elif "charm" in low and "spacer" not in low:
                kind, anchor = "dangle", [info["ringX"], 0.04]
            else:
                kind, anchor = "bead", [0.5, 0.5]
            w_mm = info["box"][2] / px_per_mm
            h_mm = info["box"][3] / px_per_mm
            entry = {
                "file": rel,
                "name": title(stem),
                "category": CATEGORY_LABEL.get(category, title(category)),
                "colorGroup": colour_dir,
                "kind": kind,
                "spacer": category in ("spacers", "bails") and kind == "bead",
                "color": info["color"],
                "img": info["img"],
                "box": info["box"],
                "anchor": anchor,
                "mm": round(max(w_mm, h_mm) * 2) / 2,
                "autoMm": round(max(w_mm, h_mm) * 2) / 2,   # measured size; lets re-runs spot hand-edited mm
                "tags": COLOUR_TAGS.get(colour_dir, []),
            }
            if kind == "dangle":
                entry["alongMm"] = round(w_mm * 2) / 2 if "bail" in low else 3
            old = existing.get(rel)
            if old:
                entry.update({k: old[k] for k in KEEP if k in old})
                if old.get("_mmEdited") or old.get("mmLocked"):   # mmLocked: size typed in the studio
                    entry["mm"] = old["mm"]
            beads.append(entry)

    names = {}
    for b in beads:
        names.setdefault(b["name"], []).append(b)
    for same in names.values():
        if len(same) > 1:
            for b in same:
                if b["colorGroup"] and b["colorGroup"].lower() not in b["name"].lower():
                    b["name"] = f'{b["name"]} ({b["colorGroup"]})'

    data = {"base": "assets/beads/", "pxPerMm": px_per_mm, "beads": beads}
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("// Generated by tools/build_bead_catalog.py. Hand edits to name, mm, kind,\n")
        f.write("// anchor, alongMm, tags and pxPerMm are kept when you re-run the script.\n")
        f.write("window.BEADLY_ASSETS = {\n")
        f.write(f' "base": {json.dumps(data["base"])},\n')
        f.write(f' "pxPerMm": {json.dumps(px_per_mm)},\n')
        f.write(' "beads": [\n')
        f.write(",\n".join("  " + json.dumps(b, ensure_ascii=False) for b in beads))
        f.write("\n ]\n};\n")
    print(f"Wrote {OUT}: {len(beads)} beads at {px_per_mm} px/mm")
    for s in skipped:
        print("  skipped", s)


if __name__ == "__main__":
    main()
