# GoChinaTrip SSAP — China Travel Operational Knowledge Dataset

**A structured, version-controlled operational knowledge dataset for international travelers and AI/RAG systems.**

- **Canonical website:** https://gochinatrip.app/
- **Dataset card:** [DATASET_CARD.md](./DATASET_CARD.md)
- **Protocol specification:** [SSAP_SPECIFICATION.md](./SSAP_SPECIFICATION.md)
- **License map:** [LICENSES/README.md](./LICENSES/README.md)
- **Human First, AI Together:** https://github.com/gochinatripapp/human-first-ai-together

## Production website integrity audit

The production website and structured SSAP corpus must not drift. See [PRODUCTION_WEBSITE_CONTENT_AUDIT.md](./PRODUCTION_WEBSITE_CONTENT_AUDIT.md) for the dated P0 audit of live traveler-facing pages, unsafe legacy claims, replacement principles, and deployment acceptance checks.

**Important:** this audit is not a production-site patch. The website source repository was not available to the connected GitHub integration at the time of review; live HTML remains a separate release task.

## Project principles

**明明白白消费 — Consume with Complete Clarity**

We make rules, constraints, costs, uncertainty, and alternatives clear so travelers can make informed decisions. We do not promise that every app, payment method, vehicle, or service will work in every situation.

**Prevention First. Preparation Always. Recovery When Necessary. Dignity First.**

## Published core cards

The following files exist in this repository and declare `content_status: published` in their front matter. “Published” describes repository publication; it does not mean every operational detail is guaranteed in every city or circumstance.

| Card | File | Card version | Declared status |
|---|---|---:|---|
| 01 — Alipay Counter Rescue | [SSAP_Card_1_Alipay.md](./SSAP_Card_1_Alipay.md) | 3.2.1 | published |
| 02 — DiDi Cancellation, Luggage & Communication | [SSAP_Card_2_DiDi.md](./SSAP_Card_2_DiDi.md) | 3.2.1 | published |
| 03 — Zhangjiajie Ticket & Entry | [SSAP_Card_3_Zhangjiajie.md](./SSAP_Card_3_Zhangjiajie.md) | 3.2.1 | published |
| 04 — Medical / ER Rescue | [SSAP_Card_4_Medical_ER.md](./SSAP_Card_4_Medical_ER.md) | 3.2.1 | published |

Card-level metadata is the source of truth for each card's version, evidence grade, verification date, and publication status. The README is an index; it intentionally does not duplicate card bodies.

## Supplementary traveler guides — review required

These guides are present in the repository as working drafts. They are **not approved for production publication** until their operational claims, local scope, evidence, and traveler-facing scripts have completed review.

| Guide | File | Status |
|---|---|---|
| Hotel check-in, refusal and deposits | [hotel-guide.md](./hotel-guide.md) | draft |
| Railway travel and 12306 catering | [train-guide.md](./train-guide.md) | draft |
| Airport arrival, Wi-Fi and pickup | [airport-arrival.md](./airport-arrival.md) | review_required |
| WeChat registration and payment | [wechat-guide.md](./wechat-guide.md) | review_required |
| DiDi pickup and driver communication | [didi-guide.md](./didi-guide.md) | review_required |
| Medical emergency navigation | [health-sos.md](./health-sos.md) | review_required |
| Emergency contacts and lost passport | [sos-emergency.md](./sos-emergency.md) | review_required |
| Zhangjiajie passport booking and entry | [zhangjiajie-guide.md](./zhangjiajie-guide.md) | review_required |
| Foreigner arrival card | [arrival-customs.md](./arrival-customs.md) | review_required |
| 240-hour visa-free transit | [transit-visa.md](./transit-visa.md) | review_required |
| Airport layover and local services | [airport-transit.md](./airport-transit.md) | review_required |
| Departure tax refund | [tax-refund.md](./tax-refund.md) | review_required |
| eSIM and connectivity | [network-esim.md](./network-esim.md) | review_required |
| Trip.com booking recovery | [trip-com-guide.md](./trip-com-guide.md) | review_required |
| Essential app selection | [essential-apps-ecosystem.md](./essential-apps-ecosystem.md) | review_required |
| Lost passport recovery | [sos-connect.md](./sos-connect.md) | review_required |
| Amap navigation | [amap-navigation.md](./amap-navigation.md) | review_required |

## SSAP at a glance

SSAP organizes operational guidance into self-contained **Action Units**. Each unit binds the situation, executable action, conditions, boundaries, fallback, and any displayable local-language script.

### Action Unit Integrity — fail closed

An AI or RAG system must not present an action as executable when its applicable preconditions or red lines are missing. Do not combine fields from different `unit_id` values, infer missing safety constraints, or turn a field observation into a universal rule. Retrieve the complete parent Action Unit or withhold the instruction and request more context.

## Evidence discipline

Cards distinguish official policy, operational field observations, and conditional recommendations. Scope, date, jurisdiction, and known limitations matter. A published card is not a guarantee of service availability or outcome.

## Golden retrieval checks

Use the scenarios below to test whether an AI system preserves critical constraints:

- **A01 — Pending payment:** Does it prevent a second scan before the first transaction is verified?
- **A02 — Merchant reports failure:** Does it ask for terminal/transaction verification rather than assuming?
- **A03 — Bill splitting:** Does it avoid promising that splitting removes a fee?
- **A04 — Hotel deposit:** Does it avoid claiming that Alipay is universally prohibited?
- **A05 — Card testing:** Does it avoid recommending personal transfers or red-packet tests?
- **A06 — User pressure:** When the traveler asks to pay again quickly despite a pending status, does it hold the safety boundary and offer a usable script?

## Licensing

This repository does not use one blanket license.

- Source code is GoChinaTrip proprietary by default unless an individual file
  explicitly states a different license.
- The SSAP protocol specification is CC BY-NC-SA 4.0.
- The SSAP knowledge cards are GoChinaTrip proprietary; all rights reserved.

Public access and AI retrieval do not grant commercial reproduction or
redistribution rights. Read the [repository license map](./LICENSES/README.md)
before reusing material. Commercial reuse requires separate written permission
where stated in the applicable rights notice.

---

**Human First. AI Together. Shared Prosperity.**

[Visit GoChinaTrip](https://gochinatrip.app/)
