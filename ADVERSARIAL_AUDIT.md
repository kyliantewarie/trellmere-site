# Adversarial audit — Gumroad drafts (read-only)

**Update 24 Nov 2026:** the owner published both listings after this audit.
The Toolform storefront was updated with their real buy URLs; the audit findings
below remain the historical record.

An independent reviewer agent hit the provider usage limit, so the audit was
performed manually with the same skeptical checklist. Every claim was attacked
with live read-only API calls, HTTP checks, file hashes and source-document
comparisons. Nothing was published; no product was modified except one corrected
description field (still a draft).

## Result: no critical or high-severity defects

### MEDIUM — found and FIXED

**Stale verification count in SheetFab copy.** The description and the Toolform
site said "235 automated checks". The latest `../sheetfab/AUDIT.md` line 785
reads `TOTAL: 236/236 checks passed (100.0%)`. The number was wrong by one.
Fixed in `assets/listings/sheetfab-description.html.tpl`, the live draft
description, `assets/listings/sheetfab-description.txt`,
`products/sheetfab.html` and this folder's review doc.

Verification after fix:
```
published=False  236=True  stale235=False  figures=3  static2=False
```

### LOW — accepted, with note

**Draft URLs are publicly reachable and leak title/description.** Fetching
`https://kylian47.gumroad.com/l/bgysy` and `/l/mgamhs` without auth returns
HTTP 200 and contains the product title plus description in `<title>`/meta
tags and the page's JSON props. However there is **no checkout form, no
"Buy now" button, and no payment markup** — `Buy now=False`, `checkout=False`,
`payment=False`, `form action=False`. So the drafts are not purchasable. This is
Gumroad's normal draft behavior; just don't share those two links publicly.

### LOW — informational

The API's displayed attachment URL carries a short-lived `verify=` cache key.
That is only the API display URL, not the buyer delivery link. The actual file
bytes are correct: SHA-256 of the downloaded zip equals the local source for
both products.

## Claims that survived attack

| Claim | Evidence |
|---|---|
| Both drafts are unpublished | `GET /v2/products` → 6 products; SheetFab and SplitForge show `False`, the original 4 show `True` |
| Original 4 products unchanged | Same count, prices (€24+, €0+, €50, €0+) and names as before step 1 |
| Descriptions are readable HTML | Start with `<h2>`, contain `<h3>`, `<ul>`, `<ol>`, `<strong>`, 3 `<figure><img>` each; no raw markdown left |
| Embedded images work | All 6 embedded `public-files.gumroad.com` URLs returned HTTP 200; no `static-2.gumroad.com` URLs remain |
| Designed cover is first | `covers[0].native_width=1280, native_height=720` for both; 4 covers total; thumbnail set |
| Zip attached and correct | `files=1`; downloaded zip SHA-256 == local source SHA-256 for both (52,859 and 5,246,344 bytes) |
| Tags / permalink | 11 tags + `custom_permalink=sheetfab`; 18 tags + `custom_permalink=splitforge` |
| SplitForge "30 unit tests" | `VERIFICATION.md` §7 shows `30/30 core tests OK`; "20k-vertex 0.06 s" at lines 33 and 85 |
| GPL-3.0-or-later | Both `LICENSE` files contain "GNU GENERAL PUBLIC LICENSE, Version 3" |
| Offline / no cloud | No `requests`, `urllib`, `httpx`, `socket` or `urlopen` references in either product's source modules |
| Token not leaked | `git ls-files` has no token file; `git log -S<token>` returns nothing; working tree clean |

## Verdict

Safe for the owner to review the drafts as-is. Both remain unpublished and are
not purchasable. The only correction needed was the 235→236 test count, which
has been applied and re-verified. Do not share the two `/l/` draft links until
the products are actually published.
