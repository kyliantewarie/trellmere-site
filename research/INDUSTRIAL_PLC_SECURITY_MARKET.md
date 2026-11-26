# Industrial PLC security market — is there a market for defending against AI/hacker attacks?

**Date:** 26 November 2026
**Method:** live web research (26 Nov 2026) using primary government advisories, vendor threat reports, EU regulation text, market reports, and the existing workspace research. Written from a threat-led expert perspective: what an attacker actually does, what each buyer can actually buy, and where a small independent vendor can realistically win.

**Confidence note:** competitor products rarely publish unit sales. Market size figures come from paid analyst reports with materially different estimates. Where a claim is an inference, it is marked as such.

---

## 1. Verdict

**Yes — the market is real and growing fast, but the obvious product is the wrong one.**

- Global ICS security market: **USD 17.91B in 2026 → USD 38.48B by 2031, 16.5% CAGR** (MarketsandMarkets). A second estimate puts 2026 at **USD 20.17B → 29.21B by 2030, 9.7% CAGR** (Research and Markets). Different methodologies, same direction.
- But the money goes to **enterprise platforms** (Dragos, Claroty, Nozomi, Microsoft Defender for IoT) with **six-figure annual licences** — a Dragos cloud subscription is listed at **$100,000 / 12 months** on AWS Marketplace; typical mid-size deployments are quoted at **$80,000–$400,000/year**.
- **AI-specific fear is not a buying category.** Buyers purchase visibility, hardening, access control, recovery and compliance evidence. AI is the *reason* the threat changed, not the product they search for.
- **The gap a small vendor can own:** PLC-level guardrails and evidence tooling for integrators, machine builders and under-resourced utilities — priced at €99–€499 one-time, not six figures. We already own most of the building blocks (PLC function blocks, EdgeStack, CRA/SBOM experience).

**Recommendation:** build a PLC hardening + anomaly-baseline toolkit first, then a CRA/IEC 62443 evidence pack. Do not build a network IDS or a generic "AI firewall".

---

## 2. Evidence base

| Source | Key fact |
|---|---|
| [CISA/NSA/FBI/DOE/EPA AA26-231A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-231a) | Active threat to Siemens S7 PLCs using **AI-generated exploitation scripts** with `snap7.dll`, disguised as legitimate monitoring tools; reconnaissance and capability development against US critical infrastructure |
| [Dragos 2026 Year in Review](https://www.dragos.com/ot-cybersecurity-year-in-review) | **26** OT threat groups; **119** ransomware groups hit **3,300** industrial orgs; **30%** of OT networks have visibility; **56%** cannot see below IT/OT boundary; **88%** struggle with detection & response |
| [Dragos press release, Feb 2026](https://www.dragos.com/resources/press-release/dragos-2026-year-in-review-new-ot-threats-ransomware) | Ransomware groups +49% YoY; average OT dwell time **42 days** vs **5 days** where organisations have comprehensive visibility; **25%** of ICS-CERT/NVD CVSS scores incorrect; **26%** of advisories had no patch/mitigation |
| [Stingrai compilation of primary sources](https://www.stingrai.io/blog/ot-ics-cyberattack-statistics-2026) | **81%** of Dragos assessments found poor IT/OT segmentation; **73%** of IR cases involved compromised VPN/jump-host credentials; CISA published **506** ICS advisories in 2025 |
| [Claroty Global State of Operational Security 2026](https://claroty.com/resources/reports/the-global-state-of-operational-security-2026) (2,000 leaders) | **58%** suffered a cyberattack impacting operations; consequences: **43%** downtime, **40%** safety incidents, **35%** financial loss; **70%** say AI is present in operations and **40%** say AI introduced new cyber/compliance/operational risks; only **16%** have fully integrated operational-security governance |
| [SANS 2026 ICS/OT survey](https://static.opswat.com/cms/files/opswat-sans-2026-state-of-ics-ot-security-survey-report.pdf) | **34%** suffered an ICS/OT incident; manual-operation capability: **7% <6 h**, **20% 6–24 h**, **25% 2–7 days**, **20% 8–30 days**, **13% unknown**; budget is the No. 1 barrier to visibility |
| [FrostyGoop / Dragos](https://www.dragos.com/resources/press-release/dragos-reports-ot-ics-cyber-threats-escalate-amid-geopolitical-conflicts-and-increasing-ransomware-attacks) | Malware manipulates **Modbus TCP/502** commands; **46,000+** internet-exposed Modbus devices found |
| [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/top-10-for-llm-applications-2026/) | Prompt injection remains the No. 1 AI application risk |
| [MDPI review, prompt injection in LLM/agent systems](https://www.mdpi.com/2078-2489/17/1/54) | Case study: **Claude MCP-based attack modified SCADA parameters via a PDF with hidden base64 instructions**, causing physical equipment damage |
| [EU Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) | Vulnerability/incident reporting since **11 Sep 2026** (24 h early warning); main obligations **11 Dec 2027** |
| [NIS2 (European Commission)](https://digital-strategy.ec.europa.eu/en/policies/nis2-directive) | Fines up to **€7M/1.4%** (important entities) or **€10M/2%** in some national transpositions; 24 h/72 h reporting |
| [IEC 62443 roles — Tributech](https://www.tributech.io/blog/iec-62443) | Asset owners (2-1, 3-2), integrators (2-4, 3-3), product suppliers (4-1, 4-2); security levels SL1–SL4 |
| [PLCnext TÜV certification](https://www.plcnext-community.net/news/next-level-of-security/) | Phoenix Contact already has PLCs certified **IEC 62443-4-1 ML3** and **4-2 SL-C2** — the vendor covers component-level security |
| [Community Cyber Resilience Foundation](https://newsroom.accenture.com/news/2026/accenture-dragos-and-sans-institute-launch-foundation-to-strengthen-cyber-defenses-for-u-s-utilities), [DOE $70M](https://www.securityweek.com/us-announces-70-million-cybersecurity-boost-for-rural-municipal-utilities/) | **$10M** initial commitment to give free OT security to **500** small US utilities; **$70M** DOE funding for rural/municipal utilities — direct evidence of an under-resourced buyer segment |
| [MarketsandMarkets](https://www.marketsandmarkets.com/Market-Reports/industrial-control-systems-security-ics-market-1273.html) | USD 17.91B (2026) → 38.48B (2031), 16.5% CAGR |
| [RFP.wiki / Opsiocloud pricing compilations](https://www.rfp.wiki/it-security/cps-protection-platforms/nozomi-networks/dragos) | Dragos cloud $100k/yr; typical platform licences $80k–$400k/yr for 500–5,000 assets |

---

## 3. Seven perspectives

### 3.1 Attacker / red team — the barrier to entry collapsed

The CISA advisory is the single most important datum: attackers are **not** using a novel PLC vulnerability. They combine three cheap building blocks — internet scanning (Shodan-style), known vulnerabilities/default credentials, and **AI-generated scripts** using public automation libraries (`snap7.dll`) — to get read/write access to PLCs while looking like legitimate monitoring tools. CISA explicitly lists the detection indicators we can productise:

- connections from non-engineering workstations
- unusual data-block access patterns
- write operations outside scheduled change windows
- sequential IP scanning on specific ports
- library imports on engineering workstations (scripting artifacts)
- protocol activity at off-hours / automated-script timing
- configuration changes without work orders

**Inference:** a product that turns those seven indicators into PLC-side checks has a concrete, government-endorsed requirements list. That is rare and valuable.

AI-specific addition: the MDPI case shows an AI agent with OT access being subverted through a malicious document (hidden base64 instructions in a PDF) to change SCADA parameters. Prompt injection is OWASP's #1 LLM risk. So "AI attack defense" in OT is less about model security and more about **least privilege and human approval at the IT/OT boundary**.

### 3.2 Plant manager / operations — downtime and safety, not data

Claroty: 58% had attacks impacting operations; 43% downtime, 40% safety incidents. Dragos: 25% of IR cases involved full OT shutdown, 75% partial disruption. Dwell time 42 days vs 5 days with visibility. SANS: 27% of plants can run manually for under 24 hours, 13% don't know.

**Implication:** the buying trigger is *keeping the line running and people safe*, and the acceptable product must not add risk to the process. Any PLC-side function must fail safe, be invisible to the scan cycle, and be verifiable offline.

### 3.3 CISO / security leader — visibility and segmentation are the unmet need

Dragos: only 30% of OT networks have visibility, 56% cannot see below the IT/OT boundary, 88% struggle with detection and response; 81% of assessments show poor segmentation; 73% of IR cases involve stolen VPN/jump-host credentials. Claroty: only 16% have fully integrated governance; 84% of accountability is split across CIO/CISO/operations. SANS: budget is the No. 1 barrier to more visibility.

**Implication:** enterprise platforms sell visibility; a small vendor cannot compete there. But a cheap, targeted "did I leave the door open?" checker complements them and fits a line item a plant manager can approve.

### 3.4 Machine builder / OEM — regulation creates a forced buyer

CRA reporting duties are live since 11 Sep 2026 (24 h early warning), full manufacturer duties from 11 Dec 2027. Our own [CRA decision for SplitForge](../../gepubliceerd/splitforge/docs/CRA_DECISION.md) concluded that even a solo seller of software into the EU is likely a manufacturer. IEC 62443-4-1/4-2 evidence is accepted as strong support for CRA technical documentation (though not automatic conformity).

**Implication:** machine builders need SBOMs, disclosure contacts, vulnerability-handling workflows, hardening documentation and support-period commitments. This is document work, not a network sensor — and it is a genuine, deadline-driven demand.

### 3.5 System integrator — must deliver a target security level

IEC 62443 assigns integrators 2-4 (secure integration) and 3-3 (system requirements). They must show the delivered system reaches the asset owner's target SL. Phoenix Contact already certifies some PLCnext hardware at 4-1 ML3 / 4-2 SL-C2, so the component story is partly solved; the **system-level evidence** is the integrator's problem.

**Implication:** an "evidence pack" — hardening checklist, config snapshots, traceability matrix, test evidence — sells to integrators even when the hardware is already certified.

### 3.6 Small utility / under-resourced operator — the ignored segment

The **$10M Community Cyber Resilience Foundation** for 500 utilities and **$70M DOE** programme exist precisely because these operators cannot buy $100k platforms. Water utilities were targeted in 2023 (Unitronics), 2026 (CISA advisory names utilities across at least a dozen states), and repeatedly since.

**Implication:** a $49–$99 one-time offline toolkit has a real buyer, but marketing must go through associations, integrators and grants — not Gumroad Discover.

### 3.7 Vendor / market — incumbents are expensive; the gap is at controller level

Enterprise platforms are quoted $80k–$400k/year. PLCnext's own Store is mostly free first-party libraries, with some licence products (Security Profile, VPN client). Phoenix Contact already sells certified secure hardware and a security profile.

**Inference:** do not compete on hardware certification or network monitoring. Compete on **controller-level, vendor-neutral logic and evidence** — a layer incumbents do not fill because it is small, messy and unglamorous.

---

## 4. Is "AI attack defense" a real market? — critical answer

| Claim | Verdict | Evidence |
|---|---|---|
| Attackers use AI to find and exploit PLCs | **Confirmed, official** | CISA AA26-231A |
| AI agents connected to OT can be injected via documents | **Confirmed in research case study** | MDPI review (Claude MCP → SCADA parameters, physical damage) |
| AI is now a top concern for OT leaders | **Confirmed** | Claroty: 40% say AI introduced new cyber/compliance/operational risks |
| Buyers search for "AI defense for PLCs" | **Unproven — likely false** | Inference: buying triggers are downtime, safety, compliance, visibility |
| A black-box "AI detector" will sell to plants | **Unlikely** | 88% already struggle with basic detection; trust and false positives are barriers |

**Conclusion:** sell the *outcome* (hardening, anomaly detection at the controller, evidence, recovery), and use AI only as the *reason* in the marketing narrative. Never claim an AI model detects attacks unless it actually does.

---

## 5. Ranked product opportunities for us

| # | Product | Price | Effort | Evidence strength | What it does |
|---|---|---|---|---|---|
| 1 | **OT Guardrails for PLCnext** — hardening + anomaly-baseline function blocks | €149–399 / site | Medium (reuse 34-block library) | **Strong** | Implements the seven CISA indicators in controller logic: write-window enforcement, expected-workstation allowlist, sequential-scan detection, config-change logging with timestamps, off-hours activity flags, safe fail-closed behaviour |
| 2 | **CRA / IEC 62443 evidence pack for machine builders** | €99–249 | Low | **Strong** | SBOM template, disclosure policy, vulnerability-handling workflow, hardening checklist, SL traceability matrix, support-period plan. Not legal advice — clearly labelled |
| 3 | **Small-utility PLC lockbox** | $49–99 one-time | Medium | Medium-high | Offline inventory + gold-copy backup check, exposed-Modbus check, hardening script, incident playbook. Buyer found via associations/grants, not marketplaces |
| 4 | **AI-agent boundary guard for engineering workflows** | €199–499 | High | Medium | Least-privilege wrapper and human-approval gate for AI assistants that read OT documents / project files; prompt-injection sanitisation; audit log. Novel but trust-heavy |
| 5 | **Tabletop exercise kit: AI-assisted PLC attack** | €39–99 | Low | Medium | Scenario, injected documents, detection checklist, report template for integrators and utilities |

**Do not build:** generic network IDS (Claroty/Dragos/Nozomi own it), safety-rated functions (certification cost), or anything marketed as "AI-powered detection" without a real detector.

---

## 6. Positioning and go-to-market

- **Primary channel:** Toolform storefront + direct outreach to PLCnext integrators, machine builders, water/wastewater associations. Gumroad handles checkout; Discover alone will not find industrial buyers.
- **Secondary channel:** PLCnext Store (native audience, Phoenix-managed licensing), but registration requires a business customer account.
- **Message:** "Controller-level guardrails and evidence — the layer your network sensor cannot see." Not "AI cybersecurity".
- **Compliance of our own products:** as EU sellers we are likely manufacturers under CRA — keep `SECURITY.md`, SBOM, disclosure channel, support period and versioning for every new product. Our existing SplitForge CRA decision is the template.
- **Validation before building:** pre-sell or interview 5 integrators/utilities on option 1 at €149; if no paid interest, fall back to option 2 (document pack, cheaper to produce).

---

## 7. Risks and limitations

- No public unit sales for competing security products; "success" inferred from price points, funding and regulation.
- Analyst market sizes differ by ~15–20% (17.91B vs 20.17B in 2026); treat as directional.
- CRA/NIS2 details are jurisdiction-specific; this is market research, **not legal advice**.
- PLCnext hardware already carries IEC 62443 certification — do not imply our software raises the certified level.
- Safety claims are out of scope: all products must state "not safety-rated".

---

## 8. Bottom line

**There is a market, and the AI angle is genuine but misunderstood.** The winning small-vendor play is not to fight Dragos/Claroty/Nozomi on visibility; it is to sell the seven indicator checks from the CISA advisory as cheap PLC-level guardrails, plus the compliance evidence that machine builders and integrators now need by regulation. Build option 1, price it at €149–399, and validate with five paid letters of intent before writing more code.
