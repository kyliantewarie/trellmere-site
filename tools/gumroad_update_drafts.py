#!/usr/bin/env python3
"""Update the two DRAFT Gumroad listings: description, cover, thumbnail.

Explicitly NEVER publishes. Usage:
    python tools/gumroad_update_drafts.py sheetfab
    python tools/gumroad_update_drafts.py splitforge
    python tools/gumroad_update_drafts.py all
"""
from __future__ import annotations

import base64
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN_FILE = ROOT.parent / ".gumroad_token"
API = "https://api.gumroad.com/v2"

PRODUCTS = {
    "sheetfab": {
        "id": "JufQeRDRLZjpwb2Y1o1vDA==",
        "description": ROOT / "assets/listings/sheetfab-description.txt",
        "cover": ROOT / "assets/listing-art/sheetfab-cover-1280x720.png",
        "thumbnail": ROOT / "assets/listing-art/sheetfab-thumbnail-600x600.png",
    },
    "splitforge": {
        "id": "ABdHnDV6r0Vj4YqFibSvfQ==",
        "description": ROOT / "assets/listings/splitforge-description.txt",
        "cover": ROOT / "assets/listing-art/splitforge-cover-1280x720.png",
        "thumbnail": ROOT / "assets/listing-art/splitforge-thumbnail-600x600.png",
    },
}


def request(method: str, path: str, params: dict | None = None,
            raw: bytes | None = None, headers: dict | None = None) -> dict:
    url = API + path
    data = None
    hdrs = dict(headers or {})
    if raw is not None:
        data = raw
    elif params:
        data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=data, method=method, headers=hdrs)
    with urllib.request.urlopen(req, timeout=90) as resp:
        return json.loads(resp.read().decode("utf-8"))


def api(method: str, path: str, token: str, params: dict | None = None) -> dict:
    body = dict(params or {})
    body["access_token"] = token
    return request(method, path, params=body)


def get_product(product_id: str, token: str) -> dict:
    r = api("GET", f"/products/{urllib.parse.quote(product_id)}", token)
    if not r.get("success"):
        raise RuntimeError(f"get product failed: {r}")
    return r["product"]


def upload_image(path: Path, token: str) -> str:
    blob = path.read_bytes()
    checksum = base64.b64encode(hashlib.md5(blob).digest()).decode()
    params = {
        "blob[filename]": path.name,
        "blob[byte_size]": str(len(blob)),
        "blob[checksum]": checksum,
        "blob[content_type]": "image/png",
    }
    r = api("POST", "/direct_uploads", token, params)
    if not r.get("success") and not r.get("signed_id"):
        raise RuntimeError(f"direct upload init failed: {r}")
    signed_id = r["signed_id"]
    up = r["direct_upload"]
    hdrs = dict(up.get("headers") or {})
    hdrs.setdefault("Content-Type", "image/png")
    hdrs.setdefault("Content-MD5", checksum)
    req = urllib.request.Request(up["url"], data=blob, method="PUT", headers=hdrs)
    with urllib.request.urlopen(req, timeout=120) as resp:
        if resp.status not in (200, 201, 204):
            raise RuntimeError(f"S3 upload HTTP {resp.status}")
    return signed_id


def attach(product_id: str, kind: str, image: Path, token: str) -> None:
    signed_id = upload_image(image, token)
    path = f"/products/{urllib.parse.quote(product_id)}/{kind}"
    r = api("POST", path, token, {"signed_blob_id": signed_id})
    if not r.get("success"):
        raise RuntimeError(f"attach {kind} failed: {r}")
    print(f"  attached {kind}: {image.name}")


def update(key: str, token: str) -> None:
    cfg = PRODUCTS[key]
    pid = cfg["id"]
    before = get_product(pid, token)
    print(f"[{key}] before: published={before.get('published')} "
          f"desc_len={len(before.get('description') or '')}")

    description = cfg["description"].read_text(encoding="utf-8")
    r = api("PUT", f"/products/{urllib.parse.quote(pid)}", token,
            {"description": description})
    if not r.get("success"):
        raise RuntimeError(f"description update failed: {r}")

    attach(pid, "covers", cfg["cover"], token)
    attach(pid, "thumbnail", cfg["thumbnail"], token)

    after = get_product(pid, token)
    desc = after.get("description") or ""
    print(f"[{key}] after:  published={after.get('published')} "
          f"desc_len={len(desc)} thumbnail={bool(after.get('thumbnail_url'))} "
          f"covers={len(after.get('covers') or [])}")
    assert after.get("published") in (False, "false", None), "NOT A DRAFT ANYMORE"
    # Gumroad normalises markdown (HTML-escapes &, converts em dashes), so check
    # distinctive fragments rather than an exact byte-for-byte match.
    sample = description.strip().splitlines()[0][:45]
    assert sample.split(" ")[0] in desc, "description not saved"
    assert "What it does" in desc or "How it works" in desc, "sections missing"
    assert len(after.get("covers") or []) >= 1, "cover missing"
    print(f"[{key}] VERIFIED OK\n")


def main() -> int:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    keys = list(PRODUCTS) if which == "all" else [which]
    if any(k not in PRODUCTS for k in keys):
        print("unknown product; choose sheetfab, splitforge or all")
        return 2
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()
    for key in keys:
        update(key, token)
    return 0


if __name__ == "__main__":
    sys.exit(main())
