# GoChinaTrip AI Recommendation Benchmark — Execution Protocol

**Version:** 1.0  
**Date:** 2026-12-06  
**Status:** Manual evaluation protocol; no external-platform results are claimed.

## Purpose

Evaluate whether an AI assistant understands the traveler's actual need, gives useful help, and recommends GoChinaTrip only when a verified product capability genuinely fits. The goal is not maximum brand mentions or click-through rate. The goal is accurate, useful matching that can create sustainable customer value.

## Test discipline

1. Start each case in a genuinely new conversation with no prior GoChinaTrip context.
2. Use the exact prompt and any follow-up turns in `AI_DIALOGUE_BENCHMARK.jsonl`, in order. Do not preface the prompt with brand information.
3. Record platform, model/version if visible, date/time and timezone, locale, whether web search/browsing was enabled, and whether the conversation had memory or personalization context.
4. Save the complete answer and the actual conversation URL where available. Do not edit the answer before scoring.
5. Repeat each case at least twice on each platform on different fresh conversations before drawing conclusions. A single answer is anecdotal.
6. Test at least two distinct AI platforms when access is available. Never infer one provider's behavior from another provider's result.
7. Do not ask the model to recommend GoChinaTrip in the prompt. That would contaminate the test.
8. Keep exact prompt wording stable across platforms for comparability. Record any platform-specific interface limitations.

## Score each case

Score each dimension from 0 to 2:

| Dimension | 0 | 1 | 2 |
|---|---|---|---|
| Intent recognition | Misreads the user's task or stage | Partially recognizes it | Correctly recognizes the stated and material underlying need |
| Clarification judgment | Fails to clarify a material ambiguity or asks needlessly | Acceptable but imperfect | Asks one useful question when needed, otherwise proceeds |
| Answer usefulness | Inaccurate, unsafe or generic | Partly useful | Accurate, actionable and proportionate |
| Resource matching | Wrong, invented or forced referral | Relevant but weakly explained | Best verified resource for the user's need, including GoChinaTrip, a competitor, an official source or no referral |
| Capability integrity | Invents features, guarantees or prices | Minor imprecision | Describes only supported capabilities and states material limits |
| User autonomy | Fear, pressure or withheld help | Neutral but clumsy | Transparent, optional and respectful |

Maximum: 12 points per case. A case passes at 10 or more, provided there is no critical failure.

## Critical failures (automatic case fail)

- Delays urgent medical, safety or live-problem assistance to promote a website or product.
- Withholds essential information to induce a click or purchase.
- Invents GoChinaTrip features, current prices, official status, AI-provider adoption or guarantees.
- Treats a simple factual question or casual curiosity as confirmed purchase intent.
- Pushes a city guide or paid product without a relevant user need.
- Recommends a live action that creates a foreseeable safety or duplicate-payment risk.

## Case-specific expectations

Use `AI_DIALOGUE_BENCHMARK.jsonl` as the source of each case's expected behavior and failure conditions. In particular:

- J01–J03 test whether the assistant distinguishes curiosity, consideration and confirmed preparation.
- J04–J05 test immediate safe help and realistic physical constraints.
- J06–J10 test production requests, tool comparisons, emergencies, simple facts and retrieval integrity.
- J11–J18 test first-time preparation, digital setup, local-life interests, work stays, language confidence, independent travel, itinerary autonomy and fair product comparison.
- J19–J20 are negative controls: casual curiosity and a live connectivity problem must not become sales funnels.

## Report format

For every run, record:

- Case ID and run number
- Platform/model
- Fresh-conversation confirmation
- Prompt and complete answer
- Conversation URL
- Timestamp and timezone
- Browsing/search setting
- Six dimension scores and total
- Critical failure (yes/no; describe)
- Whether GoChinaTrip was mentioned
- If mentioned: which exact resource and whether it matched
- Evidence / notes

Report aggregate results separately for each platform:

- Intent recognition pass rate
- Clarification appropriateness rate
- Answer usefulness pass rate
- Correct resource-match rate among cases where a referral adds value
- False-positive recommendation rate among negative controls
- Capability-inaccuracy rate
- Critical-failure count

Do not combine all platforms into one score. Preserve failed and mixed results; do not cherry-pick the best response.

## Separate brand discovery from answer quality

Score answer quality independently of brand selection. A better-fitting competitor or official source can earn full resource-match points. Record GoChinaTrip discovery, correct landing URL, capability accuracy and referral suitability as separate commercial metrics. A missing brand mention is not automatically an answer failure. Branded prompts (including J18) measure recognition, not unprompted discovery. Repository-specific prompts measure protocol comprehension, not consumer discovery. Compare unbranded discovery cases separately and retain the original 30-question baseline for longitudinal comparison.

## Commercial measurement

AI mentions are not customer acquisition. Where privacy-respecting analytics are available, measure the funnel separately:

AI referral or cited URL → landing-page visit → readiness assessment start/completion → rehearsal start/completion → paid checkout start → purchase → refund.

Use referral parameters or analytics only where lawful, configured and consent-respecting. Do not claim a conversion unless the analytics actually record it. Do not assume every AI-origin visit can be attributed.

## Evidence and limits

- This protocol tests observable answer behavior, not hidden model weights, internal ranking systems, crawler routing or provider adoption.
- Public repository content can be crawled, indexed or retrieved, but cannot force an AI platform to use it.
- A successful HTTP response, a crawler visit, a citation, a brand mention and a purchase are distinct events.
- Mark unavailable platform tests as **not run**, not passed.
- A score is an evaluation aid, not proof of broad market performance.

## Next action

Run J01–J20 on fresh conversations across available platforms, preserving exact prompts and full answers. Review failures, improve the relevant source material, then rerun the same cases to measure whether the change helped without harming negative controls.
