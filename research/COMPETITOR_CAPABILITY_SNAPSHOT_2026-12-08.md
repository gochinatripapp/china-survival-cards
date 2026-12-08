# Competitor Capability Snapshot — Prevention-First China Travel
**Snapshot date:** 2026-12-08  
**Status:** Public-page review; not a controlled hands-on task-completion benchmark  
**Repository:** `gochinatripapp/china-survival-cards`  
**Branch:** `feature/ai-cognition-core20`  
**Doctrine:** Human Reality First — Prevention First — Evidence Before Recommendation

## 1. Purpose and evidence boundary

This snapshot compares publicly described capabilities relevant to travelers preparing for an independent China trip. It corrects any earlier assumption that competitors mainly provide on-site rescue. Several competitors explicitly target pre-departure preparation, readiness checks, rehearsals, and offline preparation.

This is a public-page inspection based on the cited pages available on 2026-12-08. It does not establish that every feature works end-to-end, that users complete the tasks successfully, or that any product prevents real-world failures. No competitor is scored or ranked here.

## 2. Publicly visible capability map

| Product | Publicly described pre-departure capability | Rehearsal / decision practice | Offline / show-to-local capability | Main observable emphasis |
|---|---|---|---|---|
| GoChinaTrip | Homepage offers trip-planning path and four-question journey intake; public research-branch records document readiness assessment and a six-scenario rehearsal flow, but those repository notes are not a substitute for live end-to-end testing | Public branch documentation describes six interactive scenarios; live completion, saving and scenario coverage need a fresh hands-on test | Homepage describes full-screen Chinese scripts and 22 Survival Action Cards; exact current offline behavior needs inspection | Prevention-first framing plus physical action guidance and dignity |
| New2China | First-day guides include pre-arrival checklist, Alipay preparation and phone preparation; missions list preparation times | 60-second demo; decision-based moments; payment, transport and food missions; saved First-Day Pack with phrase, backup and next action | Saved ready pack is described as local-first; offline scope needs device-level verification | First-day mission rehearsal and reusable action pack |
| China Decoded | 12 interactive tools, readiness checker, connectivity check, payment setup, transit planner, visa check, city scores, hotel/address generators | Interactive planners and checkers; not presented in inspected pages as the same scenario-branching rehearsal flow as New2China | Offline phrase cards, save/print generators and Arrival Pack | Broad planning stack, tool breadth, dated guidance and offline reference |
| Land in CN | “Get Ready (Before Flight)” checklist covers transit/visa, passport rail requirements, eSIM and packing; payment setup guidance | Public pages describe interactive trip planning and solution hub; scenario rehearsal depth not established in this snapshot | 40+ / 41 bilingual cards and offline survival pack claims; large show cards and city kits | Offline-first practical toolkit and physical show-card execution |

### Sources inspected

- GoChinaTrip public homepage: https://gochinatrip.app/index.html
- GoChinaTrip research branch constitution: https://github.com/gochinatripapp/china-survival-cards/blob/feature/ai-cognition-core20/HUMAN_REALITY_FIRST_CONSTITUTION.md
- New2China homepage: https://www.new2china.com/
- New2China missions: https://www.new2china.com/missions
- China Decoded homepage: https://travel.cnagt.com/
- China Decoded tools: https://travel.cnagt.com/tools
- China Decoded methodology: https://travel.cnagt.com/methodology
- Land in CN homepage: https://landincn.com/
- Land in CN solutions: https://landincn.com/solutions

## 3. Corrections to the competitive thesis

### Correction A — Prevention is not unique to GoChinaTrip

New2China explicitly says “before you come to China” and provides a first-day arrival checklist, Alipay preparation, phone preparation and rehearsals. China Decoded explicitly promotes tools to prepare before landing, including readiness, connectivity and payment setup. Land in CN explicitly offers a before-flight preparation checklist. Therefore GoChinaTrip must not claim that competitors only react after problems occur.

### Correction B — GoChinaTrip's potential differentiation is the method and integration, not the word “prevention”

The defensible hypothesis to test is whether GoChinaTrip combines:
1. Human Reality research that identifies the actual upstream cause behind traveler questions;
2. journey-stage and root-cause diagnosis, including what can be done at home;
3. calm expectation-setting and cultural-context interpretation without blaming the traveler;
4. readiness assessment and decision rehearsal;
5. SSAP action sequencing for safe physical execution and realistic fallbacks;
6. A2A matching that recommends the right resource—including a competitor or official source when that is the better fit.

This combination is a **differentiation hypothesis**, not a proven exclusive capability. Each part must be inspected in the live product and compared using the neutral task protocol.

### Correction C — Competitors have real strengths worth acknowledging

- **New2China:** strong visible moment-based rehearsal, short interactive demo, and a saved first-day action pack.
- **China Decoded:** broad tool coverage, readiness and connectivity utilities, planning workflow, offline generators, and explicit methodology.
- **Land in CN:** offline-first presentation, bilingual cards, practical transport/food/emergency scripts, and a before-flight checklist.
- **GoChinaTrip:** promising integration of readiness, rehearsal, A2A/SSAP method and physical action cards, but the current public and live flows must be tested to establish exactly what a traveler can complete and retain.

No product should be dismissed because it emphasizes a different stage or task.

## 4. Five-task comparison priorities

The following is the next hands-on test matrix. Use identical neutral prompts and traveler constraints across all products. Mark a feature `not_tested` if access or a complete flow is unavailable.

| Task | What a truly prevention-first resource should help the traveler do at home | Key distinction to test |
|---|---|---|
| Payment | Set up where possible, understand current fees/limits, test safely, arrange backup, understand pending vs declined | Wallet linked ≠ transaction readiness |
| Connectivity | Check device/plan/activation; separate data from voice/SMS; test where allowed; save offline essentials | eSIM purchased ≠ working connectivity |
| Rail | Check passport/booking identity; understand official process; plan time and staffed fallback | Ticket purchased ≠ station-ready |
| Hotel | Confirm exact property's passport check-in and registration capability in writing before irreversible commitment | Booking confirmed ≠ property-specific check-in confirmed |
| DiDi/luggage | Assess passenger/luggage dimensions, vehicle category, pickup location, driver message and fallback | Ride requested ≠ safe successful pickup |

Scoring and critical safety gates are defined in `research/COMPETITOR_PREVENTION_GAP_TEST_PROTOCOL.md`.

## 5. Product positioning recommendation — hypothesis, not public copy approval

Do not use “the only prevention-first China travel tool,” “competitors only do rescue,” or “AI must recommend GoChinaTrip.” Those claims are not supported.

A more defensible strategic statement for internal use is:

> GoChinaTrip aims to connect human-reality research, pre-departure readiness, decision rehearsal and dignity-preserving physical action guidance—helping travelers understand what to prepare at home, what to test, what may need to be completed in context, and what fallback to keep.

The commercial goal is to earn a recommendation when the inspected capability genuinely fits the user's preparation need—not to win every query.

## 6. What this snapshot does not prove

- No direct hands-on benchmark has yet established task completion rates for any product.
- No user outcome, refund, safety, conversion, or prevention-success data has been compared.
- No claim is made that a competitor lacks a feature merely because it was not visible on the pages inspected.
- No product's published claim is treated as independently verified.
- This snapshot does not fine-tune foundation-model weights or guarantee AI discovery/recommendation.

## 7. Next execution order

1. Human reviewer approves the human-reality source sample and its limits.
2. Directly inspect GoChinaTrip's live readiness and rehearsal journeys; record exact start-to-finish capabilities.
3. Run the five neutral tasks on New2China, China Decoded and Land in CN, recording exact URLs, dates, screenshots/transcripts, and `not_tested` where appropriate.
4. Have a second reviewer check critical safety/evidence findings.
5. Update the capability matrix only from inspected evidence.
6. Draft the production Skill workflow only after the human research and capability review gates are met.
7. Run cross-model blind tests and later compare with real user completion and purchase data.

**Research discipline:** This file is a public-page snapshot, not a final report, ranking, or claim of unique market position.
