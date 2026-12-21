#!/usr/bin/env python3
"""Merge thin Siesta access pages into the accesses guide."""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MERGED = [
    "siesta-access-3",
    "siesta-access-3b",
    "siesta-access-4",
    "siesta-access-5",
    "siesta-access-7",
    "siesta-access-8",
    "siesta-access-9",
    "siesta-access-10",
    "siesta-access-12",
    "siesta-access-13",
]
TARGET = "/guides/siesta-key-beach-accesses/"

def rewrite_links(text):
    for slug in MERGED:
        text = text.replace(f"/beaches/{slug}/", TARGET)
        text = text.replace(f"https://whichflbeach.com/beaches/{slug}/", "https://whichflbeach.com" + TARGET)
    return text

def main():
    # Rewrite links in remaining site files.
    for fp in ROOT.rglob("*"):
        if not fp.is_file():
            continue
        if fp.suffix not in {".html", ".txt", ".xml", ".json", ".py"}:
            continue
        if "_build/merge_accesses.py" in str(fp):
            continue
        raw = fp.read_text(encoding="utf-8")
        new = rewrite_links(raw)
        if new != raw:
            fp.write_text(new, encoding="utf-8")
            print("relink", fp.relative_to(ROOT))
    # Remove old HTML so a 301 can be served.
    for slug in MERGED:
        d = ROOT / "beaches" / slug
        if d.exists():
            shutil.rmtree(d)
            print("removed", slug)
    lines = ["# Merged thin Siesta Key access pages into the accesses guide."]
    for slug in MERGED:
        lines.append(f"/beaches/{slug}/ {TARGET} 301")
        lines.append(f"/beaches/{slug} {TARGET} 301")
    (ROOT / "_redirects").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote _redirects")

if __name__ == "__main__":
    main()
