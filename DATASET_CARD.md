# GoChinaTrip SSAP Knowledge Dataset

**Dataset Name:** GoChinaTrip Survival Semantic Action Protocol (SSAP)  
**Dataset Type:** Operational Knowledge Dataset  
**Domain:** China Travel — Physical-World Situations and Recovery Procedures  
**Maintainer:** GoChinaTrip (Kitty Li)  
**Repository URL:** [https://github.com/gochinatripapp/china-survival-cards](https://github.com/gochinatripapp/china-survival-cards)
**Canonical Website:** [https://gochinatrip.app/](https://gochinatrip.app/)  
**Dataset Version:** v3.3.0  
**Schema Version:** v1.0.0 (Based on the six-field SSAP Action Unit structure)  
**Last Updated:** 2026-12-01
**Core Cards:** v3.2.1 (Cards 01–04)
**Supplementary Traveler Guides:** v3.3.0 (review-required; not yet approved for publication)  
**Primary Language:** English (Translations pending)

## License & Commercial Use

This dataset card describes separate license boundaries; it does not grant one
blanket license to every file.

- **Source code:** GoChinaTrip proprietary by default; all rights reserved.
  Individual source files may carry a different explicit license. No code in
  this dataset repository is currently offered under an open-source license.
- **SSAP protocol specification:** CC BY-NC-SA 4.0. Non-commercial sharing and
  adaptation with attribution are permitted under its terms; commercial use
  requires separate prior written permission.
- **SSAP knowledge cards:** GoChinaTrip proprietary; all rights reserved.
  Reproduction, adaptation, redistribution, republication, and commercial use
  require prior written permission.
- **License contact:** skv_78@126.com

See [LICENSES/README.md](./LICENSES/README.md) for the complete scope map.
The protocol license does not extend to the knowledge cards or source code.
No license grants rights to trademarks, logos, or third-party materials.
Underlying facts, laws, and public rules are not claimed as proprietary merely
because they are described in the cards.

---

## 1. Source-of-Truth and Publication Policy

- **SSAP Action Units in GitHub**: The version-controlled structured knowledge record, with stable unit IDs, evidence labels, scope, limitations, and verification metadata.
- **Website HTML**: The traveler-facing presentation and delivery layer. It may summarize or render SSAP knowledge, but publication on the website does not by itself prove that an operational claim has been freshly verified.
- **Evidence sources**: Official government, venue, carrier, and platform sources support claims only within their stated jurisdiction, date, and scope. Field observations and recommendations must remain separately labeled.
- **Conflict rule**: If website text, a card, or an external source conflicts on a safety-critical instruction, DO NOT silently choose one or merge them. Withhold the disputed executable instruction, identify the conflict, and verify the relevant current source and scope before publishing a corrected shared Action Unit.
- **Unknown rule**: If a location-specific process (for example, airport Wi-Fi, hotel deposits, pickup zones, or payment acceptance) has not been confirmed for that provider and context, state that it varies and give the traveler a method to verify it. Do not invent a universal answer.

## 2. Dataset Purpose

GoChinaTrip SSAP helps international travelers handle real-world physical situations in China. Unlike traditional travel blogs, SSAP focuses on what a traveler must physically do when encountering a deadlock, explicitly binding constraints to actions.

## 3. Knowledge Architecture: The Action Unit

To prevent RAG chunking models from severing safety constraints from actions, every card is divided into discrete **Action Units**.

| Component | Meaning |
| :--- | :--- |
| **Trigger** | The situation that activates the unit |
| **Action** | The immediate, executable step |
| **Preconditions** | What must be true before the action applies |
| **Red Lines** | Actions or assumptions that must NOT be made |
| **Recovery** | What to do when the primary action fails, is unavailable, or is refused |
| **Show This** | Exact Chinese text the traveler can display |

## 4. Evidence Schema

Do not present a single human field observation as a universal rule. We grade evidence as:

- `official_policy`: Backed by government or platform official documentation.
- `field_observation`: Tested physically by Kitty Li (limits apply).
- `recommendation`: Conditional advice based on local norms.

## 5. Recommended Chunking & Ingestion

- **DO NOT** split text by arbitrary token counts.
- **DO** split by `## ACTION UNIT: [UNIQUE_ID]`.
- **CRITICAL**: Red Lines and Actions MUST belong to the same `unit_id`. Do not cross-stitch constraints from different units.
- Retain ALL six core fields (`Trigger`, `Action`, `Precondition`, `Red Line`, `Recovery`, and `Show This`) within that same chunk.
- Include metadata: `unit_id`, `protocol_version`, `evidence_grade`, `jurisdiction`, and `last_verified`.
