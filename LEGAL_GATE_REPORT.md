# Legal gate report — whichflbeach.com (1 Jan 2027)

Domain: **whichflbeach.com**  
Repo: `joshuaofisrael/whichflbeach`  
Branch: `legal-gate-2027-01`  
Rule: draft PR only; do not merge; do not deploy.

## Overlapping open PRs

| PR | Title | Overlap |
| --- | --- | --- |
| [#17](https://github.com/joshuaofisrael/whichflbeach/pull/17) | Deepen beach fact blocks and add county best-for pages | Content/structure on beach + county pages; pending. May need restack after this gate. |
| [#16](https://github.com/joshuaofisrael/whichflbeach/pull/16) | Recheck beach fees and add two planning guides | Fee/guide accuracy; low direct conflict with this gate. |
| [#15](https://github.com/joshuaofisrael/whichflbeach/pull/15) | Add Sarasota /today/ conditions, trip cards, and beach favorites | **Direct P0 overlap.** Live site already serves `/today/` + `today.js` (live-only vs `main`). This gate holds browser-fetched live readings and replaces `/today/` with an Unknown fail-closed hold page. |
| [#14](https://github.com/joshuaofisrael/whichflbeach/pull/14) | Expand thin pages and add guides for AdSense content quality | Thin-page / AdSense quality; watch privacy/ad claims. |
| [#13](https://github.com/joshuaofisrael/whichflbeach/pull/13) | Load GA4 on every visit with Consent Mode v2 | **Conflicts with consent gate.** Live currently loads gtag + CF beacon before Accept (matches this PR’s model). This gate restores Accept-only loading + GPC-as-reject. |

## Issue table

| domain | exact URL | observed issue | priority | current evidence | fix made | test results | unresolved / owner |
| --- | --- | --- | --- | --- | --- | --- | --- |
| whichflbeach.com | https://whichflbeach.com/today/ (live-only; not on `main`) | Live interactive conditions module can be read as beach status without **Unknown** fail-closed labeling; uses “Missing data” / “Stale data”; no dedicated Unknown rows for water quality / flags / rip / red tide | P0 | Live title “Sarasota Tides and Conditions Today”; `assets/today.js` marks Missing/Stale; FAQ asks “safe to swim” | Repo: `LEGAL_HOLD_LIVE_CONDITIONS`; `/today/` hold page with Unknown rows + FL DOH / NWS rip / FWC links; beach pages get same panel; `_legal_hold/live-conditions/` | Local build: hold page 200; check.py 0; legal_gate 0. Live still serves interactive module until deploy approval | Port hardened Unknown wording into PR #15 before releasing hold — **Joshua** / safety review |
| whichflbeach.com | https://whichflbeach.com/beaches/*/ (all beach pages) | Live status could be implied from planning prose; NWS rip links incomplete on many pages | P0 | Prior red-tide blurb said “read those before you swim” without Unknown panel or NWS rip row | Fail-closed conditions panel on every beach; NWS rip + Healthy Beaches in sources; swim FAQ answers no clearance | Regenerated 75 beach pages; spot-check Siesta | Ongoing review if PR #15 reintroduces beach modules — **Joshua** |
| whichflbeach.com | https://whichflbeach.com/guides/beach-flag-colors/ | Green-flag county wording could read as green-light | P0 | Fort Lauderdale line previously “normal care is enough” | Softened to “describes calm conditions”; explicit “not a clearance” / “not permission” | Guide rebuilt | no finding remaining on this wording after rebuild |
| whichflbeach.com | https://whichflbeach.com/ (live analytics) | Nonessential GA4 + CF beacon before consent; live `consent.js` says GA loads on every visit; no GPC handling | P0/P1 | Consent test live US/EEA-like: 4 tracking requests before interaction; GPC did not deny | Branch: Consent Mode defaults denied; gtag + CF beacon load only after Accept; GPC → denied; page_location stripped to origin+path; privacy/ad-disclosure match | Local consent test **PASS** (US + EEA-like). Live still fails until deploy | Deploy of this branch — **Joshua**. Certified CMP for personalized EEA ads — **Joshua** (unresolved; ads detached today) |
| whichflbeach.com | https://whichflbeach.com/privacy/ · /ad-disclosure/ | Policy claimed AdSense script + ads.txt line while script detached and ads.txt empty | P1 | Live/privacy text vs empty `ads.txt` and `if False` AdSense in build | Privacy + ad-disclosure updated to detached AdSense / empty ads.txt; CMP gap stated | Legal pages check: all 200 local | Owner decision when to reattach AdSense — **Joshua** |
| whichflbeach.com | Guide AI thumbnails under `/assets/images/guides/` | Beach/guide images need asset-level license evidence | P1 | Three AI JPG/PNG files; image-policy credits; no park photos found | `license-manifest.csv`; image-policy updated; AI credits remain on-page | Manifest committed | Generator/vendor license files still “none found” for AI tools — **Joshua** if commercial reuse questioned |
| whichflbeach.com | Legal inventory | Need reachable legal/contact pages | P1 | Crawl of privacy, terms, disclaimer, copyright, ad-disclosure, contact, about, image-policy, methodology | Left adequate pages in place; disclaimer/privacy updated for swimming + consent accuracy | All listed legal pages **200** local; internal link check on changed pages **0 broken** | no finding (pages present and linked) |
| whichflbeach.com | Accessibility WCAG target | Related-read thumbnail links lacked accessible names | P1 | axe `link-name` serious on Siesta + red-tide | `aria-label` on nextread thumb links | axe on `/`, `/today/`, Siesta, red-tide, privacy: **0 violations** after fix | Automated axe ≠ full WCAG conformance — monitor |
| whichflbeach.com | Homepage / methodology / about | General planning site without live Unknown pattern | monitor | Footer previously “We do not post live water conditions” | Footer + about + home FAQ/panel updated to Unknown / obey flags | Rebuilt | no finding for remaining low-risk hubs beyond this gate |

## Tests actually run

| Test | Result |
| --- | --- |
| `python3 _build/build.py --launch` | 75 beaches, 83 sitemap URLs |
| `python3 _build/check.py --launch` | 125 files, 0 issues |
| `python3 _build/legal_gate.py check --no-queue` | 125 pages, 0 HOLD_REVIEW |
| Consent Playwright (`_build/tests/consent_test.mjs`) local US + EEA-like | PASS: 0 nonessential before consent / after reject / after withdraw; Accept+Reject equal; Cookie settings present; GPC → denied; Accept loads analytics |
| Consent Playwright against **live** | FAIL (expected pre-deploy): gtag + CF beacon + GA collect before Accept; GPC not applied. Note: real geo-IP cannot be simulated |
| axe-core (`_build/tests/a11y_scan.mjs`) on `/`, `/today/`, Siesta, red-tide, privacy | 0 violations after thumb-link fix (earlier: 2 serious `link-name`) |
| Legal pages + internal link check (`_build/tests/legal_pages_check.mjs`) | All legal URLs 200 local; 0 broken internal links on changed set |
| License manifest | `license-manifest.csv` present |

## Live vs repo

- **Live is ahead of `main`:** `/today/`, `assets/today.js`, beach conditions modules, and a “GA on every visit” `consent.js` are live but not on default-branch `main`.
- Repo-side fix in this PR: hold `/today/`, Unknown panels sitewide, consent restore, policy accuracy, licenses.
- After owner deploy approval, live interactive module is replaced by the hold until PR #15 is hardened and the hold flag cleared.

## Unresolved (owners)

1. **Joshua** — Approve deploy of this draft; do not merge without review.
2. **Joshua** — Decide when to lift `LEGAL_HOLD_LIVE_CONDITIONS` and whether to merge a hardened PR #15.
3. **Joshua** — Certified CMP before personalized AdSense in EEA/UK/CH (ads detached today).
4. **Joshua** — AI image generator/vendor proof if needed beyond on-page AI labels.
5. **Counsel** — Optional: LLC/trademark clearance and broader consumer-protection review (not claimed complete here).

This report does not claim zero risk or legal compliance.
