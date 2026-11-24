#!/usr/bin/env python3
"""Fix embedded description images: use public-files URLs from product media.

Uploaded /files/complete URLs (static-2.gumroad.com/...) 404 when embedded in
an HTML description. Attaching the same image as product media produces a
public-files.gumroad.com URL that works. This script attaches the screenshots,
keeps the designed cover first, and rewrites the HTML descriptions.

NEVER publishes. Usage: python tools/gumroad_fix_description_images.py
"""
from __future__ import annotations

import sys
import urllib.parse

from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gumroad_fill_drafts as g  # noqa: E402


def fix(key: str, token: str) -> None:
    cfg = g.PRODUCTS[key]
    pid = cfg["id"]
    g.assert_draft(pid, token, f"{key} start")

    p = g.get_product(pid, token)
    covers = list(p.get("covers") or [])
    main, shots = covers[0], covers[1:]
    print(f"[{key}] existing covers: 1 main + {len(shots)} screenshots")

    # Attach any missing screenshots (one designed cover + 3 shots expected).
    for shot in cfg["shots"][len(shots):]:
        sid = g.upload_media(shot, token)
        r = g.api("POST", f"/products/{urllib.parse.quote(pid)}/covers", token,
                  {"signed_blob_id": sid})
        if not r.get("success"):
            raise RuntimeError(f"cover attach failed for {shot.name}: {r}")
        print(f"  attached screenshot: {shot.name}")

    p = g.get_product(pid, token)
    covers = list(p.get("covers") or [])
    assert len(covers) == 4, f"expected 4 covers, got {len(covers)}: {covers}"
    main, shots = covers[0], covers[1:]

    # Keep the designed cover first (explicit reorder, idempotent).
    order = [c["id"] for c in [main] + shots]
    r = g.api("PUT", f"/products/{urllib.parse.quote(pid)}", token,
              [("cover_ids[]", cid) for cid in order])
    if not r.get("success"):
        raise RuntimeError(f"cover reorder failed: {r}")

    urls = [s.get("original_url") or s["url"] for s in shots]
    html = cfg["template"].read_text(encoding="utf-8")
    for i, url in enumerate(urls, 1):
        html = html.replace("{{SHOT%d}}" % i, url)
    assert "{{SHOT" not in html

    r = g.api("PUT", f"/products/{urllib.parse.quote(pid)}", token,
              [("description", html)])
    if not r.get("success"):
        raise RuntimeError(f"description rewrite failed: {r}")

    # Verify the embedded URLs actually resolve and the draft flag survives.
    final = g.get_product(pid, token)
    desc = final.get("description") or ""
    embedded = [u for u in urls if u in desc]
    assert len(embedded) == 3, "not all screenshot URLs are in the description"
    assert "static-2.gumroad.com" not in desc, "broken static-2 URL still present"
    for url in embedded:
        status, _, _ = g.request("GET", url)
        assert status == 200, f"embedded image HTTP {status}: {url}"
    g.assert_draft(pid, token, f"{key} final")
    print(f"[{key}] 3 embedded images HTTP 200 | published={final.get('published')} "
          f"| covers={len(final.get('covers') or [])} | files="
          f"{len(final.get('files') or [])} | tags={len(final.get('tags') or [])}")
    print(f"[{key}] VERIFIED OK\n")


def main() -> int:
    token = g.TOKEN_FILE.read_text(encoding="utf-8").strip()
    for key in g.PRODUCTS:
        fix(key, token)
    return 0


if __name__ == "__main__":
    sys.exit(main())
