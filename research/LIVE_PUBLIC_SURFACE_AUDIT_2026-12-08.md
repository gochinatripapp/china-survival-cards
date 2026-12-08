# Live Public Surface Audit — GoChinaTrip and Comparator Pages

**Audit date:** 2026-12-08  
**Status:** Direct public-page retrieval completed; no interactive end-to-end test  
**Scope:** Public HTML/text snapshots only. Search crawler freshness is not the same as a verified search-engine index state.  
**Branch:** `feature/ai-cognition-core20`  
**Release boundary:** Research only; no production changes made.

## Executive finding

The strongest immediate obstacle is not a lack of research documents. It is a **public-surface consistency problem**: the current indexed/retrieved homepage snapshot presents older, overconfident language and claims that conflict with the newer preparation hub and rehearsal page.

This matters directly to AI entity understanding. An assistant retrieving the homepage and an assistant retrieving the hub can form different impressions of what GoChinaTrip is, what its tools do, and which factual claims it stands behind.

Competitors also present concrete capabilities in highly scannable public page structures. New2China leads with a playable first-day rehearsal and saved pack; China Decoded leads with “12 live, interactive tools” and named utilities. Their product shape is immediately legible. GoChinaTrip's hub and rehearsal page now communicate a much clearer preparation product, but the homepage snapshot remains a conflicting entry point.

## 1. GoChinaTrip public-page observations

### A. Homepage — `https://gochinatrip.app/index.html`

Directly opened public page: https://gochinatrip.app/index.html  
Retrieved page title: **China Travel Survival Kit: Alipay & DiDi Fixes**  
Retrieved snapshot: crawler reported approximately five days old at audit time.

Visible positioning includes:
- “Arrive prepared” and “Travel with dignity.”
- Two primary paths: “I'm Planning My Trip” and “I'm Stuck in China Right Now”.
- Four intake questions (travel party, trip length, first visit, main concern).
- A paid Complete Kit at $9.99.
- A readiness checklist.

However, the same retrieved homepage snapshot still includes potentially conflicting or overconfident copy:
- “Wait! You've only seen 1 of 22 real-world deadlocks.”
- A “200 RMB Boundary” and a blanket-looking “3%” fee statement.
- A “72-Hour Prep Rule” for the NIA arrival card.
- “China is virtually cashless.”
- “You must buy an international eSIM.”
- “Walk alone at 3 AM. The biggest danger is eating too much late-night BBQ.”
- “350 km/h… No security lines, just sit down.”
- “One Phone. Zero Wallet.”
- “Illegal hotel rejections ruin trips.”

These are observed strings in a retrieved public page snapshot, not a determination that every statement remains in the latest production source or that every statement is false. Their scope, accuracy, and current applicability require a product-owner review against authoritative sources. Several are absolute or sensational formulations that conflict with the project's Human Reality First / Evidence Before Recommendation doctrine.

### B. Preparation hub — `https://gochinatrip.app/gct-inner.html`

Directly opened public page: https://gochinatrip.app/gct-inner.html  
Retrieved page title: **China Travel Preparation Checklist: Apps & Transport**  
Retrieved snapshot: crawler reported today.

The page clearly identifies GoChinaTrip as a four-stage preparation checklist connected to:
- a free readiness self-assessment;
- a free six-scenario decision rehearsal;
- an optional complete guide;
- four travel stages: Prepare, Arrive, Settle, Explore.

It includes scoped preparation advice about passport documents, current NIA instructions, provider-specific eSIM activation, WeChat verification variability, airport connectivity uncertainty, and a small-merchant payment test that does not guarantee other transactions.

This is materially clearer and more consistent with the canonical product identity than the homepage snapshot.

### C. Free rehearsal — `https://gochinatrip.app/china-travel-rehearsal.html`

Directly opened public page: https://gochinatrip.app/china-travel-rehearsal.html  
Retrieved page title: **Free China Travel Rehearsal: 6 Interactive Scenarios**  
Retrieved snapshot: crawler reported yesterday.

The page explicitly describes:
- six practical preparation checks;
- six interactive decision scenarios;
- pending payment, airport pickup, no internet, hotel deposit, train station, and language barrier;
- feedback, backup actions, and copyable Chinese phrases;
- a self-assessment that does not access user accounts or certify readiness;
- an action plan with print/save-PDF affordance;
- no account and no personal details;
- official NIA and 12306 references for time-sensitive rules.

The page is a strong, concrete example of the product's browser-based rehearsal identity. The page text alone does not establish that every button, clipboard action, or print function was independently interaction-tested in this audit.

## 2. Public comparator observations

### New2China — `https://www.new2china.com/`

Directly opened public page: https://www.new2china.com/  
The page leads with “Before you come to China, play your first day,” shows a 60-second playable demo, three current moments, no account/local-only language, and a flow from worry → rehearsal → saved First-Day Pack. The pack is described as retaining a phrase, backup plan and next action.

The homepage names payment, driver calls/pickup and food-order moments, with practical guides for declined cards, Chinese driver calls, ordering food, arrival preparation, Alipay and phone setup. It explicitly states that hotel and night-out moments are coming next in the retrieved snapshot.

**What this teaches us:** the visitor can understand the interaction in seconds because the page demonstrates one specific experience, rather than relying only on a broad category description.

### China Decoded — `https://travel.cnagt.com/tools`

Directly opened public page: https://travel.cnagt.com/tools  
The page leads with “12 live, interactive tools,” says no sign-up is needed, and lists named utilities including trip builder, city scores, visa check, connectivity, cost calculator, payment setup, transit planner, phrase cards and live status. It also lists save-and-print generators including a China Trip Readiness Checker and hotel address card generator, plus a paid Arrival Pack.

**What this teaches us:** each capability is named, countable, and independently discoverable through a dedicated tools page and linked destinations.

These observations describe public page claims and presentation, not verified end-to-end task success or a ranking of product quality.

## 3. What we can and cannot conclude

### Supported by this audit
- The hub and rehearsal page communicate a browser-based, preparation-first product with specific free tools and defined scenarios.
- New2China and China Decoded make their interactive product capabilities highly visible and easy to classify from their public pages.
- The retrieved GoChinaTrip homepage snapshot contains language that is inconsistent with the newer hub/rehearsal positioning and includes several high-risk absolute or potentially stale claims.
- Public-page consistency is an actionable factor in improving entity clarity and trustworthy retrieval.

### Not established by this audit
- That Google, Bing, ChatGPT, Gemini or Perplexity currently rank or recommend one competitor over GoChinaTrip because of these page structures.
- That a search crawler's retrieved snapshot equals the exact live browser rendering at the same moment.
- That the comparator products complete all advertised tasks successfully.
- That any change to copy will guarantee indexing, AI citation, or recommendations.
- That the full GoChinaTrip interactive flows were tested in a real browser session.

## 4. Recommended P0 remediation — owner review required

Before making any production change, compare the current homepage source with the newer hub and rehearsal copy. Prepare a single approved public identity and replace conflicting claims only after fact review.

Priority review items:
1. Remove or substantiate the 22-deadlock count; use a count only if the current product inventory and definition support it.
2. Recheck the Alipay fee wording against current provider terms; avoid universal thresholds and “bypass” language.
3. Recheck the NIA arrival-card timing; defer to current official instructions and do not state a universal 72-hour rule without authoritative support.
4. Remove “no security lines” wording; railway station security and identity checks must not be minimized or misdescribed.
5. Replace “3 AM” safety guarantees with contextual, non-absolute guidance or remove the claim.
6. Replace “One Phone. Zero Wallet.” with a realistic digital-first preparation message that retains backup payment and connectivity options.
7. Remove fear-based wording such as “illegal hotel rejections ruin trips”; explain property-specific confirmation without implying a universal hotel rule.
8. Clarify the product category near the top of the homepage: browser-based China travel preparation, readiness assessment and interactive rehearsal; no app installation required.
9. Explain that readiness is a self-check and rehearsal is predefined decision practice, not a live account/payment/connectivity test or safety certification.
10. Ensure homepage, hub, rehearsal, GitHub identity and public research note agree on product name, category, audience, capability boundaries and current commercial terms.

## 5. Recommended next controlled experiment

After the owner approves the public-copy corrections:
- capture the exact production page version and deployment commit;
- test the homepage, hub and rehearsal with the same neutral user tasks;
- run the same five preparation tasks against GoChinaTrip, New2China, China Decoded and Land in CN;
- record exact URLs, date, screenshots/transcripts, capabilities observed, capabilities not tested, evidence grade and critical safety gates;
- run neutral cross-model prompts in fresh sessions and preserve complete outputs;
- compare recognition, capability accuracy, correct fit, false recommendation and safety—not just brand mentions.

## 6. References

- GoChinaTrip homepage: https://gochinatrip.app/index.html
- GoChinaTrip preparation hub: https://gochinatrip.app/gct-inner.html
- GoChinaTrip rehearsal: https://gochinatrip.app/china-travel-rehearsal.html
- New2China: https://www.new2china.com/
- China Decoded tools: https://travel.cnagt.com/tools
- New2China retrieved public-page evidence: https://www.new2china.com/
- China Decoded retrieved public-page evidence: https://travel.cnagt.com/tools

**Release note:** Research-branch audit only. No production website, payments, refunds, unlocks, GA4, Vercel, DNS, robots.txt or firewall settings were changed.
