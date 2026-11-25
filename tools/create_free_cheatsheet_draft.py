#!/usr/bin/env python3
"""Create a DRAFT free Gumroad product for the cheat sheet. NEVER publishes."""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN = ROOT.parent / ".gumroad_token"
NAME = "K-Factor & Bend Allowance Cheat Sheet (Free)"
PDF = ROOT / "lead-magnets/k-factor-cheat-sheet.pdf"

sys.path.insert(0, str(ROOT / "tools"))
import gumroad_fill_drafts as g  # noqa: E402


def api_get(path: str, token: str) -> dict:
    import json
    import urllib.request
    url = g.API + path + "?access_token=" + urllib.parse.quote(token)
    with urllib.request.urlopen(
        urllib.request.Request(url, method="GET", headers={"User-Agent": "draft-builder"}),
        timeout=120,
    ) as resp:
        return json.loads(resp.read().decode("utf-8"))


DESCRIPTION = """<h2>The one-page reference you keep looking up.</h2>
<p>Bend allowance, bend deduction, outside setback and K-factor — plus a starting table by material and a ten-minute coupon test to stop guessing.</p>
<h3>What is on the page</h3>
<ul>
<li><strong>Formulas:</strong> BA = θ(R + Kt), OSSB = (R + t)·tan(θ/2), BD = 2·OSSB − BA</li>
<li><strong>Starting K-factors:</strong> mild steel, stainless and aluminium</li>
<li><strong>Coupon method:</strong> measure a real bend and recover your own K</li>
</ul>
<p>Free. No subscription. Works offline — it is a PDF you keep.</p>"""


def main() -> None:
    token = TOKEN.read_text(encoding="utf-8").strip()
    products = api_get("/products", token).get("products", [])
    match = [p for p in products if p.get("name") == NAME]
    if match:
        pid = match[0]["id"]
        print("existing draft:", pid)
    else:
        params: list[tuple[str, str]] = [
            ("native_type", "digital"),
            ("name", NAME),
            ("price", "0"),
            ("description", DESCRIPTION),
            ("published", "false"),
        ]
        r = g.api("POST", "/products", token, params)
        if not r.get("success"):
            raise SystemExit(f"create failed: {r}")
        pid = r["product"]["id"]
        print("created draft:", pid)

    p = api_get("/products/" + urllib.parse.quote(pid), token)["product"]
    assert p.get("published") in (False, "false", None), "PRODUCT IS PUBLISHED"

    if len(p.get("files") or []) == 0:
        url = g.upload_zip(PDF, token)
        r = g.api("PUT", "/products/" + urllib.parse.quote(pid), token,
                  [("files[][url]", url)])
        if not r.get("success"):
            raise SystemExit(f"file attach failed: {r}")
        print("PDF attached")

    r = g.api("PUT", "/products/" + urllib.parse.quote(pid), token,
              [("custom_permalink", "k-factor-cheat-sheet")])
    if not r.get("success"):
        raise SystemExit(f"permalink failed: {r}")

    final = api_get("/products/" + urllib.parse.quote(pid), token)["product"]
    print("\n--- FINAL ---")
    print("id:", pid)
    print("published:", final.get("published"))
    print("price:", final.get("formatted_price"))
    print("permalink:", final.get("custom_permalink"))
    print("files:", len(final.get("files") or []))
    print("url:", final.get("landing_url"))
    assert final.get("published") in (False, "false", None)
    assert len(final.get("files") or []) >= 1
    print("DRAFT OK")


if __name__ == "__main__":
    main()
