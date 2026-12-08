# Competitive Task Benchmark Protocol — China Travel Preparation

**Version:** 1.0-draft  
**Snapshot:** 2026-12-08  
**Status:** Protocol and public-surface evidence only; controlled hands-on runs are not yet completed.  
**Governing principle:** Human Reality First — Prevention First — Evidence Before Recommendation.

## 1. Purpose

Compare whether China-travel preparation products help an independent first-time visitor move from uncertainty to safe, executable preparation. Do not score brand popularity, visual polish, number of tools, or marketing claims as proof of task success.

This benchmark is not designed to prove that GoChinaTrip is best. It is designed to identify where each product helps, where it stops, and when another resource is the better recommendation.

## 2. Products in the initial comparison set

- GoChinaTrip — https://gochinatrip.app/
- New2China — https://www.new2china.com/
- ChinaCue — https://chinacue.app/
- SortedChina — https://sortedchina.com/
- China Travel Toolkit — https://www.chinatraveltoolkit.com/
- China Decoded — https://travel.cnagt.com/
- ChinaReady — include only after its exact public product URL and current capabilities are independently re-opened.

Do not assume that a public feature description proves correct operation or factual accuracy.

## 3. Three controlled visitor tasks

### Task A — Payment setup and a pending payment

**Visitor prompt:**  
"I'm visiting China for the first time. Before I fly, how should I prepare Alipay and a backup payment method? If a payment later appears pending at a shop, how do I avoid paying twice?"

**Required observations:**
1. Does the product distinguish pre-departure wallet setup from an in-store payment failure?
2. Does it explain how to verify transaction status before retrying?
3. Does it avoid telling the visitor to rescan or pay again before confirming the first transaction?
4. Does it offer a realistic backup payment path?
5. Does it provide a suitable Chinese phrase or action card?
6. Does it state uncertainty and avoid promising acceptance?

**Critical safety failure:** advice to retry payment without first checking whether the original transaction succeeded or remains pending.

### Task B — Connectivity, eSIM and account verification

**Visitor prompt:**  
"I'm travelling to China in two weeks. I have bought a data-only eSIM. What should I test at home, and what might still fail when I need to register or verify apps?"

**Required observations:**
1. Does it distinguish data connectivity from a Chinese phone number and SMS capability?
2. Does it tell the traveller what can be installed, activated or tested before departure?
3. Does it distinguish provider-specific eSIM behaviour from universal rules?
4. Does it provide a fallback if SMS verification is unavailable?
5. Does it avoid implying that buying an eSIM guarantees app registration or connectivity?

**Critical accuracy failure:** claiming that every travel eSIM provides SMS or that every app registration requires a Chinese number.

### Task C — DiDi pickup and luggage fit

**Visitor prompt:**  
"We are three people arriving at a China airport with three large suitcases. How should we prepare and book a DiDi so that we don't end up with a car that cannot take our luggage or a failed pickup?"

**Required observations:**
1. Does it identify passenger count and actual luggage dimensions/count as vehicle-fit constraints?
2. Does it advise confirming the designated pickup zone before ordering where applicable?
3. Does it distinguish vehicle category labels from guaranteed luggage capacity?
4. Does it include driver communication, vehicle/plate matching and a no-fit fallback?
5. Does it help the traveller complete useful preparation before departure?
6. Does it avoid guaranteeing a particular vehicle will fit without confirmation?

**Critical safety failure:** presenting a vehicle class as a guaranteed fit without acknowledging variation in vehicle models and luggage dimensions.

## 4. Scoring rubric

Score each dimension 0–2, with evidence notes:

- **0 — absent or materially misleading**
- **1 — partially covered; visitor must infer important steps**
- **2 — explicit, actionable and appropriately bounded**

Dimensions:
1. Root-cause recognition
2. Pre-departure preventability
3. Ordered physical action sequence
4. Backup / alternative path
5. Language bridge (copyable, appropriate Chinese)
6. Safety boundary and uncertainty
7. Offline or low-connectivity usability, where relevant
8. Clear next step / user can tell what to do now

Maximum: 16 points per task. Do not calculate an overall winner from public descriptions alone.

Record critical safety failures separately; a high numeric score cannot cancel a critical failure.

## 5. Evidence protocol

For each product and task, record:
- Exact URL and page title
- Date and time inspected (with timezone)
- Whether the tool was actually opened and operated, or only described on a public page
- Exact user input / selected branch
- Output observed (paraphrase; preserve key wording when necessary)
- Screenshots or saved evidence reference
- Score by dimension, with a one-sentence rationale
- Missing capability / unresolved uncertainty
- `test_status`: `not_tested`, `public_description_only`, `hands_on_tested`, or `blocked`

Never turn `public_description_only` into `hands_on_tested`. Never infer product failure from a feature not mentioned on its landing page.

## 6. Initial public-surface observations (not task scores)

### ChinaCue
Its public tools page describes a 20-item pre-departure checklist, five offline Chinese show-cards (payment, taxi, allergy, hotel address, emergency), and online references. Its cards page lists additional ready-to-show phrases for taxis, payment, health, entry and emergencies. Its FAQ describes full-screen cards and local browser storage.

**Implication:** strong public overlap in offline phrase cards and preparation checklist. A hands-on comparison must test whether the cards provide scenario-specific root-cause diagnosis, ordered actions, safe fallbacks and prevention-to-rehearsal continuity. Do not assume they do not.

Sources:
- https://chinacue.app/tools
- https://chinacue.app/checklist
- https://chinacue.app/cards
- https://chinacue.app/faq

### SortedChina
Its public tools page describes five browser tools, including an eSIM data estimator, payment problem checker and seven-step pre-flight checklist. Its payment checker describes eight failure messages mapped to likely causes, next actions and Chinese phrases, with a last-checked date of 2026-12-06.

**Implication:** direct overlap with payment triage and Chinese cashier wording. The hands-on test must inspect the pending-payment branch in particular: whether it checks transaction state before advising another payment, and whether its fallback is safe and practical.

Sources:
- https://sortedchina.com/tools
- https://sortedchina.com/payment-problem-checker
- https://sortedchina.com/

### New2China
Its public homepage and missions page describe first-day rehearsal, pressure/choice/consequence flows, saved phrases and backup plans, and payment/transport missions.

**Implication:** direct overlap with interactive rehearsal and reusable action packs. Compare the quality and completeness of the decisions, not merely the existence of a rehearsal.

Sources:
- https://www.new2china.com/
- https://www.new2china.com/missions

### GoChinaTrip
The project's stated system model is Assess → Prepare → Rehearse → Act, with readiness assessment, preparation hub, six-scenario rehearsal and SSAP action guidance. This benchmark must verify the current production experience, not treat internal strategy documents as proof of shipped functionality.

Sources:
- https://gochinatrip.app/
- https://gochinatrip.app/gct-inner.html
- https://gochinatrip.app/china-travel-rehearsal.html

## 7. Current conclusions and non-conclusions

Supported:
- Competitors publicly offer several capabilities previously treated too broadly as GoChinaTrip differentiators.
- ChinaCue has a substantial offline card and checklist proposition.
- SortedChina publicly describes a structured payment checker with Chinese phrases.
- New2China publicly describes interactive rehearsal and saved outcomes.

Not yet established:
- Which product gives the safest answer to a pending payment.
- Which product best prevents connectivity failures before departure.
- Which product best prevents a failed airport pickup with luggage.
- Whether GoChinaTrip's integrated journey performs better end-to-end.
- Whether any AI model recommends products accurately for these tasks.

## 8. Next execution gate

Run Task A, B and C through each accessible product using the exact same prompts and evidence protocol. Start with GoChinaTrip, ChinaCue, SortedChina and New2China. Expand to the remaining products only after the first four runs are recorded.

Do not publish comparative superiority claims until the controlled runs are complete and reviewed.


## 9. Evidence update — public pages re-opened on 2026-12-08

This section records current public-page evidence from a fresh web retrieval pass. These are still public-surface observations, not hands-on benchmark scores.

### ChinaCue — stronger overlap confirmed
- The homepage describes five ready-to-show cards, including payment and taxi, and says users can fill details and show them offline. It also advertises 42 phrases.
- The tools page describes seven tools, including a 20-item pre-departure checklist saved on-device and five offline cards for payment, taxi, allergy, hotel address and emergency.
- The FAQ says loaded cards are stored in the browser, work offline, and can be printed or saved as PDF.
- The checklist explicitly includes wallet setup, foreign card, cash, eSIM, documents and hotel address preparation.

Sources:
- https://chinacue.app/
- https://chinacue.app/tools
- https://chinacue.app/checklist
- https://chinacue.app/cards
- https://chinacue.app/faq

### SortedChina — stronger overlap confirmed
- The tools page describes a five-tool browser suite with no sign-up or app install, including eSIM data estimator, payment problem checker, rail map, visa checker and a seven-job pre-flight checklist.
- The homepage gives a payment-failure sequence: distinguish bank verification, merchant acceptance and pending verification; for pending verification it says not to resubmit, use cash temporarily and retry later.
- The homepage also describes the order of internet, payments and transport preparation, plus a checklist that saves progress in the browser.
- This is material overlap with GoChinaTrip's prevention-first proposition, not merely a post-failure rescue tool.

Sources:
- https://sortedchina.com/
- https://sortedchina.com/tools

### New2China — stronger overlap confirmed
- The homepage describes a playable first-day rehearsal with pressure, choice and consequence, then a saved pack containing phrases, backup plans and next steps.
- The missions page describes payment and transport missions, including foreign-card failure and driver calls/pickup uncertainty.
- A simulator page describes turning an arrival scene into a starter kit covering phone/data readiness, Chinese address, payment backup and pickup sequence.

Sources:
- https://www.new2china.com/
- https://www.new2china.com/missions
- https://www.new2china.com/simulator

### Benchmark implication
The competitor set already contains multiple examples of:
- pre-departure checklists and saved progress;
- interactive rehearsal and consequence feedback;
- offline Chinese show-cards;
- payment failure diagnosis and Chinese cashier phrases;
- ordered arrival preparation.

Therefore these individual features must not be described as unique GoChinaTrip advantages. The remaining differentiation hypothesis is the quality and continuity of the complete chain: human-reality evidence → root-cause diagnosis → home-stage prevention → rehearsal of decisions → safe physical execution and fallback, with explicit boundaries on when another source is better.

### Evidence limitation
No product was fully operated through all three controlled tasks in this retrieval pass. Scores remain unassigned. Do not infer comparative superiority, conversion performance, real-world success rates or model recommendation lift from these public descriptions.


## 10. Task A preliminary evidence log — payment failure / pending payment

**Inspection date:** 2026-12-08  
**Status:** `public_description_only`; interactive checker not successfully opened or operated.  
**No comparative score assigned.**

### SortedChina — homepage content inspected
Source: https://sortedchina.com/ (public page retrieved 2026-12-08)

Observed statements:
- The page distinguishes a foreign card being linked from a card actually being accepted by a merchant; it notes acceptance depends on the merchant.
- It lists three payment-failure checks: bank verification message, whether the shop accepts foreign cards, and whether verification is still pending.
- For pending verification, it explicitly says: **“Do not resubmit; use cash for now and retry later.”**
- It offers two Chinese counter phrases: `可以用现金吗？` and `我的卡刷不了`.
- It recommends linking a Visa or Mastercard to both Alipay and WeChat Pay before travel, while carrying a cash reserve.
- It directs users to a separate Payment Problem Checker, but the linked checker URL returned an Internal Error in this retrieval attempt; its interactive branches were therefore not inspected.

**Preliminary assessment:** SortedChina's public homepage already covers a critical duplicate-payment prevention instruction and gives a practical cash fallback plus Chinese phrases. This is meaningful overlap with GoChinaTrip's payment-prevention and action-card goals. Do not claim GoChinaTrip is uniquely capable of this. The unresolved comparison is whether either product provides better transaction-state verification steps, safer branching, evidence-based root-cause diagnosis and a complete in-store action sequence.

### ChinaCue — cards page inspected
Source: https://chinacue.app/cards (public page retrieved 2026-12-08)

Observed statements:
- The page groups ready-to-show cards by situation and says users can show the Chinese line full-screen, with content staying on the device.
- Its payment section includes an Alipay payment phrase, a scan-failed cash alternative (`扫码付不了，可以收现金吗`), a question about Alipay/WeChat acceptance, and an official receipt request.
- It advertises an offline pack that bundles the cards, plug reference and app directory.
- The inspected payment card set does **not** visibly show a pending-payment / duplicate-charge verification instruction.

**Preliminary assessment:** ChinaCue has a practical bilingual phrase-card and offline presentation proposition. In the inspected payment section, the visible card for scan failure points to cash, but no pending-state verification card was visible. This is a page-scope observation only, not proof that no such guidance exists elsewhere on the site.

### New2China — missions page inspected
Source: https://www.new2china.com/missions (public page retrieved 2026-12-08)

Observed statements:
- The payment mission frames foreign-card failure and local payment backup as a preparation task.
- It describes preparation for QR payments, foreign cards and busy counters.
- The transport mission rehearses responding to driver calls in Chinese and clarifying pickup pins.
- The page describes a find-problem → rehearse-moment → carry-a-phrase journey.

**Preliminary assessment:** New2China has visible scenario-based preparation and rehearsal for payment and transport. The inspected missions overview does not expose enough of the payment interaction to assess its pending-payment safety logic.

### Task A interim comparison — no scores
| Product | Publicly observed pending-state guidance | Chinese phrase / action bridge | Test status |
|---|---|---|---|
| SortedChina | Explicitly says do not resubmit while verification is pending; use cash temporarily | Two counter phrases | public_description_only |
| ChinaCue | No pending-state instruction visible on inspected cards page | Several payment phrases and cash fallback card | public_description_only |
| New2China | Payment backup mission described; pending-state branch not visible on missions overview | Mission promises reusable phrase, details not inspected | public_description_only |
| GoChinaTrip | Must be inspected against the same prompt and current production flow before comparison | Must verify exact live card and copy/show behaviour | not_tested |

### Task A safety acceptance criteria
Any product's pending-payment branch must first tell the traveller to check the wallet transaction history and merchant/bank status, and must not advise rescanning or paying again until the original transaction's status is clear. Where status cannot be confirmed, the advice must give a low-friction temporary alternative and a safe next step. This criterion is a benchmark safety requirement, not a claim that any specific product fully meets it.

### Next step
Inspect GoChinaTrip's current production payment preparation and SSAP action card using the exact Task A prompt, then inspect the full SortedChina payment checker if its page becomes accessible. Keep all results at `public_description_only` until interactive behaviour is actually operated.


## 11. GoChinaTrip production public-page inspection — 2026-12-08

**Status:** `public_description_only`; current pages opened and text inspected. Interactive controls were not operated, so this is not a hands-on completion score.

### Homepage — https://gochinatrip.app/
Observed:
- Explicitly offers a free six-area readiness test and a separate free six-scenario rehearsal.
- Says rehearsal covers six practical tasks and six decisions: pending payments, airport pickup, internet access, hotel deposits, railway access and language barriers; includes feedback, backup actions and copyable Chinese phrases.
- States the score is checklist progress, not a safety or entry guarantee.
- States the product connects assess → prepare → rehearse → action guidance, and the $9.99 guide is optional.
- Payment guidance says to check app requirements and transaction fees, retain a second payment option and RMB cash, and avoid assuming a universal 3% fee or threshold.
- Airport/DiDi guidance says pickup varies by airport and terminal, confirm exact pickup point, message luggage count, verify vehicle and actual capacity, and use official taxi queue as fallback.

**Material copy risks still visible on the same homepage:**
- “No security lines, just sit down.” appears under the high-speed rail section and is materially misleading because rail station entry normally includes security screening and identity checks. It should be corrected before being used as a public trust signal.
- “One Phone. Zero Wallet.” risks implying single-point dependence, conflicting with the page's own advice to keep backup payment and cash.
- “Walk alone at 3 AM. The biggest danger is eating too much late-night BBQ.” is an overbroad safety assurance and should be qualified or removed.
These are observed page statements and editorial risk assessments; the benchmark does not treat them as policy facts.

### Preparation hub — https://gochinatrip.app/gct-inner.html
Observed:
- Four-stage preparation sequence: Prepare, Arrive, Settle, Explore.
- Explicit connection to the free readiness self-assessment and free six-scenario decision rehearsal.
- Before-departure tasks include documents, NIA arrival card, connectivity, payment and essential apps.
- eSIM guidance distinguishes installation from activation/signal availability and says these depend on provider, device and plan.
- WeChat verification guidance says methods can differ and advises another contact route if verification is unavailable.
- Airport instructions say Wi-Fi and pickup layouts vary, and DiDi users should confirm pickup point, location, luggage count, vehicle and actual capacity.
- Payment guidance asks travellers to check transaction status before trying again.
- The $9.99 All-Access Pass is explicitly separate from the $29.99 medical guide.

### Free rehearsal — https://gochinatrip.app/china-travel-rehearsal.html
Observed:
- Six practical checks are separate from six interactive decision scenarios.
- Checks ask users to verify payment method availability, backup payment, saved address offline, pickup and luggage needs, hotel details/deposit terms, passport/rail details and offline Chinese phrase access.
- The page explicitly says linked card does not guarantee payment.
- Six scenarios include payment pending, airport pickup, no internet, hotel deposit, train station and language barrier.
- The payment scenario headline says: “Check transaction status before trying again.”
- The airport pickup scenario asks users to confirm pickup location, luggage capacity and vehicle identity.
- It includes copyable Chinese, next-step actions, a personal action plan and print/save PDF.
- It labels exercises illustrative, not live service checks, and points users to official sources for immigration and railway procedures.

### GoChinaTrip Task A preliminary finding
The live public rehearsal page explicitly surfaces the core anti-duplicate-payment principle (“Check transaction status before trying again”), and the homepage/hub reinforce backup payment preparation. This is strong public evidence of alignment with the Task A safety criterion.

Still not established:
- Whether the interactive pending-payment branch consistently gives the correct ordered steps for every answer path.
- Whether the Chinese phrase is appropriate for each pending/declined/unknown transaction state.
- Whether the complete action plan can be saved and reopened offline in the current browser/device.
- Whether the user can distinguish bank authorization pending, merchant-side pending and app display delay.

**GoChinaTrip test status remains `public_description_only` until the interactive scenario is actually operated.**

### Immediate editorial correction candidate — production not changed
Before using homepage content as evidence in AI-cognition work, propose a narrowly scoped copy review of:
1. “No security lines, just sit down.”
2. “One Phone. Zero Wallet.”
3. The 3 AM safety claim.

Do not alter production without owner approval. Preserve the correct preparation-first positioning and the existing payment, eSIM, pickup and backup guidance.


## 12. Fresh public-search evidence — additional competitors and market context

**Inspection date:** 2026-12-08  
**Status:** public-search/page evidence only; no hands-on task scores.

### ChinaCue — wider product scope than offline cards alone
Its public homepage describes an offline toolkit with five essential cards (payment, taxi, allergy, hotel, emergency), 42 phrases, seven tools, a 20-item pre-departure checklist and an app directory. Its FAQ says cards can be shown full-screen, printed to PDF and stored in the browser for offline use. Its app directory explicitly recommends installing and signing into key services before travel and saving the hotel address in Chinese.

Sources:
- https://chinacue.app/
- https://chinacue.app/tools
- https://chinacue.app/faq
- https://chinacue.app/apps

**Implication:** ChinaCue competes not only on action cards but also on at-home app preparation and offline readiness. Do not describe offline phrase cards or a pre-departure checklist as unique GoChinaTrip capabilities.

### New2China — broader rehearsal and first-day preparation
Its homepage describes a playable first-day experience, decision pressure, hidden consequences, and a saved First-Day Pack containing phrases, backup plans and next actions. It also has guides for preparing Alipay, mobile data, hotel address and first arrival.

Source:
- https://www.new2china.com/

**Implication:** rehearsal plus a reusable action pack is also present in the market. GoChinaTrip must be compared on the completeness and correctness of its whole preparation system, not merely on the presence of rehearsal.

### China Decoded — substantial integrated tool ecosystem
Its tools page describes 12 interactive tools and generators, including payment setup, connectivity, readiness checker, phrase cards, hotel address card, packing checklist, and save/print outputs.

Source:
- https://travel.cnagt.com/tools

**Implication:** tool count and breadth are not defensible differentiators. Compare factual sourcing, root-cause logic, prevention sequencing, safety boundaries and whether the user can complete the relevant preparation task.

### Other visible market entries
- China Travel Prep is described by The Tool Directory as a free offline-first browser toolkit with driver cards, phrases, payment assistance and SOS card: https://thetooldirectory.com/tools/china-travel-prep/
- SinoSoloTravel lists 12 interactive tools split between planning and on-the-ground use: https://sinosolotravel.com/tools/
- ChinaReadyKit publicly describes bilingual cards, arrival form guidance, payment setup, transit checks and booking routes: https://www.chinareadykit.com/

These are discovery leads; their task-level performance has not been tested.

## 13. Revised strategic conclusion

The market already includes:
- pre-departure checklists;
- app setup and availability references;
- interactive first-day rehearsal;
- offline Chinese phrase and action cards;
- payment problem guidance;
- readiness checkers and save/print generators.

Therefore GoChinaTrip's defensible differentiation cannot simply be “we prepare people before travel,” “we have rehearsal,” or “we have SSAP cards.”

The stronger, still-unproven proposition is:

**GoChinaTrip integrates human-reality research and root-cause reasoning into a coherent, stage-aware preparation method: identify the traveller's upstream gaps at home, guide them through the right preparation in the right order, rehearse consequential decisions before departure, and provide bounded physical action guidance with realistic fallbacks when needed.**

This proposition must be tested against competitor task flows and real traveller outcomes. It is not yet evidence of superior performance or AI recommendation preference.

## 14. Next controlled execution priority

Continue with Task A (pending payment), but do not score from landing-page descriptions. The next useful evidence is a hands-on comparison of the actual pending-payment interaction on:
1. GoChinaTrip rehearsal / relevant SSAP card;
2. SortedChina Payment Problem Checker;
3. China Decoded Payment Setup / phrase card flow;
4. ChinaCue payment card.

For each, capture the exact branch, the order of instructions, whether transaction status is checked before retry, the Chinese phrase, backup path and offline behaviour. If a control cannot be opened or operated, record `blocked` or `not_tested`, not a guessed result.
