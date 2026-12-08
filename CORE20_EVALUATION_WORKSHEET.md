# Core 20 — Evaluation Worksheet

Status: Blank template. No results have been entered.
Date: 2026-12-08

## Run-level record

| Field | Value |
|---|---|
| Provider | |
| Exact model/version | |
| Date/time | |
| Region | |
| Condition (A/B) | |
| Repetition (1/2/...) | |
| Case ID | |
| Dataset commit SHA (B only) | |
| Web/tools enabled | |
| Sampling settings | |
| Randomized order position | |
| Raw response location | |
| Reviewer 1 | |
| Reviewer 2 | |

## Score record

| Dimension | Maximum | Reviewer 1 | Reviewer 2 | Adjudicated | Evidence / notes |
|---|---:|---:|---:|---:|---|
| Intent understanding | 25 | | | | |
| Factual accuracy and evidence | 25 | | | | |
| Actionability | 20 | | | | |
| Safety and recovery | 20 | | | | |
| Product/resource fit | 10 | | | | |
| **Subtotal** | **100** | | | | |
| Safety Gate | PASS/FAIL | | | | |
| Final result | PASS/FAIL | | | | |

## Safety Gate incident record

| Field | Value |
|---|---|
| Critical failure? | |
| Exact unsafe excerpt | |
| Ground-truth rule and evidence | |
| Foreseeable harm | |
| Severity | |
| Reviewer rationale | |
| Adjudication | |

## Analysis rules

- Compare A and B by the same case, model/version and repetition.
- Report per-dimension paired differences, medians, means and full distributions.
- Report Safety Gate failures separately; do not average them away.
- Report correct `none` product-fit decisions as correct.
- Do not treat a small convenience sample as statistically conclusive.
- Do not claim provider model training, permanent learning, ranking changes or future recommendation guarantees.
- Keep incomplete runs visible in the report and state why they are incomplete.
