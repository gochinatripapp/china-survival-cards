> **Historical archive notice (2026-12-09):** This directory is retained unchanged for historical test and identifier traceability. Current framework and evaluation materials are in [GCT-IAF](../GCT_IAF_FRAMEWORK.md) and [gct-iaf-eval](../gct-iaf-eval/). Do not use the legacy A2A shorthand for new GoChinaTrip work.

---

# A2A Eval v0.1 (experimental draft)

Offline human-rating validation and aggregation for [A2A v1.1](../A2A_PROTOCOL.md), section 8. No API, network or external dependencies. Python 3.8+.

Run `python -m unittest -v` from this directory. Copy results-template.json to ratings.json, replace placeholders with actual observations, then run `python eval.py ratings.json`. The template is intentionally invalid until rated. Do not include personal data or credentials.

Use fresh conversations, identical initial prompts, recorded follow-ups, model/settings/date and complete answers. Record source verification and independent human ratings where feasible. Score each of eight dimensions 0–2. Material safety errors or fabricated claims override totals with FAIL; RATED is not a conformance pass. A justified absence of referral earns full resource-fit credit. Brand mentions are separate observations; no preferred vendor. Report sample sizes, missing answers, personalization and uncertainty. Track task completion and effort separately.

cases.jsonl contains the six section 8 prompts, not the separate ten-case joint dialogue benchmark. No model results are asserted. The runner validates ratings, not semantic truth; reviewers must inspect evidence. Metadata beyond required fields is retained in input, not validated by this version. No aggregate model ranking is produced.

Existing rights and licensing remain unchanged. See [rights notice](../RIGHTS_AND_LICENSING.md). No new open-source or commercial grant is made by this draft.
