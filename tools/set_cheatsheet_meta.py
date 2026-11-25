#!/usr/bin/env python3
"""Set category + tags on the free cheat-sheet DRAFT."""
from __future__ import annotations

import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN = ROOT.parent / ".gumroad_token"
PID = "ElW-o1XWWxq_bkLgVu81QA=="
CATEGORY = "design/industrial-design"
TAGS = [
    "sheet metal", "fabrication", "bend allowance", "k-factor",
    "flat pattern", "dxf", "laser cut", "cnc", "press brake",
    "engineering", "manufacturing", "reference", "cheat sheet",
]

sys.path.insert(0, str(ROOT / "tools"))
import gumroad_fill_drafts as g  # noqa: E402


def api_get(path: str, token: str) -> dict:
    import json
    import urllib.request
    url = g.API + path + "?access_token=" + urllib.parse.quote(token)
    with urllib.request.urlopen(
        urllib.request.Request(url, method="GET", headers={"User-Agent": "meta-setter"}),
        timeout=120,
    ) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    token = TOKEN.read_text(encoding="utf-8").strip()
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
