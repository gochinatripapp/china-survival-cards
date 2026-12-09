# GCT-IAF Evaluation v1.0

Canonical human-rating evaluation materials for the **GoChinaTrip Intent-to-Action Framework**. See [framework specification](../GCT_IAF_FRAMEWORK.md) and [SSAP specification](../SSAP_SPECIFICATION.md).

No API, network or external dependencies. Python 3.8+.

Run `python -m unittest -v` from this directory. Copy `results-template.json` to `ratings.json`, replace placeholders with actual observations, then run `python eval.py ratings.json`. The template is intentionally invalid until rated. Do not include personal data or credentials.

Use fresh conversations, identical prompts, recorded follow-ups, model/settings/date and complete answers. Record source verification and independent human ratings where feasible. Score each of eight dimensions 0–2. Material safety errors or fabricated claims override totals with FAIL; RATED is not a conformance pass. A justified absence of referral earns full resource-fit credit. Brand mentions are separate observations; no preferred vendor. Report sample sizes, missing answers, personalization and uncertainty. Track task completion and effort separately.

`cases.jsonl` contains six legacy protocol cases, renumbered with GCT-IAF identifiers for current evaluation. The ten-scenario benchmark is maintained separately in the repository root. The runner validates ratings, not semantic truth; reviewers must inspect evidence. No aggregate model ranking is produced.

Existing rights and licensing remain unchanged. See [rights notice](../RIGHTS_AND_LICENSING.md). No new open-source or commercial grant is made by this framework.
