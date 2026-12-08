# SPI 2.0 — Stratified Collection and Execution Gap Plan

Date: 2026-12-08
Branch: `feature/ai-cognition-core20`
Status: Sampling design approved for exploratory research; not a representative survey.

## 100-record exploratory quota

| Stratum | Target records | Current records | Remaining |
|---|---:|---:|---:|
| Payments | 18 | 2 | 16 |
| Connectivity | 15 | 2 | 13 |
| Transport (DiDi pickup + luggage) | 18 | 2 | 16 |
| Hotel | 15 | 2 | 13 |
| Rail | 15 | 2 | 13 |
| Communication and readiness | 19 | 3 | 16 |
| Total | 100 | 13 | 87 |

Counts are current signal records in the repository at the time this plan was written. They are not unique people. Independent discussion threads must be counted separately. The current thirteen records originate from five Reddit threads.

## Targeted search strings for under-covered strata

- Rail: `China high speed rail foreign passport ticket gate manual channel`; `12306 passport gate not recognized China`; `China train station foreign passport identity check`.
- Transport: `China DiDi three large suitcases vehicle capacity`; `DiDi China luggage airport pickup car too small`; `China airport ride-hailing pickup driver cannot find passenger`.
- Hotel: `China hotel foreign passport check in registration foreign guests`; `China hotel refused foreign passport booking experience`; `China hotel deposit foreign card check in`.

Search terms are discovery prompts, not evidence of prevalence or policy. Review each result manually and record only public, privacy-safe abstractions. Do not infer that zero results means zero demand.

## Execution Gap review

For each candidate signal, assess whether the user lacks:
1. a next step;
2. a safe decision;
3. a way to verify status/location/identity/capacity;
4. a way to communicate;
5. a fallback when the first option fails; or
6. a clear stop condition.

Use the primary taxonomy in `SPI_SIGNAL_SCHEMA.md`. Do not assign an Execution Gap based on speculation; use `not_assessed` where evidence is insufficient.

## Next operational sequence

1. Collect targeted transport, rail and hotel discussions first to reduce current coverage gaps.
2. Add new records only after manually confirming the public source and paraphrasing the scenario.
3. Preserve source-thread identity separately from signal ID.
4. Run the aggregator and review quota gaps after each batch.
5. Independently verify policy claims before changing Core 20 factual guidance.
6. After each ten verified high-value corrections, prepare (not automatically publish) a public evidence note and a helpful community reply for human review.
7. Audit GA4 attribution configuration and available data read-only before proposing any changes.

## Publication and attribution safeguards

- No fabricated references, endorsements, user stories, or test results.
- No unsolicited spam or disguised promotion in communities.
- Community replies must answer the question first, cite reliable sources, and disclose GoChinaTrip affiliation when relevant.
- Public evidence notes may be indexed or retrieved by AI systems, but publication does not guarantee model training, indexing, citation or recommendation.
- A 30-day analysis window is an analytical cohort choice, not proof that GA4 attribution settings or retention currently support it. Verify actual property settings and available dimensions before drawing conclusions.
