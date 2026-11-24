# PLCnext software opportunities — what is most likely to sell on Gumroad

**Date:** 24 November 2026
**Method:** live PLCnext Store catalog (rendered in headless Edge), live web search,
Phoenix Contact developer documentation, PLCnext community forum/GitHub demand
signals, and inspection of the existing local PLCnext assets.

## Important limitation

The PLCnext Store does **not** publish sales counts or ratings for apps. "Most
successful" below therefore means *best-supported by price points, category
breadth, paid-competitor presence and observed demand* — not measured units.
Where a claim is an inference, it is marked as such.

---

## 1. Verdict — ranked options

| # | Product to make/add | Price | Effort | Evidence strength | Why |
|---|---|---|---|---|---|
| 1 | **EdgeStack for PLCnext** (turnkey edge IoT stack) | **$49 / $89** | **Done already** | Strong | Fully built, packaged, listed and priced locally; occupies the store's "Function Extension" category where paid apps sit at $90–$410 |
| 2 | **IIoT Pro function-block library** (MQTT, OPC UA, Modbus, JSON, REST) | **€79–119** | Medium | Strong | Forum asks for MQTT/JSON/serial repeatedly; store has a free IIOT MQTT library; paid libraries sell at $90–$185; our existing 8-block library has a clean proprietary licence |
| 3 | **Energy & charging toolkit** (CHARX/EEM meter blocks + dashboards) | **€99–149** | Medium-high | Medium | Store has multiple free CHARX/EEM libraries and a paid building/energy app from €160 — the category is active and free blocks create an upgrade path |
| 4 | **PLCnext Engineer toolkit** (desktop tool: project validator, library packager) | **€39–69** | Low-medium | Weak-medium | Forum questions about library protection/pcwlx and project files; no strong paid incumbent observed, but demand is unproven |
| — | Single generic function blocks (timers, PID, alarms) | — | — | Negative | The store gives these away free (PLCnextBase, CAN_Basic, SunTime, etc.); no moat |

**Status 24 Nov 2026:** options 1 and 2 are both **shipped and published** by the
owner — EdgeStack at `/l/jvzcmc` and IIoT Pro at `/l/iiot-pro`. Both are wired
into the Toolform storefront. The remaining candidates below are unbuilt.

**Recommendation:** do not spend time on generic blocks — they are free in the
native store. Next build candidates: option 3 (energy/charging) or, outside
PLCnext, the parametric architecture kit for Blender from `BLENDER_PRODUCT_IDEAS.md`.

---

## 2. Market evidence (live, 24 Nov 2026)

### 2.1 The PLCnext Store is a real paid channel

- Open to third-party developers: "Monetize your software for PLCnext Technology
  without worrying about distribution, licensing and commercial aspects. You are
  able to set your own price." — https://www.plcnext-community.net/about-plcnext-technology/plcnext-store/
- Free developer registration, own developer page, publish in **50+ countries**,
  Phoenix Contact manages licensing and payment — https://www.plcnextstore.com/become-a-developer (rendered)
- App types: **Libraries, Function extension, Runtime environment, Solution apps**.
  Industries include Energy, Building Technologies, Factory Automation,
  Infrastructure, Water & Wastewater. (Live storefront filters, headless DOM)

### 2.2 Price bands observed on the live store

Live storefront search result (24 Nov 2026) shows these price points:

```
$135      from $185      $895      from $90 (x3)      $76      from $410
```

Source: https://www.plcnextstore.com/ (search result snippet, 24 Nov 2026)

The rendered "newest" catalog shows mostly **free** first-party libraries
(PS_TRIO67_IOL, CAN_Basic, SunTimeLibrary, PS_CHARX_METER, PS_CHARX_CHARGE,
PS_CHARX_UTILS, PSD-SC_Basic, MariaDB for PLCnext ARM, Certificate Dashboard,
MCP for PLCnext Control) and one clearly paid third-party app:
**Symcon — "from 160.00 €"**, for building automation, energy management and
visualisation. (Headless Edge DOM: `plcnextstore_dom.html`, 846 KB)

**Inference:** first-party basic libraries are a free commodity; paid value sits
in integrated solutions, energy/building functions and runtime extensions.

### 2.3 Observed demand signals

- "Running MQTT client & broker on PLCnext" — forum thread:
  https://forum.plcnext-community.net/t/running-mqtt-client-broker-on-plc-next/12432
- "IP_Connect for XML data" — https://forum.plcnext-community.net/t/ip-connect-for-xml-data/12339
- Serial/COM library usage question — https://forum.plcnext-community.net/t/using-rs232-module-order-1181787-with-an-axc-f-3152-and-the-comserial-12-library/12901
- Library copy-protection question (`pcwlx` closed libraries) —
  https://forum.plcnext-community.net/t/how-does-plcnext-protect-programs-and-function-blocks-from-being-copied-and-modified/11421
- Official examples cluster around the same gaps: `PLCnext/OpcUaMethods`,
  `PLCnext/MqttGdsConnector`, `PLCnext/SharedNativeExamples`
  (https://github.com/topics/plcnext, 22 public repos)
- Store hosts a free `IIOT_Library` MQTT client library PDF
  (https://s3.eu-central-1.amazonaws.com/plcnext-store-prod/doc/IIOT_Library_1-20210120091641.pdf)

**Inference:** connectivity glue (MQTT/OPC UA/Modbus/JSON/XML) is the recurring
job users cannot get done out of the box.

### 2.4 Prior workspace finding (do not ignore)

`gumroad/gumroad-research/CODE_SELLABILITY_ANALYSIS.md` scored the PLCnext blocks
**5.5/10**: credible €39–79 niche SKU, clean proprietary licence (no licence
file), but a small platform audience and "industrial buyers rarely discover
products on Gumroad". Validating the XML in PLCnext Engineer was listed as a
user-only blocker. The Toolform storefront + SEO guides partially address the
discovery problem; community posts are still needed.

---

## 3. Detailed options

### Option 1 — EdgeStack for PLCnext (ship first)

**Local evidence:** `plcnext-edge-iot-stack/` contains 12 built zips (latest
`dist/plcnext-turnkey-edge-iot-stack-v1.6.1.zip`, 610 KB), a 260 KB field manual
PDF, `market/gumroad-cover-1280x720.png`, `market/gumroad-thumbnail-600x600.png`,
and a complete paste-ready `market/GUMROAD_LISTING.md` priced at **$49 Standard /
$89 Commercial**. `VERIFICATION.md` (254 lines) documents static, flow-logic and
simulator checks and a GitHub-hosted Docker smoke test; hardware/runtime
Layer B/C are honestly left as an owner checklist.

**Why it is the strongest option:** zero remaining build work, a specific
hardware pain (AXC F 1152/2152 512 MB RAM and eMMC wear), and it lands in the
store's paid "Function Extension" category rather than the free-library bucket.

**Price check:** store function extensions range from $90 to $410; $49/$89 is
conservative and defensible for Gumroad. Consider raising the commercial tier
toward $149 if a PLCnext Store listing ever converts.

**Risk:** marketing claims must stay honest — "production-ready" is only true
after the owner runs the Layer B/C hardware checklist. Keep "third-party, not
safety-rated" notices from the listing.

### Option 2 — IIoT Pro function-block library

**Build:** extend the existing 8 blocks (`FB_PID_AW`, `FB_Alarm`,
`FB_Analog420mA`, `FB_Booster2Pump`, `FB_MotorStartStop`, `FB_RampLimiter`,
`FB_TimerPlus`, `FB_Totalizer`) with MQTT publish/subscribe, JSON
build/extract, OPC UA method call, Modbus master, HTTP/REST and structured
alarm/email blocks. Ship as PLCnext Engineer 2026.6 XML plus a PDF manual.

**Price:** €79–119. Precedent: our current 8-block library is live at €50; store
libraries are $90–$185; TIA Portal Master FB Library €149 (cited in the earlier
research).

**Validation needed:** import into PLCnext Engineer — user-only step, unchanged
from the earlier finding.

### Option 3 — Energy & charging toolkit

**Build:** ready-to-import blocks for CHARX/EEM energy meters, 4–20 mA and
power measurement, plus a Node-RED/Grafana energy dashboard (reuse VoltWise
safety/audit ideas internally; do not sell VoltWise itself — it is Apache-2.0
and competes with free EMHASS/PredBat).

**Price:** €99–149. Precedent: Symcon from €160; store Energy T&D and charging
library family is populated but free.

**Risk:** highest build cost and longer support tail.

### Option 4 — PLCnext Engineer toolkit (desktop tool)

**Build:** a small Windows tool that validates PLCnext Engineer project XML,
reports broken library references, and packages/licences a block library for
distribution.

**Price:** €39–69. **Evidence is weakest** — forum protection questions exist
but no measured willingness to pay. Build only after options 1–2 sell.

---

## 4. Next actions (no credentials needed from you for the research itself)

1. Add EdgeStack to Gumroad and the Toolform site using the existing listing
   copy, zip, cover and thumbnail. (Publishing needs your Gumroad login.)
2. Validate the eight existing block XMLs in PLCnext Engineer — the one
   remaining user-only technical gate.
3. If that passes, scope Option 2 as a v2 library and pre-price it at €89.
4. Consider a PLCnext Store developer account as a second channel; it reaches
   the native audience Gumroad cannot. Free registration, but a business
   customer account appears to be required for purchases.

## Sources

- https://www.plcnextstore.com/ (live catalog + prices)
- https://www.plcnext-community.net/about-plcnext-technology/plcnext-store/
- https://www.plcnextstore.com/become-a-developer (rendered)
- https://store.plcnext.help/st/Home.htm (developer info center)
- https://forum.plcnext-community.net/ and https://github.com/topics/plcnext
- Local: `plcnext-edge-iot-stack/market/GUMROAD_LISTING.md`, `VERIFICATION.md`,
  `dist/*.zip`, `gepubliceerd/IEC61131_ControlBlocks_v1.0.xml`,
  `gumroad/gumroad-research/CODE_SELLABILITY_ANALYSIS.md`
