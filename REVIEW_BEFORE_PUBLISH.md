# Review before publishing — CLOSED (all listings published by owner)

Status on 24 Nov 2026: **the owner published the listings.** The Toolform
storefront now has live buy buttons for all seven products. `/l/sheetfab`,
`/l/splitforge` and `/l/draftforge` return HTTP 200 and the API reports
`published=true`. Everything below is the historical record of how the earlier
drafts were prepared and reviewed.

---

## Original status at creation (kept for the record)

**Two DRAFT listings were created. Nothing was published at that time. No existing product was changed.**

Read-only verification after step 1:

```
GET /v2/products -> total products = 6
  False  $12        SplitForge (draft)
  False  $29        SheetFab (draft)
  True   €24+       VoltWise Pro Kit        (unchanged)
  True   €0+        Backup Guardian         (unchanged)
  True   €50        PLC Function Blocks     (unchanged)
  True   €0+        Smart Appliance Shield  (unchanged)
```

## Drafts created in step 1

| Product | Product ID | Draft URL | Price | Category | Published |
|---|---|---|---|---|---|
| SheetFab | `JufQeRDRLZjpwb2Y1o1vDA==` | https://kylian47.gumroad.com/l/bgysy | $29 | `3d/3d-assets/blender` | **false** |
| SplitForge | `ABdHnDV6r0Vj4YqFibSvfQ==` | https://kylian47.gumroad.com/l/mgamhs | $12 | `3d/3d-assets/blender` | **false** |

### Draft improvements (just completed, still unpublished)

Both drafts now have **formatted, readable descriptions**, a **1280×720 cover**
and a **600×600 thumbnail**, generated from each product's own screenshots:

| Product | Description | Cover | Thumbnail | Files attached | Published |
|---|---|---|---|---|---|
| SheetFab | 2,180 chars | 1 (live CDN) | set (live CDN) | 0 | **false** |
| SplitForge | 2,192 chars | 1 (live CDN) | set (live CDN) | 0 | **false** |

All four images returned `HTTP 200 image/png` from Gumroad's CDN after upload.

The descriptions are written with markdown headings, bold key points, numbered
steps, bullet lists, "who it's for / what it is not" sections, and honest
limitations. Source text is in `assets/listings/*.txt`; artwork source generator is
`tools/make_listing_art.py`.

### All fields filled (just completed, still unpublished)

Both drafts are now complete apart from publishing:

| Field | SheetFab | SplitForge |
|---|---|---|
| Price | $29 | $12 |
| Category | `3d/3d-assets/blender` | `3d/3d-assets/blender` |
| Custom permalink | `sheetfab` | `splitforge` |
| Tags | 11 | 18 |
| Description | HTML, 3,165 chars, 3 `<figure>` screenshots | HTML, 3,117 chars, 3 `<figure>` screenshots |
| Covers | 4 (designed 1280×720 first, then 3 screenshots) | 4 (designed 1280×720 first, then 3 screenshots) |
| Thumbnail | 600×600, set | 600×600, set |
| Zip attached | `sheetfab-1.2.1.zip` (52,859 bytes, HTTP 200) | `splitforge-1.0.0.zip` (HTTP 200) |
| Published | **false** | **false** |

The descriptions use real HTML (`<h2>`, `<h3>`, `<ul>`, `<ol>`, `<strong>`,
`<figure><img>`), matching the format of the already-live products. All six
embedded screenshot URLs were verified with HTTP 200. An earlier attempt used
`/files/complete` URLs on `static-2.gumroad.com`, which returned 404 when
embedded — those were replaced with working `public-files.gumroad.com` URLs.

Source templates: `assets/listings/*.html.tpl`.
Fill script: `tools/gumroad_fill_drafts.py`; image fix: `tools/gumroad_fix_description_images.py`.

**Neither draft is published.** Publishing will not be done without your explicit
instruction.

You can inspect the drafts by logging into Gumroad → Products → (look for the two
unpublished entries). The `/l/bgysy` and `/l/mgamhs` URLs will not serve a live
sales page until published.

---

## Current live products (unchanged)

| Product | Product ID | Price |
|---|---|---|
| VoltWise Pro Kit | `0hVADYYcKifU-DGFdHMicQ==` | €24 |
| Backup Guardian | `aZ6XGPFkWzmfHV6icjB9wg==` | PWYW, €9 suggested |
| PLC IEC 61131-3 Function Blocks | `H-lrODUgiKKyub1BE_EQUA==` | €50 |
| Smart Appliance Privacy Shield | `3Y0wza66MbQeWoZbShezXw==` | PWYW, €19 suggested |

---

## Proposal 1 — SheetFab

| Field | Planned value |
|---|---|
| `name` | SheetFab — Sheet Metal Flat Patterns in Blender |
| `native_type` | `digital` |
| `price` | `2900` (USD 29, launch) |
| `price_currency_type` | `usd` |
| `category` | `design/3d/blender` (to confirm against live category list) |
| `permalink` | `sheetfab` (confirm availability) |
| `published` | `false` initially — create as draft, then you review the page |
| `description` | From `../sheetfab/GUMROAD_LISTING.md`; see draft text below |
| `tags` | blender, addon, sheet-metal, flat-pattern, dxf, laser-cut, fabrication, k-factor, bend-allowance, 3d-printing, cnc |
| File to attach | `../sheetfab/dist/sheetfab-1.2.1.zip` (52,859 bytes) |
| Demo asset | `../sheetfab/samples/sheetfab-demo.gif` (18 frames) |

**Draft description (paste-ready):**

> Stop round-tripping sheet-metal parts through a second CAD program. SheetFab is a
> Blender extension that turns a folded sheet-metal part into a manufacturing-ready
> flat pattern, with the bend math done properly, inside the app you already model in.
>
> - Build parts in the panel — material preset, thickness, inside radius, K-factor,
>   leg lengths, bend angles, widths and holes
> - Real bend allowance, bend deduction and outside-setback calculations
> - Flat blank with cut outline, up/down bend lines and hole circles
> - Layered DXF (CUT / BEND_UP / BEND_DOWN / HOLES / INFO), CSV bend table, SVG preview
> - Shape-aware nesting and kerf compensation
> - Works offline. No cloud, no telemetry, no licence server.
>
> Who it's for: sheet-metal fabricators, product designers and makers who model in
> Blender and currently export to another CAD tool just to get a flat pattern.
>
> What it is not: not a general CAD package, not a CAM toolpath generator. K-factors
> are estimates — bend a test coupon and measure it before production.
>
> Compatibility: Blender 4.2 LTS+, tested on Windows with 4.2.23 and 5.3.0.
> GPL-3.0-or-later; source ships with the extension. 236 automated checks.

---

## Proposal 2 — SplitForge

| Field | Planned value |
|---|---|
| `name` | SplitForge — AI Mesh to Printable Parts (Blender extension) |
| `native_type` | `digital` |
| `price` | `1200` (USD 12, launch) |
| `price_currency_type` | `usd` |
| `category` | same Blender category as SheetFab |
| `permalink` | `splitforge` (confirm availability) |
| `published` | `false` initially |
| `description` | From `../splitforge/GUMROAD_LISTING.md` |
| `tags` | blender, blender addon, 3d printing, resin printing, fdm, ai generated mesh, meshy, tripo, retopology, split model, connectors, pegs, magnets, hollow, drain holes, stl, cosplay, miniatures |
| File to attach | `../splitforge/dist/splitforge-1.0.0.zip` (5,244,879 bytes) |
| Demo asset | `../splitforge/demo/splitforge-demo.gif` (5-frame) |

**Draft description (paste-ready):**

> Your AI-generated model looks great. It will not fit on your printer — and its arms,
> armour and props are fused into one solid shell.
>
> SplitForge is a Blender extension that turns that mesh into a set of printable parts
> in one panel: analyse against your build volume; plan shape-aware cuts along narrow
> necks; split into capped, watertight parts; rejoin with fitted pegs, dowel holes or
> magnet pockets; hollow with a real millimetre wall and drain hole; check the fit and
> export one STL per part.
>
> Designed for miniatures, busts, cosplay props, terrain, scans and meshes from Meshy /
> Tripo / Rodin / Hunyuan3D.
>
> What you get: Blender 4.2–5.3 extension, full GPL-3.0-or-later source, pure-Python
> planning core (30 unit tests), headless Blender smoke test, sample .blend and demo GIF.
>
> Honest limitations: cut smoothness depends on mesh density; STL export only; verify
> the Assembly Fit report before export; print a test coupon first.

---

## Remaining steps — each needs your explicit instruction

1. ~~Create draft listings for both products.~~ **DONE (step 1).**
2. Upload and attach the two zips via Gumroad's file-upload API; verify each file URL.
3. Wait for you to inspect the drafts in the Gumroad dashboard.
4. **Only then**, on a separate explicit instruction, publish them and update
   `assets/products.js` in the Toolform storefront with the real buy URLs.

## Security note

The access token you provided is currently stored in plaintext at:

```
C:\Users\kylia\Desktop\herdr projecten\.gumroad_token
```

It is **outside** the `passive-income-site` git repo, so it will not be committed.
Tell me if you want it deleted now; you can also revoke it any time at
https://gumroad.com/settings/advanced#application-form.
