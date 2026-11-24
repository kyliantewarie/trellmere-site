#!/usr/bin/env python3
"""Fill every remaining field of the two DRAFT listings. NEVER publishes.

Fills: HTML description (with embedded screenshots), tags, custom permalink,
and the downloadable zip file. Verifies `published == false` after every write.

Usage: python tools/gumroad_fill_drafts.py [sheetfab|splitforge|all]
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
WORKSPACE = ROOT.parent

PRODUCTS = {
    "sheetfab": {
        "id": "JufQeRDRLZjpwb2Y1o1vDA==",
        "permalink": "sheetfab",
        "template": ROOT / "assets/listings/sheetfab-description.html.tpl",
        "shots": [
            WORKSPACE / "sheetfab/demos/03-closed-box.gif",
            WORKSPACE / "sheetfab/demos/07-nesting.gif",
            WORKSPACE / "sheetfab/demos/09-dxf-layers.gif",
        ],
        "zip": WORKSPACE / "sheetfab/dist/sheetfab-1.2.1.zip",
        "tags": ["blender", "blender addon", "sheet metal", "flat pattern",
                 "dxf", "laser cut", "fabrication", "k-factor",
                 "bend allowance", "3d printing", "cnc"],
    },
    "splitforge": {
        "id": "ABdHnDV6r0Vj4YqFibSvfQ==",
        "permalink": "splitforge",
        "template": ROOT / "assets/listings/splitforge-description.html.tpl",
        "shots": [
            WORKSPACE / "splitforge/demo/showcase/01_basic_split.png",
            WORKSPACE / "splitforge/demo/showcase/04_curved_seam.png",
            WORKSPACE / "splitforge/demo/showcase/09_verify_fit.png",
        ],
        "zip": WORKSPACE / "splitforge/dist/splitforge-1.0.0.zip",
        "tags": ["blender", "blender addon", "3d printing", "resin printing",
                 "fdm", "ai generated mesh", "meshy", "tripo", "retopology",
                 "split model", "connectors", "pegs", "magnets", "hollow",
                 "drain holes", "stl", "cosplay", "miniatures"],
    },
}


def request(method: str, url: str, data: bytes | None = None,
            headers: dict | None = None) -> tuple[int, bytes, dict]:
    req = urllib.request.Request(url, data=data, method=method,
                                 headers=headers or {})
    with urllib.request.urlopen(req, timeout=180) as resp:
        return resp.status, resp.read(), dict(resp.headers)


def api(method: str, path: str, token: str, params: dict | list | None = None) -> dict:
    url = API + path
    if isinstance(params, list):
        pairs = params + [("access_token", token)]
    else:
        pairs = list((params or {}).items()) + [("access_token", token)]
    body = urllib.parse.urlencode(pairs).encode()
    _, raw, _ = request(method, url, body,
                        {"Content-Type": "application/x-www-form-urlencoded"})
    return json.loads(raw.decode("utf-8"))


def api_json(method: str, path: str, token: str, payload: dict) -> dict:
    sep = "&" if "?" in path else "?"
    url = API + path + sep + urllib.parse.urlencode({"access_token": token})
    body = json.dumps(payload).encode()
    _, raw, _ = request(method, url, body, {"Content-Type": "application/json"})
    return json.loads(raw.decode("utf-8"))


def get_product(product_id: str, token: str) -> dict:
    r = api("GET", f"/products/{urllib.parse.quote(product_id)}", token)
    if not r.get("success"):
        raise RuntimeError(f"get product failed: {r}")
    return r["product"]


def assert_draft(product_id: str, token: str, label: str) -> None:
    p = get_product(product_id, token)
    assert p.get("published") in (False, "false", None), f"{label}: PRODUCT WAS PUBLISHED"


def png_bytes(path: Path) -> bytes:
    """Gumroad media rejects GIF; convert demo frames to PNG."""
    from io import BytesIO
    from PIL import Image

    im = Image.open(path)
    if getattr(im, "n_frames", 1) > 1:
        im.seek(im.n_frames - 1)
    if im.mode != "RGB":
        im = im.convert("RGB")
    buf = BytesIO()
    im.save(buf, format="PNG", optimize=True)
    return buf.getvalue()


def upload_media(path: Path, token: str, content_type: str = "image/png") -> str:
    blob = png_bytes(path) if content_type == "image/png" else path.read_bytes()
    checksum = base64.b64encode(hashlib.md5(blob).digest()).decode()
    params = {
        "blob[filename]": path.stem + ".png" if content_type == "image/png" else path.name,
        "blob[byte_size]": str(len(blob)),
        "blob[checksum]": checksum,
        "blob[content_type]": content_type,
    }
    r = api("POST", "/direct_uploads", token, params)
    if not r.get("signed_id"):
        raise RuntimeError(f"direct upload failed for {path.name}: {r}")
    up = r["direct_upload"]
    headers = dict(up.get("headers") or {})
    headers.setdefault("Content-Type", content_type)
    headers.setdefault("Content-MD5", checksum)
    request("PUT", up["url"], blob, headers)
    return r["signed_id"]


def cdn_url_for_media(path: Path, token: str) -> str:
    """Upload an image and return its public Gumroad CDN URL.

    direct_uploads gives a signed_id; attaching it as a cover would replace the
    real cover, so instead we upload via the file flow to obtain a canonical
    public URL, then use that URL inside the HTML description.
    """
    return upload_zip(path, token, content_type="image/png",
                      filename=path.stem + ".png")


def upload_zip(path: Path, token: str, content_type: str = "application/zip",
               filename: str | None = None) -> str:
    size = path.stat().st_size
    presign = api("POST", "/files/presign", token,
                  {"filename": filename or path.name, "file_size": str(size)})
    if not presign.get("upload_id") or not presign.get("parts"):
        raise RuntimeError(f"presign failed for {path.name}: {presign}")
    part = presign["parts"][0]
    assert part["part_number"] == 1, f"unexpected multipart layout: {presign}"
    blob = path.read_bytes()
    _, _, hdrs = request("PUT", part["presigned_url"], blob,
                         {"Content-Type": content_type})
    etag = (hdrs.get("ETag") or hdrs.get("etag") or "").strip('"')
    if not etag:
        raise RuntimeError("S3 PUT did not return an ETag")
    complete = api_json("POST", "/files/complete", token, {
        "upload_id": presign["upload_id"],
        "key": presign["key"],
        "parts": [{"part_number": 1, "etag": etag}],
    })
    url = complete.get("file_url")
    if not url:
        raise RuntimeError(f"complete failed: {complete}")
    return url


def fill(key: str, token: str) -> None:
    cfg = PRODUCTS[key]
    pid = cfg["id"]
    assert_draft(pid, token, f"{key} initial")

    # 1. uploads: screenshots for the description + the download zip
    image_urls = []
    for shot in cfg["shots"]:
        url = upload_zip(shot, token, content_type="image/png",
                         filename=shot.stem + ".png")
        image_urls.append(url)
        print(f"  screenshot online: {shot.name}")

    zip_url = upload_zip(cfg["zip"], token)
    print(f"  zip online: {cfg['zip'].name}")

    # 2. HTML description with embedded images
    html = cfg["template"].read_text(encoding="utf-8")
    for i, url in enumerate(image_urls, 1):
        html = html.replace("{{SHOT%d}}" % i, url)
    assert "{{SHOT" not in html, "unresolved image placeholder"

    params: list[tuple[str, str]] = [
        ("description", html),
        ("custom_permalink", cfg["permalink"]),
    ]
    params += [("tags[]", tag) for tag in cfg["tags"]]

    r = api("PUT", f"/products/{urllib.parse.quote(pid)}", token, params)
    if not r.get("success"):
        raise RuntimeError(f"product update failed: {r}")

    # 3. attach the downloadable zip
    r = api("PUT", f"/products/{urllib.parse.quote(pid)}", token,
            [("files[][url]", zip_url)])
    if not r.get("success"):
        raise RuntimeError(f"file attach failed: {r}")

    # 4. verify everything, including that it is still a draft
    p = get_product(pid, token)
    desc = p.get("description") or ""
    files = p.get("files") or []
    print(f"[{key}] published={p.get('published')} desc_html={desc.lstrip().startswith('<h2')} "
          f"desc_chars={len(desc)} tags={len(p.get('tags') or [])} "
          f"permalink={p.get('custom_permalink')} files={len(files)} "
          f"covers={len(p.get('covers') or [])} thumb={bool(p.get('thumbnail_url'))}")
    assert p.get("published") in (False, "false", None), "PRODUCT WAS PUBLISHED"
    assert desc.lstrip().startswith("<h2") and "{{SHOT" not in desc, "HTML description broken"
    assert len(p.get("tags") or []) >= 10, "tags missing"
    assert len(files) >= 1, "zip not attached"
    assert p.get("thumbnail_url") and len(p.get("covers") or []) >= 1, "art missing"
    print(f"[{key}] VERIFIED OK — still a draft\n")


def main() -> int:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    keys = list(PRODUCTS) if which == "all" else [which]
    if any(k not in PRODUCTS for k in keys):
        print("choose sheetfab, splitforge or all")
        return 2
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()
    for key in keys:
        fill(key, token)
    return 0


if __name__ == "__main__":
    sys.exit(main())
