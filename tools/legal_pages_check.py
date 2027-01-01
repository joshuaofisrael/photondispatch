#!/usr/bin/env python3
"""Inventory legal pages / operator identity / obvious policy mismatches."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REQUIRED = [
    "privacy.html",
    "terms.html",
    "disclaimer.html",
    "copyright.html",
    "disclosure.html",
    "corrections.html",
    "contact.html",
    "standards.html",
    "image-policy/index.html",
    "about.html",
]


def main():
    rows = []
    ok = True
    for rel in REQUIRED:
        p = DOCS / rel
        exists = p.exists()
        text = p.read_text(encoding="utf-8") if exists else ""
        has_llc = "Joshua Israel Ventures LLC" in text
        rows.append((rel, exists, has_llc))
        if not exists or not has_llc:
            ok = False
            print(f"FAIL {rel} exists={exists} llc={has_llc}")
        else:
            print(f"OK   {rel}")

    privacy = (DOCS / "privacy.html").read_text(encoding="utf-8")
    disclosure = (DOCS / "disclosure.html").read_text(encoding="utf-8")
    ads = (DOCS / "ads.txt").read_text(encoding="utf-8") if (DOCS / "ads.txt").exists() else ""

    # Policy vs implementation checks
    if "AdSense" in privacy and "do not currently load Google AdSense" not in privacy and "do not currently" not in privacy:
        if "may show advertisements through" in privacy:
            print("FAIL privacy still claims active/potential AdSense without matching disclosure/ads.txt empty state carefully")
            ok = False
    if ads.strip():
        print("NOTE ads.txt non-empty:", ads.strip()[:120])
    else:
        print("OK   ads.txt empty (no ad vendors listed)")
    if "do not display advertising" in disclosure:
        print("OK   disclosure says no advertising")
    if "Global Privacy Control" in privacy or "globalPrivacyControl" in privacy:
        print("OK   privacy mentions GPC")
    else:
        print("FAIL privacy missing GPC")
        ok = False
    if "page_location" in privacy:
        print("OK   privacy mentions page_location stripping")
    # AI label sample
    home = (DOCS / "index.html").read_text(encoding="utf-8")
    if home.count("AI-generated image") < 1:
        print("FAIL homepage missing AI-generated image labels")
        ok = False
    else:
        print("OK   homepage AI-generated image labels present:", home.count("AI-generated image"))
    if re.search(r"<figcaption>\s*<a[^>]*>Source</a>\s*</figcaption>", home):
        print("FAIL homepage uses inadequate Source-only figcaption")
        ok = False
    else:
        print("OK   no Source-only figcaptions on homepage")

    # Hold pages present for P0 holds
    for slug in (
        "ibm-quantum-job-sharing-patent",
        "fca-quantum-experimentation-group-financial-crime",
    ):
        html = (DOCS / "news" / f"{slug}.html").read_text(encoding="utf-8")
        if "Legal hold." in html and "temporarily withheld" in html:
            print(f"OK   hold page {slug}")
        else:
            print(f"FAIL missing hold page content for {slug}")
            ok = False

    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
