#!/usr/bin/env python3
"""Cache high-level IEEE 802.3 pages used by the AI relationship map."""

from __future__ import annotations

import hashlib
import json
import time
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "ieee802_3_ai_map"
PAGE_DIR = OUT / "high_level_pages"
METADATA = OUT / "high_level_pages.json"

PAGES = [
    {
        "slug": "8023-home",
        "title": "IEEE 802.3 Ethernet Working Group",
        "url": "https://www.ieee802.org/3/",
        "role": "working-group index and active-project inventory",
    },
    {
        "slug": "contacts",
        "title": "IEEE 802.3 Task Force, Study Group, and Ad Hoc Officers",
        "url": "https://www.ieee802.org/3/contacts.html",
        "role": "officer list for key-player labels",
    },
    {
        "slug": "e4ai",
        "title": "IEEE 802.3 NEA Ethernet for AI Assessment",
        "url": "https://www.ieee802.org/3/ad_hoc/E4AI/public/index.html",
        "role": "AI-specific assessment, use cases, 400G/lane consensus inputs",
    },
    {
        "slug": "b400g",
        "title": "IEEE 802.3 Beyond 400 Gb/s Ethernet Study Group",
        "url": "https://www.ieee802.org/3/B400G/",
        "role": "predecessor study group for P802.3df",
    },
    {
        "slug": "b400g-public",
        "title": "IEEE 802.3 Beyond 400 Gb/s Ethernet Study Group Public Area",
        "url": "https://www.ieee802.org/3/B400G/public/index.html",
        "role": "public meeting index for B400G timeline range",
    },
    {
        "slug": "df",
        "title": "IEEE P802.3df 400 Gb/s and 800 Gb/s Ethernet Task Force",
        "url": "https://www.ieee802.org/3/df/",
        "role": "completed 400G/800G baseline project",
    },
    {
        "slug": "df-public",
        "title": "IEEE P802.3df 400 Gb/s and 800 Gb/s Ethernet Task Force Public Area",
        "url": "https://www.ieee802.org/3/df/public/index.html",
        "role": "public meeting index for P802.3df timeline range",
    },
    {
        "slug": "dj",
        "title": "IEEE P802.3dj 200 Gb/s, 400 Gb/s, 800 Gb/s, and 1.6 Tb/s Ethernet Task Force",
        "url": "https://www.ieee802.org/3/dj/",
        "role": "current high-speed Ethernet PHY/electrical task force",
    },
    {
        "slug": "400gpl",
        "title": "IEEE 802.3 400 Gb/s/Lane Signaling Study Group",
        "url": "https://www.ieee802.org/3/400GPL/index.html",
        "role": "next 400G/lane electrical and <=500 m SMF path",
    },
    {
        "slug": "200gmmf",
        "title": "IEEE 802.3 200 Gb/s per Wavelength MMF PHYs Study Group",
        "url": "https://www.ieee802.org/3/200GMMF/index.html",
        "role": "predecessor study group for P802.3ds",
    },
    {
        "slug": "ds",
        "title": "IEEE P802.3ds 200 Gb/s per Wavelength MMF PHYs Task Force",
        "url": "https://www.ieee802.org/3/ds/",
        "role": "current 200G/wavelength MMF task force",
    },
    {
        "slug": "dq",
        "title": "IEEE P802.3dq Pin-Optimized PHY Interface Task Force",
        "url": "https://www.ieee802.org/3/dq/index.html",
        "role": "package/host pin-optimized PHY interface project",
    },
    {
        "slug": "com",
        "title": "IEEE 802.3 Channel Operating Margin Open Source Project Ad Hoc",
        "url": "https://www.ieee802.org/3/ad_hoc/COM/index.html",
        "role": "electrical channel feasibility/reference-code support",
    },
    {
        "slug": "com-public",
        "title": "IEEE 802.3 Channel Operating Margin Open Source Project Ad Hoc Public Area",
        "url": "https://www.ieee802.org/3/ad_hoc/COM/public/index.html",
        "role": "public meeting index for COM timeline range",
    },
    {
        "slug": "dt",
        "title": "IEEE P802.3dt Ethernet Metadata Services Task Force",
        "url": "https://www.ieee802.org/3/dt/index.html",
        "role": "Ethernet service-interface/per-packet metadata project",
    },
    {
        "slug": "dk",
        "title": "IEEE P802.3dk Greater than 50 Gb/s Bidirectional Optical Access PHYs Task Force",
        "url": "https://www.ieee802.org/3/dk/index.html",
        "role": "situational optical PHY context; less direct for AI clusters",
    },
]


def fetch(url: str) -> bytes:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; local IEEE 802.3 map cache)"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def main() -> int:
    PAGE_DIR.mkdir(parents=True, exist_ok=True)
    records = []
    for page in PAGES:
        data = fetch(page["url"])
        path = PAGE_DIR / f"{page['slug']}.html"
        path.write_bytes(data)
        records.append(
            {
                **page,
                "path": str(path.relative_to(ROOT)),
                "size": len(data),
                "sha256": hashlib.sha256(data).hexdigest(),
            }
        )
        print(f"cached {page['slug']}: {len(data)} bytes", flush=True)
        time.sleep(0.4)
    METADATA.write_text(
        json.dumps(
            {
                "generated_at": time.strftime("%Y-%m-%d %H:%M:%S %Z"),
                "pages": records,
                "note": "High-level source cache for IEEE 802.3 AI relationship map.",
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"wrote {METADATA.relative_to(ROOT)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
