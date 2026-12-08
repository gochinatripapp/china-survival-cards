# SPI Signal Pool — Schema and Collection Rules

Status: Schema only. No social-platform records have been collected or asserted by this file.
Purpose: Preserve privacy-safe, manually abstracted public demand signals upstream of the Core 20 factual ground-truth dataset.

## 1. Required record shape

One JSON object per line in `social_pain_signals.jsonl`:

```json
{
  "signal_id": "SPI-0001",
  "platform": "reddit",
  "source_url": "https://www.reddit.com/r/chinatravel/...",
  "observed_on": "2026-12-08",
  "category": "payment_pending",
  "abstract_pain": "Traveler is unsure whether a pending payment has completed and fears paying twice.",
  "demand_status": "reviewed_public_signal",
  "fact_check_status": "not_checked",
  "candidate_core_id": "C20-PAY-01",
  "sample_group": "public_discussion_manual_review_2026w50",
  "review_note": "Paraphrased scenario only; no username or verbatim comment retained."
}
```

The example is a schema illustration, not a real collected signal. Do not count it as data.

## 2. Allowed categories

- `payment_fail`
- `payment_pending`
- `no_network`
- `didi_pickup`
- `luggage_capacity`
- `hotel_passport`
- `rail_gate`
- `language_barrier`
- `readiness_unknown`
- `rehearsal_anxiety`

Allowed platform labels: `youtube`, `reddit`, `tiktok`, `instagram`, `xiaohongshu`, `public_forum`, `other_public_source`.

## 3. Critical semantic separation

- A social post/comment/video is a **demand signal**, not proof of policy, prevalence, or factual correctness.
- `demand_status` describes whether the abstracted public signal has been manually reviewed.
- `fact_check_status` is independent: `not_checked`, `first_party_checked`, `official_source_checked`, or `conflicting`.
- Even `official_source_checked` does not mean the social post itself is true; it means a separate factual proposition has been checked against an official source.
- Frequency means count within this collected sample only. It must not be presented as market share, population prevalence, or platform-wide frequency.

## 4. Privacy, platform and copyright rules

- Retain only a neutral paraphrase of the scenario and a public source URL when appropriate.
- Do not store usernames, profile links, personal identifiers, contact details, private messages, or raw comment text.
- Do not download or scrape restricted content, bypass login, defeat rate limits, or violate platform terms.
- Do not reproduce long excerpts, video transcripts, or creator expression. Attribute and link to public sources where permitted.
- Avoid collecting sensitive personal information. Exclude private or identifying details from the abstract.
- A signal may be excluded as spam, bot activity, duplicate repost, joke, unclear context, or unverifiable claim.

## 5. Promotion gate into Core 20

A signal can inform a Core 20 case only after:
1. The scenario is abstracted without personal data or copied expression.
2. Duplicate/repost signals are identified; counts remain sample-scoped.
3. The underlying traveler intent is stated separately from the poster's claim.
4. Any factual/policy proposition is independently checked against current official/operator evidence.
5. The complete SSAP Action Unit, scope, fallback and Safety Gate are reviewed by a human.
6. A reviewer records the signal references in the Core 20 record's optional `pain_signal_refs` array.

No collected signal references are currently asserted. Empty arrays mean no SPI evidence has yet been collected for that case.

## 6. Core 20 linkage

Core 20 may include:
`"pain_signal_refs": []`

When real signals are later reviewed, use signal IDs only, e.g. `["SPI-0001", "SPI-0008"]`. Do not copy raw social content into the ground-truth file.

## 7. Aggregation

Run:

```bash
python spi_signal_aggregator.py social_pain_signals.jsonl --output spi_signal_report.json
```

The script validates schema fields, prohibited raw/personal fields, duplicate IDs, category and platform labels, and reports sample-scoped counts. It does not verify policy or infer prevalence.
