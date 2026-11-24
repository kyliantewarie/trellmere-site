#!/usr/bin/env python3
"""Create a no-email webhook capture inbox that redirects to the thanks page."""
from __future__ import annotations

import requests

THANKS = "https://kyliantewarie.github.io/toolform-site/lead-magnets/thanks.html"
HTML = (
    "<!doctype html><meta http-equiv=\"refresh\" content=\"0;url=" + THANKS + "\">"
    "<title>Redirecting…</title>"
    "<a href=\"" + THANKS + "\">Continue to your cheat sheet</a>"
)


def main() -> None:
    r = requests.post(
        "https://webhook.site/token",
        json={
            "default_status": 200,
            "default_content": HTML,
            "default_content_type": "text/html",
            "cors": True,
        },
        timeout=30,
    )
    print("HTTP", r.status_code)
    data = r.json()
    uuid = data.get("uuid", "")
    print("uuid", uuid, "expiry", data.get("expiry"), "cors", data.get("cors"))
    if uuid:
        out = "https://webhook.site/" + uuid
        print("endpoint:", out)
        print("inbox:", "https://webhook.site/#!/" + uuid)
        with open("tools/lead_capture_endpoint.txt", "w", encoding="utf-8") as fh:
            fh.write(out + "\n")


if __name__ == "__main__":
    main()
