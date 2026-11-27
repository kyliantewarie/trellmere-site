# Toolform storefront — passive-income funnel

A dependency-free static marketing site that turns organic search traffic into
product sales and email subscribers. It addresses the **binding constraint**
documented in the market research under `research/` (see
`research/PLCnext_OPPORTUNITIES.md` and
`research/INDUSTRIAL_PLC_SECURITY_MARKET.md`): the products are finished and
tested, but need an owned distribution channel.

No frameworks, no build step, no runtime, no dependencies for the site itself.
Hosts anywhere that serves static files for free.

## Live status (verified 24 Nov 2026)

Gumroad store: **https://kylian47.gumroad.com/**

| Product | Gumroad | Live price | In this site |
|---|---|---|---|
| Smart Appliance Privacy Shield | `/l/vamzm` | Pay what you want (€19 suggested) | live buy button |
| Backup Guardian | `/l/kgbmhi` | Pay what you want (€9 suggested) | live buy button |
| VoltWise Pro Kit | `/l/nsfwqe` | €24, pay what you want | live buy button |
| IEC 61131 Control Blocks | `/l/sdjow` | €25 | live buy button |
| SheetFab | `/l/sheetfab` | $29 launch | live buy button |
| SplitForge | `/l/splitforge` | $12 launch / $15 standard | live buy button |
| IIoT Pro | `/l/iiot-pro` | €89 | live buy button |
| DraftForge | `/l/draftforge` | $29 launch / $39 standard | live buy button |
| EdgeStack for PLCnext | `/l/jvzcmc` | $49 / $89 | live buy button |

All nine product URLs returned **HTTP 200** and `published=true` in the Gumroad API
when checked on 24 Nov 2026. That was a manual, one-off check; the verifier
script only inspects local files. `assets/products.js` is the single source of
truth for the permalinks and prices used by the site.

The four older listings still have **0 ratings** — the products exist but have no
discovered audience. That is exactly what this site is for.

> **Pricing note:** two older listings are *pay what you want* with €9 / €19
> suggested amounts (not €0). If you want guaranteed revenue from them, set a
> minimum price in the Gumroad dashboard — a setting I cannot change without
> your login.

## What is here

| Path | Purpose |
|---|---|
| `index.html` | Homepage: hero, featured products, lead-magnet signup, guide links |
| `catalog.html` | Full product catalog (renders from `assets/products.js`) |
| `products/*.html` | Nine SEO product pages with JSON-LD where relevant |
| `guides/*.html` | Three SEO articles targeting buyer keywords (sheet metal, HA backups, IoT privacy) |
| `lead-magnets/k-factor-cheat-sheet.html` | Free printable value exchange for email signups |
| `lead-magnets/k-factor-cheat-sheet.pdf` | Ready-to-email PDF (verified, 1 page, 3.9 KB) |
| `assets/products.js` | **Single source of truth** for product data + config |
| `assets/site.js` | Renders cards/buy buttons, handles signup form |
| `assets/style.css` | Responsive dark theme |
| `research/PLCnext_OPPORTUNITIES.md` | Ranked PLCnext product opportunities with live market evidence |
| `research/INDUSTRIAL_PLC_SECURITY_MARKET.md` | Multi-perspective industrial PLC security / AI-attack market research |
| `.github/workflows/deploy.yml` | Verify + deploy to GitHub Pages on push (publishes only the public site files) |
| `tools/verify_site.py` | Integrity checks (stdlib-only) |
| `sitemap.xml`, `robots.txt` | Search indexing |

**Superhive:** SheetFab is submitted for review and SplitForge is queued behind
approval. Both detail pages show a disabled "Superhive — pending approval"
button driven by the empty `marketplaceUrl` fields in `assets/products.js`.
When the owner supplies the approved product URLs, set those fields to the real
`https://superhivemarket.com/...` links and the buttons go live automatically.

## Before it can earn — setup status (one step remains)

1. **Lead capture — DONE, no email provider needed.** The homepage CTA points to
   the free Gumroad product `https://kylian47.gumroad.com/l/k-factor-cheat-sheet`.
   Gumroad captures the buyer's email at checkout, delivers the PDF automatically
   and lets you export buyers at any time. No webhook, no activation email, no
   expiring inbox, and no local thank-you page is needed.
2. **Domain — DONE.** All canonical tags, `robots.txt`, `sitemap.xml` and
   `assets/products.js` now use the free GitHub Pages URL
   `https://kyliantewarie.github.io/toolform-site`. To switch to a custom domain
   later, replace that string everywhere and add a CNAME file.
3. **Push + enable Pages — REMAINING.**
   ```powershell
   cd toolform-site
   git remote add origin https://github.com/kyliantewarie/toolform-site.git
   git push -u origin main
   ```
   Then GitHub → repo Settings → Pages → Source: **GitHub Actions**.
   The included workflow verifies then deploys automatically on every push and
   stages only the public site files (no `research/` or internal `.md` notes).
   Submit `https://<your-domain>/sitemap.xml` to Google Search Console.

## The passive-income loop this creates

```
Search engine → guide / product page → free cheat sheet → email list
                                     ↘ Gumroad product page → sale
```

- **SEO articles** target the keywords buyers actually search ("bend allowance",
  "K-factor", "sheet metal flat pattern Blender", "PLC function block library").
- **The lead magnet** captures visitors who are not ready to buy, so one visit
  can become a sale months later via email.
- **Product pages** carry structured data and plain descriptions of what each
  product does and does not do, which converts better than hype with this
  technical audience.

## Adding a product

Add one object to `window.TOOLFORM_PRODUCTS` and one `products/<id>.html` page.
The catalog and homepage update automatically. Add the page to `sitemap.xml`.

## Verification

```powershell
cd toolform-site
python tools/verify_site.py
python -m http.server 8000   # http://localhost:8000
```

Latest result: **149 passed, 0 failed** — internal links, canonical tags,
sitemap targets, duplicate IDs, JSON-LD validity, price parity between
`products.js`, visible prices and structured data, no-JS fallbacks, and a check
that every buy URL has the expected `https://kylian47.gumroad.com/` prefix.
`verify_site.py` is stdlib-only and makes **no network requests**: it does not
verify that the Gumroad links return HTTP 200 or that products are published.

Optional helper tools (not needed to deploy) require `requests` and `Pillow`;
see `requirements-dev.txt`. The Gumroad helpers read their token from
`GUMROAD_TOKEN_FILE` (default: `.gumroad_token` next to this repo).
