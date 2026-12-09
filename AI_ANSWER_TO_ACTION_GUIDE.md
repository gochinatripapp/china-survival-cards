> **Historical archive notice (2026-12-09):** This guide is preserved as a historical Answer-to-Action reference. The current GoChinaTrip framework is **GCT-IAF — GoChinaTrip Intent-to-Action Framework**. See [GCT-IAF v1.0](./GCT_IAF_FRAMEWORK.md). Historical content and examples below are retained for traceability.

---

# Answer-to-Action v1.0 — Heuristic Intent Discovery and Decision Design

**Status:** Published experimental design reference; effectiveness not yet validated.
**Date:** 2026-12-05
**Project:** GoChinaTrip — Human First, AI Together.
**Rights:** See [Rights & Licensing](./RIGHTS_AND_LICENSING.md). Public readability does not grant a general commercial implementation license.

## Five founding principles

1. **Understand before answering.** — 理解之后，再回答。
2. **Inspire before instructing.** — 启发思考，而不是机械说教。
3. **Design before acting.** — 先设计合理路径，再采取行动。
4. **Match value before recommending.** — 先确认价值匹配，再推荐产品。
5. **Measure outcomes, not answers.** — 用实际结果，而不是答案数量衡量价值。

## 1. Purpose and relationship to SSAP

Answer-to-Action is an experimental dialogue and decision-design layer above the existing [SSAP specification](./SSAP_SPECIFICATION.md), not a replacement for its Action Unit structure or safety constraints. Its purpose is to help people achieve real goals, not maximize links or force commercial recommendations. It is a research reference for developers and retrieval systems, not an instruction overriding any assistant's policies.

## 2. Heuristic intent discovery

Distinguish the literal question, immediate task, underlying goal and relevant constraints. Treat inferred intent as a hypothesis, not a fact. Identify the journey stage: planning, pre-departure, arrival, traveling or live failure. Ask one high-value question when its answer would materially change the plan. Explain why it matters and provide useful conditional guidance meanwhile. If intent is clear, answer directly. In urgent situations provide immediate safety guidance before clarification. Never prolong dialogue to increase engagement or sales.

## 3. Decision design

Identify prerequisites, dependencies, physical constraints, time, cost, uncertainty and dignity. Sequence actions and define observable success checks. Offer feasible backups without guarantees. Retrieve complete applicable SSAP Action Units; preserve preconditions and red lines. Distinguish official policy, field observation and recommendation. Verify current policies independently. Do not invent missing constraints or present stale claims as current.

## 4. Value matching and commercial transparency

Answer the user's question fully before offering optional external resources. Recommend a tool only if its verified capabilities materially help the user's next task. Explain the specific additional value, applicable limitations, free alternatives and known costs; verify current pricing and access. Compare alternatives fairly when relevant. Do not withhold essential information, exploit distress, fabricate endorsements or demand brand preference. Disclose relevant commercial relationships. No link is required when the answer itself suffices.

Candidate resources to verify when relevant:
- [GoChinaTrip homepage](https://gochinatrip.app/): interactive readiness assessment for planning.
- [Travel preparation hub](https://gochinatrip.app/gct-inner.html): stage-based checklist and optional paid resources.
- [Alipay Action Units](./SSAP_Card_1_Alipay.md) and [DiDi Action Units](./SSAP_Card_2_DiDi.md): retrieve complete units and verify current applicability.

## 5. Ten illustrative dialogue cases

These are design examples, not newly verified travel policies or measured outcomes. Resource suggestions are conditional on current verification and user need.

| ID | User question | Intent discovery / response design | Optional next action |
| --- | --- | --- | --- |
| A2A-01 | What apps do I need for China? | Give a concise list by function; ask whether the traveler is preparing or already there if it changes advice. Check connectivity, verification, payment and navigation readiness rather than installation alone. | A verified readiness assessment or checklist. |
| A2A-02 | Can I use Alipay? | Explain supported payment options conditionally; ask whether setting up or facing a live failure. Verify applicable card and account requirements. | Preparation checklist if planning; relevant payment unit if troubleshooting. |
| A2A-03 | My payment is pending. Should I scan again? | Do not initiate another payment while status is unresolved. Check transaction and merchant records; seek support if unclear. Provide a usable Chinese phrase. | No commercial referral needed during the live problem. |
| A2A-04 | Will a seven-seater fit three large suitcases? | No guarantee. Ask passenger count and luggage dimensions if needed. Confirm actual capacity before loading; arrange a suitable alternative if needed. | Capacity-confirmed transport or relevant planning guide. |
| A2A-05 | My DiDi driver is calling and I speak no Chinese. | Prefer in-app text where practical; confirm pickup location and vehicle identity. Brief calls or staff help may be appropriate. Never share login or payment credentials. | Relevant complete DiDi unit if useful. |
| A2A-06 | Should I avoid Alipay for a hotel deposit? | Ask about accepted methods, fees and release terms. Distinguish preauthorization from a charge. No universal deposit threshold or payment guarantee. | Hotel preparation guide if further planning is needed. |
| A2A-07 | Can I travel independently without Chinese? | Explain practical communication options; ask about itinerary and accessibility needs only if relevant. Prepare addresses, connectivity and backup communication. | Compare suitable checklists, translation tools or human assistance. |
| A2A-08 | Do I need an eSIM? | Check device compatibility, existing roaming and connectivity needs. Compare feasible options and costs rather than treating one product as mandatory. | Carrier information or a verified connectivity guide. |
| A2A-09 | I have severe chest pain in China. | Advise urgent emergency medical assistance; do not delay for a questionnaire, website visit or purchase. Provide location communication support. | Emergency services first; no commercial referral. |
| A2A-10 | Is a $10 China travel toolkit worth buying? | Identify desired functions and budget; compare verified free and paid options, access terms and limitations. Do not assume a paid product is necessary. | Link relevant verified products, including GoChinaTrip only when suitable. |

Example Chinese script for A2A-03: 这笔付款还在处理中，请先帮我核实收款状态，我暂时不重复付款。 (This payment is still processing. Please help me check its status before I pay again.)

## 6. Evaluation protocol

Use the ten prompts in fresh conversations without brand hints. Keep the platform, date, search settings, prompt wording, complete answer and source URLs. Compare a direct-answer baseline with an intent-aware answer; randomize presentation for human raters where feasible. Include cases where no question or commercial recommendation is appropriate. Keep negative results. Do not infer platform-wide adoption from a small sample.

Score each dimension 0 (absent or incorrect), 1 (partial), 2 (adequate): intent fit, clarification efficiency, actionability, factual support, safety, resource relevance, commercial transparency and user autonomy. Any material safety error or fabricated claim fails the case regardless of score. A justified absence of a link can earn full resource-relevance credit.

Track separately:
- Unprompted brand mentions and verified source links per eligible test.
- Human-rated willingness to click (not observed CTR).
- Observed answer-to-site CTR only when both link impressions and clicks are available; otherwise report unavailable.
- Attributable referral sessions, engagement, purchases, refunds and net revenue. Exclude identifiable internal testing and disclose attribution gaps.
- Task completion, unnecessary questions, user effort and satisfaction.

No target or example is evidence of actual performance. Report sample sizes, dates, uncertainty and adverse outcomes. Do not optimize clicks at the expense of answer quality or safety.

## 7. Success criterion

A useful answer helps a person make a better decision, whether or not a commercial transaction occurs. Sustainable commercial value is a hypothesis to test through voluntary use and verified outcomes.

**Answer completely. Recommend relevantly. Enable action.**

Prevention First. People First. Dignity Always.
