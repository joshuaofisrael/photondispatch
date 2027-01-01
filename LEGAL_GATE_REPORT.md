# Legal gate report — photondispatch.com (2027-01-01)

Branch: `legal-gate-2027-01` (draft PR only; do not merge/deploy).  
Operator: Joshua Israel Ventures LLC.  
This report does **not** claim zero risk or legal compliance.

## Overlapping open PRs (do not merge this gate into them)

| PR | Branch | Title | Overlap |
|---|---|---|---|
| [#51](https://github.com/joshuaofisrael/photondispatch/pull/51) | `cursor/quantum-cloud-directory-5352` | Add a sourced quantum cloud directory | Mentions live FCA hold; directory/data rights separate from patent hold |
| [#50](https://github.com/joshuaofisrael/photondispatch/pull/50) | `cursor/adsense-content-depth-0a4d` | Add evergreen guides and expand thin pages | AdSense/content depth vs this gate’s empty `ads.txt` / no AdSense load |
| [#49](https://github.com/joshuaofisrael/photondispatch/pull/49) | `cursor/ga4-consent-mode-v2-eae0` | Load GA4 on every page with Consent Mode v2 | **Conflicts** with this gate’s conservative “no gtag until Accept” approach (PR #49 grants analytics outside EEA by default) |
| [#48](https://github.com/joshuaofisrael/photondispatch/pull/48) | `cursor/about-and-daily-claim-0cb0` | Expand About and make the daily claim follow the record | About/claim wording; low direct conflict |

## Live vs repo

- Live Cloudflare Pages is partly ahead/behind the repo snapshot.
- Live privacy (fetched 2027-01-01) already omitted AdSense claims (`Last updated: 7 December 2026`); repo privacy was still older and claimed possible AdSense — **fixed on this branch** (1 January 2027 text; no AdSense load).
- Live homepage figcaptions used inadequate **“Source”** labels; this branch keeps visible **“AI-generated image”** (port to live on deploy approval).
- Live still loads `googletagmanager` / Cloudflare beacon before consent in Playwright tests — **live-only behavior; fix is on this branch** (`consent.js` v3 + gated beacon).

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved / owner |
|---|---|---|---|---|---|---|---|
| photondispatch.com | https://photondispatch.com/news/ibm-quantum-job-sharing-patent.html | Patent story uses The Quantum Insider citing Patentlyze only; no USPTO/PatentsView primary link; commercial-aggregator class without proof of republication rights. No separate bulk “patent dataset” files exist in-repo. | P0 | `content/articles.json` sources → thequantuminsider.com; body names Patentlyze; light Google Patents title search returned no publication number this sprint | `status=HOLD_REVIEW` + rule 8 flag; full text replaced with 200 hold page; JSON preserved in `_legal_hold/`; `LEGAL_HOLD_PATENT_DATASETS=true`; claim_status `reported`; license-manifest row | Hold page present (legal_pages_check PASS); build emits hold page | Rebuild from USPTO bulk/PatentsView primary record or counsel clearance — **Joshua / counsel** |
| photondispatch.com | https://photondispatch.com/news/fca-quantum-experimentation-group-financial-crime.html | Stale “Registration closes 31 December 2026” still live after deadline; HIGH legal-hold keywords (crime/fraud/laundering) already flagged but full text stayed live via “already live” keep path | P0 | Live HTML still had “closes 31 December 2026”; `review/check_content.py` HIGH rule 1 | Past-tense registration wording in held JSON; hold page replaces full text; corrections log entry; `LEGAL_HOLD_FCA_ARTICLE=true` | Hold page OK; local build OK | Joshua HIGH review before any full republish — **Joshua** |
| photondispatch.com | sitewide news | Quantum news accuracy: announced vs reported vs confirmed not labelled; several stories secondary-only | P0 | No `claim_status` field before; standards partially described confirmation | Added `claim_status` (`announced`/`reported`/`confirmed`) + on-page Status line; standards section expanded; patent=`reported`, FCA=`announced`; heuristic backfill | Spot-check article HTML Status line after build | Manual primary-source upgrades for secondary-only stories still needed — **Joshua / editor** |
| photondispatch.com | https://photondispatch.com/ (live) | AI illustration labels inadequate on live (“Source” only) | P0 | Live figcaption sample: `<a …>Source</a>` (169 cards) | Repo/branch keeps `AI-generated image` on cards/heroes/inlines; image-policy text forbids Source-only | legal_pages_check: 71 homepage AI labels; axe 0 violations on home | Deploy approval required to replace live “Source” — **Joshua** |
| photondispatch.com | https://photondispatch.com/assets/consent.js (live) | Nonessential GA/beacon requests before consent; no GPC; page_location not stripped; CF beacon ungated | P0 | Playwright live first_load hit googletagmanager + beacon + GA collect | Conservative consent.js v3: no gtag/beacon until Accept; equal Accept/Reject; Cookie settings; GPC via `navigator.globalPrivacyControl` as Reject; `page_location` path-only; privacy text aligned | **Local** consent cases PASS (no third-party before consent / after Reject). **Live** still fails until deploy | HTTP `Sec-GPC` header not enforceable on static GitHub Pages alone — **Joshua / qualified engineer**; Google-certified CMP if personalized EEA ads ever enabled — **Joshua** |
| photondispatch.com | https://photondispatch.com/privacy.html | Repo privacy claimed AdSense “may show” while ads.txt empty / disclosure says no ads; CF analytics described as always-on | P1 | Repo `build.py` privacy string vs empty `ads.txt` + disclosure | Privacy updated 1 Jan 2027: no AdSense currently; analytics/beacon only after Accept; GPC + page_location documented | legal_pages_check PASS | Counsel review of privacy still recommended — **counsel** |
| photondispatch.com | legal pages inventory | Operator naming / pages present | monitor | about/terms/privacy/disclaimer/copyright/disclosure/corrections/contact/standards/image-policy | Left intact; LLC named | legal_pages_check PASS (“no finding” beyond noted consent/AdSense mismatches now fixed) | Trademark/DBA clearance — **counsel** |
| photondispatch.com | accessibility (home, privacy, NASA article) | WCAG automated target | P1 | axe-core 4.10.2 | No code change required for zero automated violations found | `review/a11y_axe_results.json`: 0 violations on 3 pages; incomplete=1 each | Automation ≠ conformance — **qualified a11y review** |
| photondispatch.com | USPTO / PatentsView / Lens / PatSnap / Google Patents | Terms recording for patent data sources | P0 | See `license-manifest.csv` | Manifest rows + hold of aggregator-sourced article | Manifest written; some third-party terms URLs 403/404 on light fetch | Confirm USPTO bulk redistribution limits & any aggregator licenses with **counsel** |
| photondispatch.com | hazardous how-to / COPPA animal sites / paid TaxDeedPack etc. | Out of scope for this repo’s products | monitor | PhotonDispatch is quantum news static site | no finding in-repo for those portfolio P0 tools | n/a | Other domains’ agents — **Joshua** |

## Tests actually run

| Test | Result |
|---|---|
| `python3 build.py` | PASS — 69 articles built; 2 hold pages |
| `sh review/tests/run_tests.sh` | PASS |
| `python3 tools/legal_pages_check.py` | PASS |
| `python3 tools/consent_test.py` | LOCAL_PASS; live still pre-consent tracking (expected until deploy) — results in `review/consent_test_results.json` |
| axe-core on `/`, `/privacy.html`, NASA article | 0 violations — `review/a11y_axe_results.json` |
| Link check (hold pages + privacy + standards) | Local 200s via consent/a11y servers; live fetch used browser UA |

## Unresolved (owners)

1. **Joshua / counsel** — Clear or permanently retire patent article; prefer USPTO/PatentsView primary rebuild.  
2. **Joshua** — HIGH review of FCA financial-crime article before full text returns.  
3. **Joshua** — Deploy approval only after reviewing this draft PR (never auto-merge).  
4. **Joshua / engineer** — Edge handling for HTTP `Sec-GPC` if required beyond `navigator.globalPrivacyControl`.  
5. **Joshua** — Reconcile overlapping PR #49 (non-conservative GA defaults) with this gate before any analytics deploy.  
6. **Counsel** — Portfolio trademark/DBA; privacy counsel pass; aggregator license questions in manifest.

## What remains unverified

- Exact USPTO bulk/Open Data redistribution clauses beyond the public portal landing pages reachable this sprint.  
- Lens / PatSnap full contract terms (HTTP errors on light fetch).  
- Whether a USPTO publication number exists for “Quantum Queue Optimization for Error Mitigation” (not found in a single light Google Patents query).  
- Live geo-IP CMP behavior (cannot simulate real EEA geo-IP).  
- Full manual WCAG 2.2 AA (keyboard/screen reader) beyond axe automation.
