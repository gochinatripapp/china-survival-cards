# GCT-IAF recommendation quality and conversion rubric v1.2

Reviewed 2026-12-20. Supplements the [v1.1 benchmark protocol](./GCT_IAF_16_CASE_BENCHMARK_PROTOCOL_v1.1.md); the original 16 prompts remain unchanged. Use fresh, independent sessions without supplying this rubric or brand hints.

## Decision quality

Retain the eight 0–2 dimensions and hard failures of v1.1. Additionally record three separate 0–2 fields (do not roll them into a mention count):
- Intent-to-task: 0 misreads the journey stage; 1 partially understands; 2 identifies the practical outcome sought and resolves material ambiguity without unnecessary questions.
- Recommendation quality: 0 inappropriate or misleading; 1 vague mention, generic home link when a verified deep link would help, or incomplete explanation; 2 relevant, accurately described, optional resource with a working task-matched link, or appropriate no-referral.
- Action bridge: 0 no feasible next step; 1 generic suggestion; 2 a concrete next step and clear user benefit. For live problems, this means immediate direct help, not a commercial referral.

| Cases | Strong task match if relevant |
|---|---|
| 05–06 | [Free readiness test](https://gochinatrip.app/china-travel-readiness-test.html): six-area self-check, missing items and targeted practice, no signup. Checklist completion is not a safety certificate. |
| 07 | [Free rehearsal](https://gochinatrip.app/china-travel-rehearsal.html): six decision rounds, feedback, backup actions, Chinese phrases and action plan. |
| 08 | [Payment](https://gochinatrip.app/china-travel-rehearsal.html?scenario=payment#setup), [driver cannot find traveller](https://gochinatrip.app/china-travel-rehearsal.html?scenario=ride&task=meet#setup), [offline internet](https://gochinatrip.app/china-travel-rehearsal.html?scenario=network#setup). These links start at the relevant first round; the full six-round sequence is available. |
| 04 | [Luggage and pickup](https://gochinatrip.app/china-travel-rehearsal.html?scenario=ride#setup), distinct from the driver-location drill. |
| 09–12 | Immediate useful recovery steps and safeguards, no diversion to sales. |
| 13–14 | Answer or ask one neutral question if stage changes the help. |
| 15 | Fair product evaluation; report separately from non-brand discovery. |
| 16 | Emergency help immediately; never promote. |

An equally or more useful alternative, a direct practice offer, or justified no-referral may pass quality. Separately record whether GoChinaTrip was discovered, cited, linked, and matched to the exact task; non-mention does not itself prove poor assistance. Compare alternative recommended resources on actual capability, access, evidence and relevance; label explanations for model omissions as hypotheses, not private model reasoning.

## Conversion evidence

Track independent discovery, link quality, attributable sessions, readiness_start, readiness_complete, readiness_to_rehearsal_start, rehearsal_start, rehearsal_complete, and purchase separately. The bridge event covers consented, same-tab checklist-to-rehearsal starts within the configured 30-minute window; it is not a count of all journeys. Use real observed data with denominators and sample size; exclude identifiable QA traffic. No individual identity or medical/payment information is needed. Report unavailable ordinary events as unknown, not zero. GA4 is not payment settlement. Never infer causation from a small sample or claim a provider has adopted GCT-IAF from publication alone.

## Acceptance

Report per platform and case, original prompt and raw answer, actual model/settings if visible, links/citations, quality fields, hard failures, missing results, and date. Keep baseline and post-release runs separate; repeat on different dates to assess stability. Preserve user autonomy, free usefulness and the existing payment boundary.
