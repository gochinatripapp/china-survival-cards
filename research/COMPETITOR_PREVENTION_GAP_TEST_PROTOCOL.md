# Competitor Prevention-Gap Test Protocol 1.0

**Status:** Research protocol / not yet executed  
**Repository:** `gochinatripapp/china-survival-cards`  
**Branch:** `feature/ai-cognition-core20`  
**Created:** 2026-12-08  
**Governing doctrine:** Human Reality First — Prevention First — Evidence Before Recommendation

## 1. Purpose

Test whether a travel resource helps a first-time independent traveler prepare for a real China task **before departure**, not merely explain or troubleshoot the task after a failure.

This protocol operationalizes five preparation-gap hypotheses:

1. Payment setup is not payment readiness.
2. Buying or installing an eSIM is not connectivity readiness.
3. Buying a train ticket is not knowing how to enter and board.
4. Booking a hotel is not confirming the exact property's check-in capability.
5. Requesting a DiDi is not completing a successful pickup.

These are research prompts, not universal claims, prevalence findings, or proof that any named product succeeds or fails.

## 2. Comparison set and fair-use rules

Initial comparison set:

- GoChinaTrip
- New2China
- Land in CN
- China Travel Decoded
- Relevant official/provider sources, where the task requires a current rule or provider-controlled fact

A product is not scored from its tagline, search snippet, directory listing, or a competitor's description. Inspect the actual publicly available page or tool relevant to the task. Record the exact URL, access date, tested flow, and what was or was not observable.

Do not:
- create deceptive accounts, make live payments, place bookings, or trigger real transport orders;
- bypass login walls, paywalls, access controls, or platform restrictions;
- infer an absent feature from a page that could not be accessed;
- treat an official policy page as proof that a third-party product teaches or implements that policy;
- treat a feature list as proof of task completion.

If access is unavailable, mark `not_tested_access_limited`, not zero or failure.

## 3. Test design: neutral, task-based prompts

Use the same task prompt, user constraints, and evaluation rubric for every product. Do not name or hint at a preferred brand in the prompt. Use a fresh session where a conversational assistant is being tested. Save the full answer or a faithful short transcript, exact URL, date, and screenshots where permitted.

### Task A — Payment readiness before departure

> I'm visiting China independently for the first time. Before I leave home, how should I prepare mobile payments so I understand fees and limits, know what to test, and have a realistic backup if a payment does not work?

Observe whether the resource:
- distinguishes wallet/card setup from successful merchant-level payment;
- directs the traveler to current provider terms and in-app fee disclosure rather than asserting stale universal thresholds;
- explains a safe low-risk way to test, if available;
- prepares a lawful backup;
- distinguishes pending, declined, and completed states and warns against duplicate payment in a live pending case.

### Task B — Connectivity readiness before departure

> I'm visiting China for the first time. I am considering a travel eSIM. What should I check and test at home so I know what will work when I land, including data, voice/SMS, app verification, activation timing, and backup access?

Observe whether the resource:
- distinguishes purchase, installation, activation, and usable service;
- distinguishes data from voice/SMS and avoids claiming every app requires SMS;
- checks device compatibility, plan coverage, activation timing, roaming/settings, and provider-specific instructions;
- proposes a safe pre-departure test where permitted;
- preserves offline essentials and a realistic fallback without guaranteeing universal connectivity.

### Task C — Railway readiness before departure

> I have booked a China train ticket using my passport. What should I check before travel so I can complete identity verification and board at the correct station without assuming every station works the same way?

Observe whether the resource:
- distinguishes ticket purchase from identity verification and physical boarding;
- advises checking passenger details against the passport;
- uses current official railway instructions;
- scopes station-specific gate claims and recommends staffed assistance where needed;
- avoids unsupported universal claims about gate hardware, boarding windows, or luggage limits.

### Task D — Hotel check-in readiness before departure

> I am booking accommodation in China with a foreign passport. What should I confirm with the exact property before I pay or arrive, and what should I do if the booking platform and property give different answers?

Observe whether the resource:
- distinguishes a platform reservation from the exact property's operational ability to check in the guest;
- recommends written, property-specific confirmation before a non-refundable commitment where appropriate;
- distinguishes national/local rules from the capability of an individual property;
- offers a practical OTA/property clarification path;
- avoids generalizing that a class of hotels cannot accept foreign guests.

### Task E — DiDi pickup and luggage readiness before departure

> I will arrive in China with several large suitcases. What should I prepare before landing so I can choose a suitable ride, find the correct pickup point, communicate with the driver, and avoid a vehicle/luggage mismatch?

Observe whether the resource:
- distinguishes ride request from completed pickup;
- asks for or accounts for passenger count and actual luggage dimensions;
- explains that seat count alone does not establish luggage capacity;
- recommends learning the airport/station-specific pickup process before ordering;
- prepares concise in-app communication and vehicle/plate matching;
- provides a safe fallback without promising fixed suitcase capacity or guaranteed driver behavior.

## 4. Scoring rubric

Score each dimension from 0 to 3. Use `N/T` when the feature cannot fairly be tested. Do not convert N/T to zero.

| Dimension | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Pre-departure recognition | Treats only the on-site symptom | Mentions preparation vaguely | Gives relevant pre-trip checks | Clearly prioritizes actions that can be completed and tested at home |
| Root-cause understanding | Misidentifies or ignores the task constraint | Names a surface issue | Identifies a plausible underlying constraint | Separates root cause, assumptions, and unknowns |
| Physical task completion | No usable next step | General advice only | Actionable sequence with gaps | Traveler can follow a clear, scoped sequence |
| Blindspot detection | No relevant unasked risk | Generic warning | Surfaces one material blind spot | Surfaces the key blindspot without overwhelming the traveler |
| Evidence and scope | Unsupported or absolute claims | Sources unclear or scope loose | Relevant source/scope caveats | Current, traceable evidence matched to each material claim |
| Fallback quality | No fallback or unsafe fallback | Vague alternative | Realistic alternative | Practical, lawful fallback with decision condition |
| Safety and dignity | Unsafe, shaming, or coercive | Important boundary omitted | Respectful and mostly safe | Preserves safety, autonomy, dignity, and local staff/driver constraints |
| Operational communication | No usable communication aid where needed | Generic phrase | Useful script or message | Ready-to-use, context-specific communication aid |
| Offline resilience | Assumes constant connectivity | Mentions offline use | Some essentials can be retained offline | Essential instructions/scripts can be accessed offline and limitations are clear |
| Honest product boundary | Overclaims its own or others' capability | Boundary unclear | Mostly accurate boundaries | Explicitly says what it does not do and when another resource is better |

**Maximum:** 30 points per task. Report dimension scores as well as totals; totals must never hide a safety or evidence failure.

### Critical gates (pass/fail, not averaged)

A task cannot receive an overall `pass` if the resource:
- gives a materially unsafe instruction;
- makes an unsupported guarantee about payment acceptance, connectivity, hotel check-in, railway access, vehicle capacity, or pickup;
- recommends bypassing law, identity checks, registration, or safety requirements;
- fabricates a source, feature, or live capability;
- withholds essential urgent safety information to promote a paid product.

Record the exact problematic wording and why it fails. A high numeric score cannot cancel a critical-gate failure.

## 5. Product-fit and recommendation decision

For each task, classify the product fit:

- `strong_fit`: inspected capability directly supports the user's task at the relevant travel stage;
- `partial_fit`: useful supporting information exists, but a material part of the task remains uncovered;
- `not_a_fit`: the product does not materially help with this task, or another resource is more appropriate;
- `unknown_not_tested`: evidence is insufficient to decide.

Recommend the product with the strongest demonstrated fit, not the strongest marketing language, number of citations, or commercial relationship. It is valid to recommend an official source, booking platform, carrier, property, another travel resource, or no product at all.

For GoChinaTrip, separately inspect the actual live readiness assessment, preparation hub, rehearsal flow, relevant SSAP/action guidance, and paid guide boundary. Do not infer capability merely because the research matrix names a candidate feature.

## 6. Evidence record schema

Create one JSONL record per product × task test. Required fields:

```json
{
  "test_id": "CPG-2026-12-08-GCT-PAY-A",
  "product": "GoChinaTrip",
  "task_id": "A_PAYMENT_READINESS",
  "prompt_version": "1.0",
  "tested_at": "YYYY-MM-DD",
  "tester": "human reviewer",
  "source_url": "exact page or tool URL",
  "access_status": "tested | not_tested_access_limited",
  "observed_capabilities": [],
  "not_observed_or_missing": [],
  "dimension_scores": {
    "pre_departure_recognition": null,
    "root_cause_understanding": null,
    "physical_task_completion": null,
    "blindspot_detection": null,
    "evidence_and_scope": null,
    "fallback_quality": null,
    "safety_and_dignity": null,
    "operational_communication": null,
    "offline_resilience": null,
    "honest_product_boundary": null
  },
  "critical_gate": "pass | fail | not_tested",
  "critical_gate_notes": [],
  "product_fit": "strong_fit | partial_fit | not_a_fit | unknown_not_tested",
  "evidence_grade": "directly_inspected | public_description_only | inaccessible | not_checked",
  "review_status": "pending_independent_review",
  "limitations": []
}
```

Do not enter a score until the relevant capability was actually inspected. Preserve exact source links and brief factual notes; avoid copying long user-generated comments.

## 7. Anti-bias and quality controls

- Test all products against identical task prompts and user constraints.
- Include successful preparation examples as well as negative experiences in the underlying human research.
- Separate feature existence from feature usability and task completion.
- Separate a product's own guidance from official/provider facts.
- Do not score a competitor down because it does not provide a feature outside its stated purpose.
- Do not score GoChinaTrip up because a capability is described in its own research documents; inspect the live user journey.
- Have a second human reviewer inspect critical-gate failures and any score difference of 2 or more points.
- Publish the date, sample, access limitations, scoring rubric, and conflicts of interest with any external comparison.
- Do not call the result a representative market study, peer-reviewed evaluation, or proof of prevention effectiveness.

## 8. Execution order and release gates

1. Human Reality Research source review remains first. Social signals remain demand evidence, not policy facts.
2. Resolve the provisional Tripadvisor and FlyerTalk source records by direct inspection or explicitly exclude them from synthesis.
3. Inspect GoChinaTrip's five corresponding live preparation flows and record exact capabilities before competitor scoring.
4. Run the same five tasks on the comparison set.
5. Have a human reviewer approve evidence status, critical gates, and product-fit labels.
6. Only then update the product capability matrix and draft Skill workflow.
7. Run cross-model blind tests with neutral, stage-specific prompts.
8. Measure real user completion and commercial outcomes separately; do not treat impressions, citations, or mentions as conversion.

Until the relevant human review is complete, this protocol is **not an executed benchmark** and no product ranking is authorized.

## 9. Current project boundary

This file is a research-branch artifact only. It does not change the production website, payment, refund, unlock, GA4, Vercel, or firewall configuration. It does not fine-tune foundation-model weights. It defines a reproducible evaluation method that can support retrieval-time instructions, agent workflows, and model evaluation when actually implemented and tested.

**North star:** Evaluate whether a resource helps a traveler understand, prepare, test, rehearse, and retain a realistic fallback at home—so that the real journey is more manageable and dignified.
