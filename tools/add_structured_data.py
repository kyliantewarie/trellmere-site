#!/usr/bin/env python3
"""Add SoftwareApplication JSON-LD to product pages that don't have it yet.

Idempotent: skips pages that already contain application/ld+json.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

PAGES = {
    "backup-guardian.html": ("Backup Guardian", "12", "EUR", "HomeAssistantAddon"),
    "smart-appliance-shield.html": ("Smart Appliance Shield", "19", "USD", "HomeAssistantAddon"),
    "voltwise.html": ("VoltWise Pro Kit", "24", "EUR", "DesignApplication"),
    "plcnext-blocks.html": ("IEC 61131 Control Blocks", "50", "EUR", "DeveloperApplication"),
    "splitforge.html": ("SplitForge", "12", "USD", "DesignApplication"),
}


def main() -> None:
    for filename, (name, price, currency, category) in PAGES.items():
        path = ROOT / "products" / filename
        text = path.read_text(encoding="utf-8")
        if "application/ld+json" in text:
            print(f"skip {filename}: already has structured data")
            continue
        data = {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": name,
            "applicationCategory": category,
            "operatingSystem": "Home Assistant / Blender" if "Blender" in name or "VoltWise" in name or "Guardian" in name else "PLCnext Engineer",
            "offers": {"@type": "Offer", "price": price, "priceCurrency": currency},
        }
        block = '  <script type="application/ld+json">\n  ' + json.dumps(data) + "\n  </script>\n"
        match = re.search(r'(  <link rel="stylesheet" href="\.\./assets/style\.css[^"]*">\n)', text)
        if not match:
            print(f"FAIL {filename}: stylesheet marker not found")
            continue
        text = text[:match.end(1)] + block + text[match.end(1):]
        path.write_text(text, encoding="utf-8")
        print(f"added JSON-LD to {filename}")


if __name__ == "__main__":
    main()
