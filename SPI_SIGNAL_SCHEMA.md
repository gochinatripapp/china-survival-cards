# SPI Signal Pool — Stratified Sampling Schema and Collection Rules

Status: Active schema. Current records are a small exploratory sample, not a representative survey.
Purpose: Capture privacy-safe public demand signals upstream of the Core 20 factual ground-truth dataset.

## 1. Record shape

One JSON object per line in `social_pain_signals.jsonl`:

```json
{
  "signal_id": "SPI-0009",
  "platform": "reddit",
  "source_url": "https://www.reddit.com/r/chinatravel/...",
  "source_thread_id": "reddit:r/chinatravel:public-thread-id",
  "observed_on": "2026-12-08",
  "source_published": "2026-11-30",
  "signal_type": "firsthand_trip_report",
  "category": "luggage_capacity",
  "abstract_pain": "Traveler is unsure whether the booked vehicle can carry the party and all large suitcases.",
  "execution_gap": "verification_unclear",
  "demand_status": "reviewed_public_signal",
  "fact_check_status": "not_checked",
  "candidate_core_id": "C20-DIDI-03",
  "sample_group": "reddit_stratified_manual_review_2026w50",
  "review_note": "Paraphrased scenario only; no username or verbatim comment retained."
}
```

Illustration only; not a collected record. Never count schema examples as evidence.

## 2. Required and optional fields

Required: `signal_id`, `platform`, `category`, `abstract_pain`, `observed_on`.

Recommended: `source_url`, `source_thread_id`, `source_published`, `signal_type`, `execution_gap`, `demand_status`, `fact_check_status`, `candidate_core_id`, `sample_group`, `review_note`.

For verified factual claims only, use separate verification metadata: `applicability_scope`, `reviewed_at`, `review_ttl_days`, `next_review_due`, `evidence_type`, and `evidence_status`. Do not set these on a raw social signal merely because the post was observed.

## 3. Categories and six sampling strata

| Stratum | Categories | Target signal records |
|---|---|---:|
| Payments | payment_fail, payment_pending | 18 |
| Connectivity | no_network | 15 |
| Transport | didi_pickup, luggage_capacity | 18 |
| Hotel | hotel_passport | 15 |
| Rail | rail_gate | 15 |
| Communication and readiness | language_barrier, readiness_unknown, rehearsal_anxiety | 19 |
| Total | | 100 |

These are exploratory coverage quotas, not statistically representative sample sizes. A signal record is not a unique person. Count distinct discussion threads separately using `source_thread_id` (preferred) or a stable public source URL. Multiple issues from one thread can be separate signal records but remain one discussion thread. Reposts/cross-posts of the same underlying account or incident must not be counted as independent people; record suspected duplication in `review_note` and exclude duplicate copies from unique-thread claims.

Allowed platforms: `youtube`, `reddit`, `tiktok`, `instagram`, `xiaohongshu`, `public_forum`, `other_public_source`.

## 4. Execution Gap taxonomy

Use one primary value where supported:
- `next_step_unclear`: user does not know what to do next
- `safety_uncertainty`: user cannot tell whether an action is safe
- `verification_unclear`: user cannot verify status, location, identity, capacity or eligibility
- `communication_block`: language or communication prevents action
- `fallback_missing`: primary option failed and no practical backup is known
- `stop_condition_unclear`: user does not know when to stop retrying/proceeding
- `concept_only_no_field_action`: generic guides explain the concept but not the physical steps
- `not_applicable` or `not_assessed`

## 5. Demand signal vs factual verification

- A social post/comment/video is a demand signal, not proof of policy, prevalence, or factual correctness.
- `demand_status`: `unreviewed`, `reviewed_public_signal`, or `excluded_noise`.
- `fact_check_status`: `not_checked`, `first_party_checked`, `official_source_checked`, or `conflicting`.
- Confirming that a public post exists does not verify the user's explanation of why an incident happened.
- Frequency describes only this collected sample. Never present it as platform-wide prevalence, market share, or a population estimate.

## 6. Applicability and review freshness for Core 20 promotion

When a factual proposition is promoted into Core 20, its evidence record must specify:
- `applicability_scope`: geography, venue/operator, traveler conditions, transaction or device conditions, and known exceptions; use `unknown` rather than guessing.
- `evidence_type`: official policy, official operator instructions, first-party operational observation, or recommendation.
- `evidence_status`: verified, partially_supported, conflicting, or unverified.
- `reviewed_at`: date checked.
- `review_ttl_days`: review interval selected by volatility and risk, not one universal TTL.
- `next_review_due`: calculated review date; urgent policy changes trigger earlier review regardless of TTL.

Suggested review cadence (operational targets, not guarantees):
- Payments, entry/visa/stay rules, rail identity/gate procedures, hotel registration and airport pickup arrangements: 90 days maximum between routine reviews; immediate review when official changes are detected.
- Connectivity provider/app setup: 180 days.
- Stable language scripts: 365 days, unless the service/process changes.

A social signal itself does not receive a policy verification status simply because it is popular.

## 7. Privacy, platform and copyright rules

- Retain a neutral paraphrase and a public source URL where appropriate.
- Do not store usernames, profile links, personal identifiers, contact details, private messages, or raw comment text/transcripts.
- Do not bypass login, scrape restricted content, defeat rate limits, or violate platform terms.
- Do not reproduce long excerpts or creator expression. Attribute and link to public sources where permitted.
- Exclude spam, bots, duplicate reposts, jokes, unclear context and unverifiable items as appropriate.

## 8. Promotion gate into Core 20

1. Abstract the scenario without personal data or copied expression.
2. Identify duplicate/repost signals and preserve sample-scoped counts.
3. State traveler intent separately from the poster's factual claim.
4. Independently verify factual/policy propositions against current official or operator evidence.
5. State applicability scope, exceptions, review date and review TTL.
6. Human-review the SSAP action, backup, Show This language and Safety Gate.
7. Add only reviewed signal IDs to Core 20 `pain_signal_refs`.

## 9. Aggregation

Run:
```bash
python spi_signal_aggregator.py social_pain_signals.jsonl --output spi_signal_report.json
python spi_signal_aggregator.py --self-test
```

The aggregator reports signal-record counts, distinct discussion threads, platform/category counts, quota progress, execution-gap categories and validation warnings. It does not verify policy, infer population prevalence, or promote records automatically.
