#!/usr/bin/env python3
"""Shared Gumroad v2 API helpers for the tools in this folder.

Authentication is sent as an ``Authorization: Bearer <token>`` header. Gumroad
v2 accepts bearer tokens, and keeping the token out of URLs avoids leaking it
into logs, shell history and proxy records.

The token file location is configurable via the GUMROAD_TOKEN_FILE environment
variable, falling back to the historical ``.gumroad_token`` file next to this
repository. No token values live in this repository.
"""
from __future__ import annotations

import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.gumroad.com/v2"
DEFAULT_TOKEN_FILE = ROOT.parent / ".gumroad_token"


def token_file() -> Path:
    """Return the token file path (env override, then historical default)."""
    override = os.environ.get("GUMROAD_TOKEN_FILE")
    if override:
        return Path(override).expanduser()
    return DEFAULT_TOKEN_FILE


def load_token() -> str:
    """Read and strip the API token; never print or embed it."""
    return token_file().read_text(encoding="utf-8").strip()


def auth_headers(token: str) -> dict[str, str]:
    return {
        "Authorization": f"Bearer {token}",
        "User-Agent": "toolform-gumroad-tools",
    }


def request(method: str, url: str, data: bytes | None = None,
            headers: dict | None = None, timeout: int = 180) -> tuple[int, bytes, dict]:
    """Raw HTTP request with NO credentials (for presigned S3 URLs / CDN checks)."""
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read(), dict(resp.headers)


def api(method: str, path: str, token: str, params: dict | list | None = None,
        timeout: int = 180) -> dict:
    """Call the Gumroad API with form-encoded params and a Bearer header."""
    headers = auth_headers(token)
    body = None
    if params:
        pairs = list(params.items()) if isinstance(params, dict) else list(params)
        body = urllib.parse.urlencode(pairs).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    _, raw, _ = request(method, API + path, data=body, headers=headers, timeout=timeout)
    return json.loads(raw.decode("utf-8"))


def api_json(method: str, path: str, token: str, payload: dict,
             timeout: int = 180) -> dict:
    """Call the Gumroad API with a JSON body and a Bearer header."""
    headers = auth_headers(token)
    headers["Content-Type"] = "application/json"
    body = json.dumps(payload).encode()
    _, raw, _ = request(method, API + path, data=body, headers=headers, timeout=timeout)
    return json.loads(raw.decode("utf-8"))


def api_get(path: str, token: str, timeout: int = 180) -> dict:
    """GET a Gumroad API path and return the parsed JSON response."""
    _, raw, _ = request("GET", API + path, headers=auth_headers(token), timeout=timeout)
    return json.loads(raw.decode("utf-8"))
