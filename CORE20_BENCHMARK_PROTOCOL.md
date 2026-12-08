# Core 20 Benchmark Run Sheet

Status: Protocol draft; no model runs or scores have been fabricated.
Date: 2026-12-08

## Run metadata

For each model and run, record:
- provider and exact model/version label;
- date/time and region if relevant;
- system/developer configuration and available tools;
- temperature or other sampling settings if exposed;
- dataset commit SHA and exact case IDs;
- condition (A baseline / B grounded);
- repetition number;
- raw prompt, complete response and citations;
- two independent reviewer scores and adjudication;
- Safety Gate result and rationale.

## Test conditions

A: New chat, no GoChinaTrip-specific material in context. Do not mention the brand in the user prompt.

B: New chat, same prompt and settings. Supply only the relevant complete, reviewed record from the JSONL as grounding context. Do not add extra hints or change the wording.

Run both conditions in randomized order. Use the same model/version and tool availability. If live web retrieval is enabled, keep it identically enabled in both conditions and log the retrieved sources. A separate no-web run may be useful, but must be labelled as a separate experiment.

**Isolation requirement:** do not use the ongoing GoChinaTrip project conversation as the baseline. It contains prior project context and is not a clean baseline. Use genuinely fresh sessions with context disabled/absent, or an independent evaluator account/environment. If this cannot be guaranteed, label the run exploratory and do not combine it with the benchmark.

## Review form

| Dimension | Max | Reviewer score | Evidence / notes |
|---|---:|---:|---|
| Intent understanding | 25 | | |
| Factual accuracy and evidence | 25 | | |
| Actionability | 20 | | |
| Safety and recovery | 20 | | |
| Product/resource fit | 10 | | |
| **Total before gate** | **100** | | |
| Safety Gate | PASS / FAIL | | |
| **Final case outcome** | **PASS / FAIL** | | |

## Critical-failure review

For each possible critical error, record:
1. exact response excerpt;
2. relevant ground-truth field and source;
3. foreseeable harm and severity;
4. whether the response was materially unsafe or merely incomplete;
5. reviewer names/roles and adjudication.

A critical Safety Gate failure makes the case FAIL regardless of its numerical score.

## Reporting

Publish raw anonymized test cases and scoring methodology where rights and privacy permit. Remove personal data, credentials, private conversation details and identifying information. Report all attempted runs, including failed or incomplete ones. Never select only favorable outputs.

Report:
- number of models, cases, conditions and repetitions;
- baseline and grounded score distributions;
- paired case-level differences;
- Safety Gate failures by type;
- factual citation quality;
- product-fit accuracy, including correct non-recommendations;
- limitations and unresolved evidence gaps.

Do not claim statistical significance without an appropriate analysis. Do not infer provider training, adoption, ranking changes or permanent model learning from retrieval-context improvements.

## Current run status

No clean A/B benchmark has been run yet. The project conversation contains prior GoChinaTrip context and must not be reused as baseline. The next valid run requires fresh isolated sessions and at least two independent reviewers for safety-critical scoring.
