#!/usr/bin/env python3
"""Attach cover + thumbnail to the DRAFT free cheat-sheet product."""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN = ROOT.parent / ".gumroad_token"
PID = "ElW-o1XWWxq_bkLgVu81QA=="
COVER = ROOT / "assets/listing-art/cheatsheet-cover-1280x720.png"
THUMB = ROOT / "assets/listing-art/cheatsheet-thumbnail-600x600.png"

sys.path.insert(0, str(ROOT / "tools"))
import gumroad_fill_drafts as g  # noqa: E402


def api_get(path: str, token: str) -> dict:
    import json
    import urllib.request
    url = g.API + path + "?access_token=" + urllib.parse.quote(token)
    with urllib.request.urlopen(
        urllib.request.Request(url, method="GET", headers={"User-Agent": "art-attach"}),
        timeout=120,
    ) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    token = TOKEN.read_text(encoding="utf-8").strip()
    p = api_get("/products/" + urllib.parse.quote(PID), token)["product"]
    assert p.get("published") in (False, "false", None), "PRODUCT IS PUBLISHED"

    if len(p.get("covers") or []) == 0:
        sid = g.upload_media(COVER, token)
        r = g.api("POST", f"/products/{urllib.parse.quote(PID)}/covers", token,
                  {"signed_blob_id": sid})
        if not r.get("success"):
            raise SystemExit(f"cover failed: {r}")
        print("cover attached")
    else:
        print("cover already present")

    p = api_get("/products/" + urllib.parse.quote(PID), token)["product"]
    if not p.get("thumbnail_url"):
        sid = g.upload_media(THUMB, token)
        r = g.api("POST", f"/products/{urllib.parse.quote(PID)}/thumbnail", token,
                  {"signed_blob_id": sid})
        if not r.get("success"):
            raise SystemExit(f"thumbnail failed: {r}")
        print("thumbnail attached")
    else:
        print("thumbnail already present")

    final = api_get("/products/" + urllib.parse.quote(PID), token)["product"]
    print("published:", final.get("published"))
    print("covers:", len(final.get("covers") or []))
    print("thumbnail:", final.get("thumbnail_url"))
    print("files:", len(final.get("files") or []))
    assert final.get("published") in (False, "false", None)
    assert len(final.get("covers") or []) >= 1 and final.get("thumbnail_url")
    print("ART OK")


if __name__ == "__main__":
    main()
