#!/usr/bin/env python3
"""Set category + tags on the free cheat-sheet DRAFT."""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PID = "ElW-o1XWWxq_bkLgVu81QA=="
CATEGORY = "design/industrial-design"
TAGS = [
    "sheet metal", "fabrication", "bend allowance", "k-factor",
    "flat pattern", "dxf", "laser cut", "cnc", "press brake",
    "engineering", "manufacturing", "reference", "cheat sheet",
]

sys.path.insert(0, str(ROOT / "tools"))
import gumroad_fill_drafts as g  # noqa: E402
from gumroad_api import api_get, load_token  # noqa: E402


def main() -> None:
    token = load_token()
    params: list[tuple[str, str]] = [("category", CATEGORY)]
    params += [("tags[]", t) for t in TAGS]
    r = g.api("PUT", "/products/" + urllib.parse.quote(PID), token, params)
    if not r.get("success"):
        raise SystemExit(f"update failed: {r}")

    p = api_get("/products/" + urllib.parse.quote(PID), token)["product"]
    print("published:", p.get("published"))
    print("category:", p.get("category"))
    print("tags:", p.get("tags"))
    print("files:", len(p.get("files") or []), "covers:", len(p.get("covers") or []))
    assert p.get("published") in (False, "false", None)
    assert p.get("category") == CATEGORY
    assert set(p.get("tags") or []) == set(TAGS)
    print("META OK")


if __name__ == "__main__":
    main()
