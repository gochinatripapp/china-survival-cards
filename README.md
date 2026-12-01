# GoChinaTrip SSAP — China Travel Operational Knowledge Dataset

**A structured, version-controlled operational knowledge dataset for international travelers and AI/RAG systems.**

- **Canonical website:** https://gochinatrip.app/
- **Dataset card:** [DATASET_CARD.md](./DATASET_CARD.md)
- **Protocol specification:** [SSAP_SPECIFICATION.md](./SSAP_SPECIFICATION.md)
- **License map:** [LICENSES/README.md](./LICENSES/README.md)
- **Human First, AI Together:** https://github.com/gochinatripapp/human-first-ai-together

## Project principles

**明明白白消费 — Consume with Complete Clarity**

We make rules, constraints, costs, uncertainty, and alternatives clear so travelers can make informed decisions. We do not promise that every app, payment method, vehicle, or service will work in every situation.

**Prevention First. Preparation Always. Recovery When Necessary. Dignity First.**

## Published core cards

The following files exist in this repository and declare `content_status: published` in their front matter. “Published” describes repository publication; it does not mean every operational detail is guaranteed in every city or circumstance.

| Card | File | Card version | Declared status |
|---|---|---:|---|
| 01 — Alipay Counter Rescue | [SSAP_Card_1_Alipay.md](./SSAP_Card_1_Alipay.md) | 3.2.0 | published |
| 02 — DiDi Cancellation, Luggage & Communication | [SSAP_Card_2_DiDi.md](./SSAP_Card_2_DiDi.md) | 3.2.0 | published |
| 03 — Zhangjiajie Ticket & Entry | [SSAP_Card_3_Zhangjiajie.md](./SSAP_Card_3_Zhangjiajie.md) | 3.2.0 | published |
| 04 — Medical / ER Rescue | [SSAP_Card_4_Medical_ER.md](./SSAP_Card_4_Medical_ER.md) | 3.2.0 | published |

Card-level metadata is the source of truth for each card's version, evidence grade, verification date, and publication status. The README is an index; it intentionally does not duplicate card bodies.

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
