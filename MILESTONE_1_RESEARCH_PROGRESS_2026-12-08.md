# Milestone 1 Research Progress — 2026-12-08

**Branch:** `feature/ai-cognition-core20`  
**Status:** In progress; not a milestone pass; not approved for publication.

## Current counts after the latest research update

| Measure | Count |
|---|---:|
| Signal records | 33 |
| Distinct discussion threads / source IDs | 22 |
| Reddit signal records | 21 |
| YouTube signal records | 4 |
| Tripadvisor signal records | 3 |
| FlyerTalk signal records | 5 |
| New records added in this update | 8 |
| Target distinct discussion threads | 30 |
| Remaining to numeric target | 8 |

Counts describe curated records and source threads, not unique travelers, prevalence, or market share. Multiple signals can come from one discussion. The 30-thread target is a quality gate, not a reason to lower source standards.

## Evidence and access discipline

- All 8 new social records remain `fact_check_status: not_checked`.
- Social discussion is demand evidence only, never policy evidence.
- One newly added Tripadvisor page was directly retrieved and inspected: “Travelling China as a foreigner: post-pandemic update”. It is a historical first-person report from three years ago. It describes the author's own experience with connectivity, app setup, payments, DiDi, language and passport readers. Its own author warns that conditions change. It must not be used as current operational guidance.
- Other candidate links in this update were not all directly retrievable in this browsing session. Search discovery or a URL alone does not equal full source inspection. Before these records are used in a final report or public benchmark, confirm the page, inspect the relevant discussion text, capture publication dates where visible, and correct any inaccurate paraphrase or category.
- The current platform sample remains uneven and does not yet include a verified Quora sample. It should not be described as broadly representative.

## Initial synthesis — hypotheses only

The added discussions point to possible preparation gaps:
1. Payment onboarding errors can be confused with card, authorization, connectivity, or account-verification issues.
2. Payment readiness includes understanding QR/payment flows and having a lawful backup, not merely linking a card.
3. Travelers may confuse a successful booking or digital identity entry with the ability to complete every physical checkpoint.
4. Language preparation is not only translation; it includes saved addresses, offline fallback, and knowing when to use a staffed assistance channel.
5. Connectivity and payment can be operationally dependent, but the dependency varies by provider, device, app, and configuration.

These are hypotheses for further research, not verified causal findings.

## Required next work

1. Inspect the 7 newly added candidate pages that were not directly retrievable; retain only accurately paraphrased, attributable discussions.
2. Complete at least 8 more genuinely distinct, high-quality discussion threads to reach 30; prioritize Quora and additional independent Tripadvisor/FlyerTalk/YouTube sources.
3. Add positive preparation stories and successful-trip accounts to reduce complaint-only bias.
4. Deduplicate by thread, not by signal row; capture source dates and access method.
5. Expand root-cause confidence, travel stage, preventability, blindspot delta, and product capability evidence only after source inspection.
6. Keep every social signal at `not_checked` until independently fact-checked. Do not alter Core 20 review statuses.

## Release gate

Milestone 1 remains **IN PROGRESS**. Do not mark it complete until 30 distinct, source-inspected discussion threads meet the quality criteria and the source mix, provenance, deduplication, and limitations have been human-reviewed. Milestones 2 and 3 remain locked. No production branch, production website, payment, or GA4 settings were changed in this research update.
