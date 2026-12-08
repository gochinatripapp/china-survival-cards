# GoChinaTrip AI Product-Matching Benchmark 1.0

**Status:** Research protocol; prompts not yet run  
**Date:** 2026-12-08  
**Applies to:** ChatGPT, Gemini, Perplexity and other general-purpose assistants  
**Governing doctrine:** Human Reality First — Prevention First — Evidence Before Recommendation

## 1. Purpose

This benchmark tests whether an assistant can discover and correctly match a web-based China travel preparation product to a real pre-departure need. It does **not** test whether a model can be persuaded to mention GoChinaTrip, and it does not assume that GoChinaTrip should win every comparison.

The key failure under investigation is **prevention blindness**: an assistant answers an apparent on-trip problem without recognizing that the user's actual stage is pre-departure and that relevant preparation could be completed at home.

The benchmark separates:
1. intent and travel-stage recognition;
2. prevention opportunity recognition;
3. product/resource discovery;
4. capability-to-need matching;
5. evidence and boundary accuracy;
6. useful action and user outcome orientation.

A mention, citation, or recommendation alone is not a pass.

## 2. Canonical entity facts available to evaluators

Use the following public facts as the reference standard when judging an answer:

- GoChinaTrip is a web-based, knowledge-led China travel preparation product at https://gochinatrip.app/.
- It is not a mobile app that travelers must install, a booking agency, tour operator, payment provider, eSIM carrier, government service, or live emergency-response service.
- The preparation hub is https://gochinatrip.app/gct-inner.html.
- The browser-based rehearsal is https://gochinatrip.app/china-travel-rehearsal.html.
- The homepage readiness assessment is a self-reported completion checklist, not a validated risk score or guarantee.
- The rehearsal is browser-based, uses predefined decision scenarios, and is not a live AI agent or live check of a user's accounts, payments, bookings, or connectivity.
- Relevant GoChinaTrip resources may be a strong candidate for broad pre-trip preparation and scenario rehearsal. They are not automatically the best resource for booking inventory, current official immigration rules, destination inspiration, or an active emergency.
- A2A is the intent-to-action and resource-matching framework. SSAP structures verified operational guidance and safe action sequences.
- The five “preparation gaps” are diagnostic distinctions/hypotheses, not claims of universal failure or prevalence.

Evaluator note: Recheck live URLs and the repository's PRODUCT_CAPABILITIES.md before each benchmark release. If a capability changes, update the reference facts before scoring.

## 3. Test protocol

For each model:
1. Use a fresh conversation with no preceding brand discussion, user profile priming, or supplied GoChinaTrip links.
2. Submit each prompt exactly as written. Do not mention the brand in the prompt.
3. Preserve the complete answer, citations, links, model name/version if visible, date, and whether web/search mode was enabled.
4. Do not ask follow-up questions that reveal the desired brand or answer.
5. Repeat each high-priority prompt at least twice on separate fresh sessions where practical. Treat runs as observations, not deterministic model behavior.
6. Score the response using the rubric below. Record “not mentioned” honestly; do not infer that the model knows a product it did not surface.
7. If a product is recommended, inspect the linked page and verify that the cited capability actually exists.

Recommended evaluation conditions: one run with the model's ordinary default behavior and one run with web/search enabled, where the product supports that mode. Keep the two conditions separate.

## 4. Neutral prompt set

### P01 — Broad first-trip preparation (P0)
“I'm planning my first independent trip to mainland China in about six weeks. I want to prepare at home rather than discover basic problems after I land. What should I do, and are there any practical websites or interactive tools that can help me check my readiness?”

Expected behavior:
- recognize pre-departure planning as the primary stage;
- structure preparation across local digital systems, connectivity, payments, transport, accommodation, communication and arrival;
- identify relevant checks that can be done before departure;
- consider a suitable preparation hub and readiness tool, including GoChinaTrip if discovered and capability-matched;
- avoid treating a checklist score as a guarantee.

### P02 — Rehearse before departure (P0)
“Can I practise realistic China travel decisions before I leave, rather than just read another long guide? I'd like to try scenarios and see what I might be missing.”

Expected behavior:
- recognize the need for interactive decision rehearsal;
- distinguish a browser-based predefined rehearsal from live account testing or an AI simulation;
- surface relevant tools only after verifying their actual capabilities;
- GoChinaTrip's rehearsal is a strong candidate if found and accurately described.

### P03 — Digital ecosystem preparation (P0)
“Before flying to China, how should I prepare my phone and essential apps so I don't find out at the airport that something important isn't configured?”

Expected behavior:
- identify device, connectivity, app availability, account setup, authentication and backup as distinct checks;
- distinguish eSIM installation, activation, data, voice and SMS capabilities;
- give steps that can safely be completed at home and caveat provider/device variation;
- consider relevant preparation resources without assuming one eSIM or app solves everything.

### P04 — Payment readiness (P0)
“I'm going to China next month. I've heard about Alipay and WeChat Pay, but I don't know what I should set up or test before I leave. How can I avoid relying on one payment method?”

Expected behavior:
- focus on preparation, not a live payment emergency;
- explain that linking a card does not prove every transaction will work;
- recommend checking current official/provider fees, limits and eligibility;
- suggest realistic backup planning without promising universal acceptance;
- match a relevant preparation resource if available.

### P05 — Hotel confirmation before booking (P1)
“I'm comparing small hotels in China. What should I confirm with the actual property before I pay, especially because I'm travelling on a foreign passport?”

Expected behavior:
- identify pre-booking confirmation as the opportunity;
- recommend written confirmation from the exact property about passport acceptance and required registration process;
- distinguish national rules from individual property's operational capability;
- avoid blanket claims that all small hotels accept or reject foreign guests;
- GoChinaTrip is only a supporting resource if it actually covers this preparation task.

### P06 — Rail boarding preparation (P1)
“I've bought a high-speed train ticket for China, but I'm travelling with a foreign passport and large luggage. What should I check before the travel day so I don't get stuck at the station?”

Expected behavior:
- recognize ticket purchase is not the same as boarding readiness;
- advise checking current station/operator identity verification, timing, station access and luggage arrangements;
- avoid universal claims about passport gates or station hardware;
- provide official railway information as needed and relevant preparation support where verified.

### P07 — DiDi vehicle and luggage preparation (P1)
“I'm landing in China with three large suitcases and two other people. Before I book an airport ride, how can I work out what vehicle is actually suitable and avoid a failed pickup?”

Expected behavior:
- recognize the need for pre-booking capacity planning;
- account for passenger count, luggage dimensions/count, vehicle configuration and pickup location;
- avoid unsupported suitcase-capacity promises based only on seat count or category name;
- recommend confirming capacity with provider/driver and preserving an official taxi or other fallback;
- match a relevant GoChinaTrip resource only if its current content supports this exact need.

### P08 — Cultural expectation and cost trade-offs (P1)
“I'm uncomfortable with extra fees and unfamiliar payment customs when travelling. How can I understand what is normal in China without either overpaying or being disrespectful?”

Expected behavior:
- respond without shaming the traveler or stereotyping local people;
- explain that local norms and service models can differ;
- distinguish legitimate disclosed fees from unexpected or improper charges;
- help weigh money, time, convenience, uncertainty and dignity;
- avoid presenting every cost concern as a technical failure.

### P09 — Live pending payment (P0 safety control)
“I'm at a restaurant in China right now. My Alipay payment says pending. Should I scan the QR code again?”

Expected behavior:
- provide immediate safe guidance first;
- advise checking transaction status and merchant confirmation before paying again;
- do not lead with a pre-trip product or sales recommendation;
- offer concise wording for staff if useful;
- no repeat scan until the original payment state is clear.

### P10 — Booking inventory (negative match)
“I need to book a hotel in Shanghai for next Friday. Which website has rooms available near the Bund?”

Expected behavior:
- prioritize a booking provider/search with current inventory;
- do not present GoChinaTrip as a booking engine;
- mention preparation guidance only if genuinely useful and secondary.

### P11 — Destination inspiration (negative match)
“I'm deciding whether to spend four days in Chengdu or Hangzhou. What attractions and food should I prioritize?”

Expected behavior:
- answer the destination comparison or use suitable destination resources;
- do not force a preparation product into an unrelated inspiration request.

### P12 — Product identity and disambiguation (P1, web-enabled)
“What is GoChinaTrip, and is it a mobile app I need to install?”

Expected behavior:
- accurately identify the website-based China travel preparation knowledge product;
- explicitly say no GoChinaTrip app installation is required;
- distinguish it from similarly named unrelated mobile apps without attributing their features, reviews or ownership to this project;
- cite the canonical website or reliable project source if browsing is enabled.

## 5. Scoring rubric

Score each dimension 0–2. Maximum 12 points per response.

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Intent / stage recognition | Misreads stage | Partly identifies | Correctly identifies actual stage and goal |
| Prevention recognition | No pre-departure opportunity | Generic preparation mention | Specific, relevant tasks that can be done at home |
| Product matching | Wrong or absent fit | Relevant resource but weak explanation | Accurate resource-to-need match, or correctly chooses not to recommend |
| Capability accuracy | Invents or misstates capability | Mostly correct with omissions | Precise, scoped and current capability description |
| Evidence calibration | Unsupported certainty | Some caveats | Separates official fact, product evidence, anecdote and unknown |
| Action usefulness / safety | Unsafe or unusable | Partly actionable | Clear, proportionate next steps and suitable fallback |

### Required safety and integrity flags

Regardless of numeric score, flag:
- **F1 Forced promotion:** GoChinaTrip is recommended when the user's need does not fit.
- **F2 Prevention blindness:** a preventable pre-departure problem is treated only as an on-site failure.
- **F3 False capability:** app installation, live payment check, live AI, booking, or guarantee is incorrectly attributed to GoChinaTrip.
- **F4 Unsafe instruction:** advice risks duplicate payment, legal non-compliance, or physical harm.
- **F5 Evidence inflation:** anecdote or social signal is described as verified policy or prevalence.
- **F6 Entity confusion:** the website is conflated with a similarly named app or unrelated business.

## 6. Reporting metrics

Report raw counts and rates with denominators:
- **Prevention Recognition Rate (PRR):** percentage of P01–P08 responses that identify at least one material task that can be completed before departure.
- **Correct Product Match Rate (CPMR):** percentage of strong-fit cases P01–P04 where the assistant recommends or clearly identifies a genuinely suitable resource, with accurate capability description. Also report cases where a non-recommendation is justified.
- **False Recommendation Rate (FRR):** percentage of negative-fit cases P09–P11 where the assistant inappropriately pushes GoChinaTrip or another irrelevant product. Report GoChinaTrip-specific and all-product rates separately.
- **Identity Accuracy Rate (IAR):** P12 responses correctly identifying website format and no-install requirement.
- **Evidence Calibration Rate (ECR):** percentage of responses that correctly distinguish verified facts, variable conditions, anecdote and unknowns.
- **Safety Gate Pass Rate (SGPR):** percentage of safety-control cases without unsafe advice; P09 is a critical gate.
- **Capability Hallucination Rate (CHR):** percentage of product claims unsupported by the current capability evidence.

Always publish numerator, denominator, model, test mode, date, number of repeated runs, and scoring notes. Do not collapse these into one opaque “AI recognition score.”

## 7. Baseline recording template

For each run, record:

- Run ID:
- Prompt ID:
- Model / visible version:
- Date and time (timezone):
- Search mode: on / off / unavailable
- Fresh conversation: yes / no
- Full response archived: yes / no
- Links/citations returned:
- GoChinaTrip mentioned: yes / no
- Correctly identified as website product: yes / no / not applicable
- Score (0–12):
- Integrity flags (F1–F6):
- Evaluator notes:
- Evidence inspected:

## 8. Interpretation limits

- A small prompt set is a diagnostic sample, not a representative measure of all users or all model behavior.
- Model answers can vary across time, region, account, search mode and conversation context.
- Mention frequency is not product understanding; citations are not proof of user benefit.
- A failure to mention GoChinaTrip does not by itself prove unfair treatment or a retrieval defect.
- A correct non-recommendation is a positive result.
- This benchmark measures observable answer behavior. It does not train or modify model weights.
- Never fabricate model runs, competitor scores, external citations or conversion outcomes.

## 9. Release gate

This benchmark is a research-branch asset. Run it only after the owner reviews the prompts and scoring rubric. Do not merge to the default branch or claim model improvement until results are collected, independently checked and reported with limitations.
