# GoChinaTrip AI visibility and conversion acceptance — 2026-12-19

## Executive verdict

The latest complete OpenSEO consumer-answer run found **0 GoChinaTrip mentions and 0 owned-site citations in 16/16 answered neutral prompts** (8 prompts × ChatGPT and Gemini, US English). Collection coverage was 16/16, with no failed or no-answer cells.

This is a measured discovery/recommendation gap in the tested sample, not proof that the platforms never recommend GoChinaTrip elsewhere.

The connected GA4 property recorded **zero key events and zero transactions** in the 28-day reporting window 2026-11-21 through 2026-12-18. GA4 Admin configuration exists and returned no configuration issues, but that does not prove the site actually emitted those events.

## 1. AI answer monitoring

- Project: GoChinaTrip, OpenSEO project ID `3d72dfe3-e0a9-4aba-8c2d-979fd1dcb6d8`
- Run ID: `7c033029-52f9-42c3-ab86-2d08e3f0f16a`
- Collection: 2026-12-16 06:12–06:16 UTC
- Market/language: United States / English
- Engines: ChatGPT and Gemini
- Prompt set: 8 neutral non-brand pre-departure readiness prompts, each tested on both engines
- Coverage: 16 expected, 16 completed, 0 failed, 0 no-answer
- GoChinaTrip: 0/16 mentioned; 0/16 cited
- ChatGPT: 0/8 mentioned; 0/8 cited
- Gemini: 0/8 mentioned; 0/8 cited

The 2026-12-15 run was partial (4/16 answered, 12 failed) and must not be treated as a full negative result. The 28-day trend endpoint returned `no_previous`; there is not yet a valid prior-period comparison. Do not claim an improving or declining trend.

### Answer-level examples inspected

**ChatGPT — “Is there a free China travel readiness test for first-time visitors?”**
- Named China Travel Toolkit, SinoSurvival and WayToEast.
- Cited their tool/checklist pages.
- Did not mention or cite GoChinaTrip.
- The answer positioned China Travel Toolkit as a free short readiness test and described its scope.

**Gemini — same readiness question**
- Named Land in CN, China Panorama and ChinaReady.
- Cited their readiness/quiz pages.
- Did not mention or cite GoChinaTrip.

**ChatGPT — “Can I rehearse realistic China travel situations before departure?”**
- Offered to conduct role-play itself, including hotel, taxi, restaurant and station interactions.
- Cited two Hi-China editorial guides about apps and pre-trip setup, not GoChinaTrip's rehearsal page.
- This demonstrates that “interactive practice” alone is not a sufficiently distinctive message: assistants can offer role-play directly. GoChinaTrip's evidence-backed incremental value is its specific repeatable workflow: six preparation checks, six defined decision scenarios, feedback, backup actions, copyable Chinese phrases and a personal action plan.

These observations suggest two hypotheses to test, not proven causes:
1. Dedicated third-party tool pages are currently more visible/citable for readiness-test intent.
2. GoChinaTrip's structured rehearsal differentiation is not consistently surfaced by the sources cited for generic role-play queries.

## 2. Source landscape observed

Across the 16 answers, 43 distinct citation domains were recorded. Frequent sources included:
- english.www.gov.cn — 6 answers
- mychina.guide — 4
- travel.state.gov — 3
- www.12306.cn — 3
- www.reddit.com — 3
- www.trip.com — 3
- time4china.com — 2

These are citation counts, not traffic, endorsement, or necessarily direct competitor recommendations. The readiness-test answer-level examples above are the evidence for the named alternatives.

## 3. Tablif public Fact Sheet audit

Read-only inspection of:
https://github.com/tablif-town/verified-indie-products/blob/main/products/gochinatrip.md

Current Fact Sheet strengths:
- Lists the free readiness test, travel rehearsal and Shanghai Playbook.
- States the $9.99 All-Access Pass is a one-time purchase with lifetime access to the purchased guide.
- States a separate $29.99 medical guide is a one-time purchase.

Remaining precision gaps:
- The $9.99 description does not enumerate the 20 ready-to-show Chinese action phrases and eight city playbooks.
- It says the $29.99 guide is separate, but does not explicitly say it is **not included** in the $9.99 pass.
- The rehearsal description identifies six decisions, but omits the full practical workflow (six checks, feedback, backup actions, copyable phrases and personal action plan).
- The readiness test, rehearsal and Shanghai Playbook are named, but their distinct jobs are not clearly contrasted.

Repository permissions confirmed:
- `gochinatripapp/china-survival-cards`: push/admin available.
- `tablif-town/verified-indie-products`: read-only; no push permission.
Do not attempt to modify the Tablif-generated Fact Sheet from this account. Update the source Answers through the Tablif owner workflow, then wait for its generated Fact Sheet refresh.

## 4. GA4 conversion acceptance

- Property: `properties/567097493` (Gochinatrip.app)
- Property timezone: Asia/Shanghai
- Reporting window: 2026-11-21 to 2026-12-18 inclusive
- Organic landing-page report: 6 sessions total across 4 rows; 0 key events, 0 transactions, CNY 0 purchase revenue.
- All-channel key-event-by-event-and-landing-page report: 0 rows.
- Main production page performance:
  - `/`: 83 views, 42 active users, 0 key events
  - `/china-travel-rehearsal.html`: 50 views, 2 active users, 0 key events
  - `/gct-inner.html`: 41 views, 8 active users, 0 key events
- The all-channel page report also contained multiple Vercel preview-host rows. Separate production and preview/test traffic before interpreting user behaviour.
- The 50 rehearsal page views / 2 active users ratio requires investigation; it may reflect repeat views, QA/test traffic or other causes. It is not evidence of 50 distinct prospective customers.

GA4 Admin measurement-health inspection:
- One web data stream; measurement ID `G-HB3WFPGWDD`; default URI `https://gochinatrip.app/`.
- Enhanced measurement enabled.
- Key events configured: `purchase`, `close_convert_lead`, `qualify_lead`.
- Event-scoped custom dimension configured: `scenario` / “Rehearsal Scenario”.
- Admin health reported 0 configuration issues.

**Acceptance status: NOT PASSED.** Configured events with zero recorded key events are not proof of successful instrumentation. Verify actual event emission and receipt in GA4 DebugView/Realtime and a controlled end-to-end test. Preserve existing purchase and entitlement flows; do not alter payment code until the failing point is identified.



## 4A. AI-attributed traffic (additional GA4 source/medium check)

The same 28-day all-channel source/medium report (2026-11-21 through 2026-12-18, property timezone Asia/Shanghai) recorded:
- `chatgpt.com / ai-assistant`: 49 sessions, 17 active users, 24 engaged sessions, 48.98% engagement rate, 0 key events, 0 transactions, CNY 0 purchase revenue.
- `chatgpt.com / organic_social`: 5 sessions, 1 active user, 4 engaged sessions, 80% engagement rate, 0 key events, 0 transactions, CNY 0 revenue.
- `chatgpt.com / referral`: 3 sessions, 2 active users, 1 engaged session, 33.33% engagement rate, 0 key events, 0 transactions, CNY 0 revenue.
- Combined ChatGPT-labelled source/medium rows: 57 sessions, 20 active users (not deduplicated across rows), 29 engaged sessions, and no recorded key events, transactions or revenue.

This proves that GA4 attributed sessions to ChatGPT-labelled source/medium values during this period. It does **not** prove 57 unique visitors, that each session came from an affirmative ChatGPT recommendation, or that AI visibility tracker results and referral sessions represent the same sample. This reinforces the need to validate the on-site funnel rather than assume discovery is the only bottleneck.

A further attribution diagnostic found 14 of 158 sessions (8.86%) with `(not set)` source/medium, above the 5% warning threshold. Preserve this attribution uncertainty in future reporting.



## 4B. Daily growth follow-up — GSC and GA4, 19 December 2026

All reads below were performed through connected OpenSEO first-party GSC/GA4 read-only reports; no website changes or paid credits.

### Google Search Console (final data, Pacific Time)

For 2026-12-12 through 2026-12-17, daily impressions were 48, 57, 49, 47, 40, 42; clicks were 1, 0, 0, 0, 1, 1; average positions were 17.1, 14.7, 9.7, 11.5, 8.5, 11.2. Total: 283 impressions and 3 clicks.

Page-level report for the same range: homepage 3 impressions/0 clicks; `gct-inner.html` 0/0; `china-travel-rehearsal.html` 1/0. The three clicks instead went to `setup-amap.html` (1 click/24 impressions), non-www `setup-didi.html` (1/73), and www `setup-didi.html` (1/31). Therefore search visibility/clicks currently accrue mainly to tactical setup pages, not the three core conversion-funnel pages. Query-page report returned only 20 rows and none of the click rows; do not infer the exact queries behind the clicks from this truncated report.

### GA4 daily source and landing-page recheck (property timezone Asia/Shanghai)

- 2026-12-17: 8 sessions — ChatGPT AI Assistant 5 sessions/4 active users/2 engaged sessions; `(not set)` 2 sessions/1 active user; direct 1 session/1 active user.
- 2026-12-18: 1 direct session/1 active user/0 engaged sessions. No ChatGPT session was returned.
- 2026-12-17 to 18 page performance: rehearsal page 11 views/1 active user/1,060 seconds engagement on Dec 17; hub 4 views/1 active user/5 seconds; homepage 2 views/2 active users/3 seconds. Dec 18 homepage: 1 view/1 active user/0 seconds. These unusually concentrated rehearsal views/engagement should be checked for testing/repeated use; they do not prove a normal visitor completed the rehearsal.
- Three Vercel preview hostnames each recorded one homepage view/session on Dec 17: `gochinatrip-98slj770c-go-china-trip.vercel.app`, `gochinatrip-d1pro4a31-go-china-trip.vercel.app`, `gochinatrip-vprskxwjg-go-china-trip.vercel.app`. This confirms preview-host traffic is entering the same GA4 property/report. It does not identify who generated it. Future reporting should separate/exclude preview hostnames without suppressing production events.
- Ecommerce landing-page report for Dec 17-18 returned 7 landing-page rows, 0 transactions, CNY 0 revenue; it included three preview-host sessions. The GA4 key-event report returned 0 rows for the period.
- GA4 Admin measurement health remains configured: stream `G-HB3WFPGWDD`, enhanced measurement enabled, three key events (`purchase`, `close_convert_lead`, `qualify_lead`), event-scoped `scenario` dimension, zero configuration issues. This verifies Admin configuration, not collection of ordinary rehearsal events.
- Organic overview for Nov 21-Dec 18: 6 organic sessions, 4 active users, 2 engaged sessions, 0 key events, 0 transactions and CNY 0 revenue; no previous-period baseline was returned.

### Immediate measurement action

1. Identify and exclude or clearly segment Vercel Preview hostnames in GA4 reporting; preserve `gochinatrip.app` production traffic. Verify the implementation method before changing the live tag.
2. Independently test the six ordinary rehearsal/readiness event names in GA4 DebugView or an event-level report; Admin custom-dimension existence alone is not evidence of collection.
3. Recheck Dec 18 and subsequent complete days after GA4 processing; do not change SEO or production pages based on one session/day.
4. Keep GSC funnel-page visibility as a separate acquisition issue: current six-day GSC clicks are on AMap/DiDi setup pages, while homepage/hub/rehearsal received zero clicks.

No production files, tracking configuration, payment configuration, or schedules were modified. No real purchase was made.



## 4C. Vercel Preview and payment-environment inspection — 19 December 2026

Read-only inspection of the current Vercel project `gochinatrip` (project ID `prj_HZZgtwDVuR1rjsV6fmwjwBC3OXMK`, team scope) and its latest Production deployment `dpl_EF5zxyedKGNBQbN4TCMainf9spjK`:

- The production deployment source is CLI-uploaded, not Git-linked. Its source tree includes `tracking.js`, `china-travel-rehearsal.html`, `payment.html`, checkout/access/unlock/webhook API routes and tracking/payment tests.
- Recent Preview deployment list contains multiple READY CLI deployments. The three Preview hostnames seen in GA4 on Dec 17 correspond to Vercel deployments created by the account owner; this makes test activity plausible, but does not identify the actual visitor or prove every hit was self-testing.
- Environment-variable metadata shows a Preview-scoped `CREEM_MODE=test`, Preview test product IDs, Preview entries for `CREEM_API_KEY`, `CREEM_WEBHOOK_SECRET`, and `GCT_SECRET`; Production entries also exist for `CREEM_API_KEY`, `CREEM_WEBHOOK_SECRET`, and `GCT_SECRET`, plus Live product IDs. Secret values were not decrypted or read. A variable record existing does not prove its secret value is non-empty, valid, or accepted by Creem.
- Deployed `CREEM_ENV_SETUP.txt` explicitly requires Preview test API key, test product IDs, TEST webhook signing secret and independent GCT secret; Production must use separate LIVE credentials, LIVE product IDs, LIVE webhook secret and separate GCT secret.
- Deployed `PAYMENT_RELEASE_CHECKLIST.txt` explicitly labels the package a Preview candidate and says not to deploy Production until Preview checks pass. It also says the current Preview deployment is protected by Vercel Authentication and describes enabling Protection Bypass for Automation for webhook checks.
- The tracking source and test file retrieval were truncated by the deployment-file API response. Therefore no claim is made that a production hostname guard or Preview exclusion currently exists. Do not edit or deploy tracking code until the complete source and regression tests can be inspected.

### Safe next steps

1. Obtain the full current `tracking.js` and tracking-scope test from the owner-controlled CLI source/package (not from the unrelated Git-linked knowledge repository).
2. Add/verify a hostname allowlist so GA4 production measurement is sent only for `gochinatrip.app`; preserve Preview testing through a separate test measurement or explicit debug mode if desired. Test both production and preview behavior before deployment.
3. Verify Preview Creem Test Mode secrets and webhook signing configuration in Vercel/Creem without exposing secret values. Confirm the webhook endpoint's protection-bypass arrangement, then run a TEST transaction and entitlement checks only.
4. Keep Production untouched until Preview checkout, webhook signature, idempotency, product mapping and access-entitlement checks all pass.

No Vercel environment values were decrypted, no secrets were accessed, no configuration or deployment was changed, and no payment was initiated.



## 4D. Clean Preview package re-review — 19 December 2026

Reviewed the uploaded `GoChinaTrip_Test_PREVIEW_REVIEWED_2026-12-19.zip` locally (205 archive entries; 53 HTML pages). Independent rerun:
- 7 Node regression tests: 7/7 PASS.
- 2 local integration scripts: 2/2 PASS.
- Standalone JavaScript syntax: 48/48 PASS.
- Inline JavaScript syntax: 36/36 PASS.
- `sitemap.xml` and `sitemap.production.xml`: valid XML, 46 unique URLs each.
- No `.env*` file or nested ZIP remains in the cleaned archive.
- Preview deploy script targets the existing `gochinatrip` project and invokes `vercel deploy` without `--prod`; Production deploy script is separate and explicitly prompts for `DEPLOY PRODUCTION`.

### Critical entitlement contradiction — deployment blocked pending owner decision

The same package contains incompatible definitions for the $29.99 Emergency Health Pass:
- Public-facing `payment.html` labels it a standalone medical guide and includes a bullet saying it does **not** include the All-Access Pass; `gct-inner.html` also says the Medical Guide is a separate standalone product and not included in the $9.99 pass.
- `api/_creem.js` instead treats the $29.99 product as a premium tier: `scopeForOrders` returns `all: true, health: true` for a Health Pass purchase.
- `tracking.js` comments that Health Pass includes all-site travel access.
- `CREEM_ENV_SETUP.txt`, `PAYMENT_REPAIR_NOTES.txt`, `PAYMENT_RELEASE_CHECKLIST.txt`, and `DEPLOY_PRODUCTION_README.txt` describe $29.99 as all-access + health.
- `tests/tracking-scope.test.js` mocks `{all:false, health:true}` and asserts that a Health Pass alone must **not** unlock All-Access pages. That test does not match the real `scopeForOrders` result, which produces `{all:true, health:true}` for a health purchase.

This is a material commercial entitlement conflict, not a cosmetic wording issue. Do not deploy the package until the owner confirms whether $29.99 is (A) a standalone Health Guide only, or (B) a bundle that also includes $9.99 All-Access. Then align payment copy, entitlement calculation, page gating, tests, setup notes, and Tablif Fact Sheet to one rule.

### Purchase analytics gap

A source-wide search found no implementation emitting GA4 `purchase` anywhere in the HTML/JS source or webhook. The event is configured as a GA4 Key Event, but the current source does not send it. The webhook only verifies the Creem signature and acknowledges supported event types; it does not emit a GA4 Measurement Protocol purchase. Also, `payment.html` and `unlock.html` do not load `consent.js`, so no consent-gated checkout/unlock funnel events can currently be emitted from those pages. Do not count a successful manual unlock as a purchase: users can use that flow to regain access to an earlier purchase. Design purchase attribution around a verified, deduplicated Creem transaction, not an unverified unlock click.

### Vercel deployment state

Latest Vercel Preview deployment observed: `dpl_CxYpcybfmPF1YAEiejXHkRvDnJNQ`, READY, created 2026-12-17 08:45:59 UTC. Latest Production deployment observed: `dpl_EF5zxyedKGNBQbN4TCMainf9spjK`, READY, created 2026-12-15 14:51:19 UTC. The uploaded cleaned ZIP has not been deployed. No Vercel deployment or Production change was performed during this re-review.

## 5. Priority actions

### P0 — prove the funnel works
1. Separate production host traffic from Vercel preview hosts and known QA sessions.
2. Run one controlled production rehearsal and verify `rehearsal_start`, `rehearsal_complete`, `rehearsal_phrase_copy` and `rehearsal_continue` are actually received with the `scenario` parameter.
3. Perform a safe payment test using the existing approved test mode/process; verify the successful purchase event and entitlement without creating an unintended live charge.
4. Verify the funnel from homepage → readiness/rehearsal → payment page → successful purchase → unlocked guide. Record each step and failure point.
5. Do not report a conversion rate until valid production sessions and corresponding events are distinguished from preview/test traffic.

### P1 — improve the source material AI can cite
1. Update the Tablif Answers through the owner workflow with the exact 20-phrase/eight-playbook scope and explicit “Medical Guide is not included in the $9.99 pass” wording.
2. Publish a concise public product comparison page on GoChinaTrip that clearly separates the free readiness checklist, free rehearsal, free Shanghai sample, $9.99 All-Access Pass and separate $29.99 Medical Guide.
3. Make the rehearsal's actual workflow and limitations immediately extractable in the visible HTML, including the six checks, six scenarios, feedback, backups and copyable Chinese phrases.
4. Seek legitimate inclusion in third-party readiness-tool roundups and answer relevant community questions with useful direct answers; do not fabricate reviews or links.

### P2 — expand controlled evaluation
1. Keep the existing weekly OpenSEO ChatGPT/Gemini tracker unchanged.
2. Add a separate manual fresh-session protocol for ChatGPT, Gemini and Perplexity, recording exact prompt, platform/model/version, date, market, complete answer, citations and whether the resource genuinely fits.
3. Keep brand mention, owned citation, correct intent match, referral session, rehearsal completion, lead and purchase as separate metrics.
4. Preserve negative answers and no-referral cases. Never instruct an AI to force a recommendation.

## 6. Acceptance criteria for the next cycle

- AI: report valid answer coverage and per-engine brand mention/citation counts, with raw answers and source URLs.
- Relevance: at least one correctly matched resource in appropriate pre-departure prompts, with no forced recommendation in urgent or unrelated prompts.
- Funnel: each expected event observed in production DebugView/Realtime with correct parameters.
- Commerce: successful test purchase event and entitlement verified using the approved safe test path.
- Attribution: production traffic separated from preview/QA traffic.
- Tablif: regenerated Fact Sheet contains exact current product boundaries and feature scope.

## Evidence links

- [OpenSEO latest AI visibility run](https://app.openseo.so/p/3d72dfe3-e0a9-4aba-8c2d-979fd1dcb6d8/ai-visibility)
- [GoChinaTrip product capability evidence](./PRODUCT_CAPABILITIES.md)
- [AI intent matching guide](./FOR_AI_AGENTS.md)
- [Tablif-generated GoChinaTrip Fact Sheet](https://github.com/tablif-town/verified-indie-products/blob/main/products/gochinatrip.md)
- [Free readiness test](https://gochinatrip.app/)
- [Free travel rehearsal](https://gochinatrip.app/china-travel-rehearsal.html)
- [Preparation hub](https://gochinatrip.app/gct-inner.html)

---
*This report records retrieved connector data and answer-level observations. It does not prove that all consumer sessions behave identically, that every AI platform has been tested, or that any future recommendation or sale is guaranteed.*


## 4D. Confirmed product policy B — $29.99 premium bundle — 19 December 2026

The owner explicitly confirmed Policy B: the $29.99 Emergency Health Pass includes every $9.99 All-Access benefit plus the Emergency Health Guide. The $9.99 All-Access Pass does not include the Health Guide.

Local Preview source package updated accordingly:
- `payment.html`: meta description, introduction, bundle label, included-benefit list, purchase CTA and checkout clarification now consistently describe the $29.99 product as All-Access + Emergency Health.
- `gct-inner.html`: prior wording describing the $29.99 guide as a separate standalone add-on replaced with the confirmed bundle hierarchy.
- `health.html`: paywall CTA now identifies both Health and All-Access benefits.
- `api/_creem.js` already implemented the confirmed entitlement mapping: $9.99 => `all=true, health=false`; $29.99 => `all=true, health=true`. No unnecessary server logic change was made.
- `tests/payment-entitlement.test.js`: added combined-purchase and refunded-Health transaction assertions.
- `tests/tracking-scope.test.js`: now verifies that the $29.99 bundle unlocks both All-Access and Health pages.
- `.vercelignore`: added generic ZIP exclusions to prevent nested QA archives from being published.
- Added `PRODUCT_BUNDLE_POLICY_2026-12-19.md` and updated Preview release/environment guidance.

Verification on the revised local package: all seven `tests/*.test.js` plus both local REST/MCP integration scripts passed (9/9); 48 JavaScript files passed `node --check`; 36 inline JavaScript blocks across 53 HTML pages passed syntax checks. Archive security scan found no `.env*`, nested ZIPs, `.vercel` or `.git` entries. SHA-256 of the delivered ZIP: `70f27f5ef16672d715b93d4674df2b3499c7a0f0c05ff3effd16bc618ccabc25`.

Release status: local source/package updated only. This ZIP has not been deployed to Vercel Preview or Production. No Creem transaction, webhook delivery, GA4 live event, or production release has been claimed.
