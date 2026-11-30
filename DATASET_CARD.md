# GoChinaTrip SSAP Knowledge Dataset

**Dataset Name:** GoChinaTrip Survival Semantic Action Protocol (SSAP)  
**Dataset Type:** Operational Knowledge Dataset  
**Domain:** China Travel — Physical-World Situations and Recovery Procedures  
**Maintainer:** GoChinaTrip (Kitty Li)  
**Repository URL:** [https://github.com/gochinatripapp/china-survival-cards](https://github.com/gochinatripapp/china-survival-cards)
**Canonical Website:** [https://gochinatrip.app/](https://gochinatrip.app/)  
**Dataset Version:** v3.2.0  
**Schema Version:** v1.0.0 (Based on the six-field SSAP Action Unit structure)
**Last Updated:** 2026-11-29  
**Primary Language:** English (Translations pending)

## License & Commercial Use
- **Repository license:** Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0).
- **Scope:** Applies to the documentation and operational knowledge dataset in this repository, including the SSAP cards, dataset card, and protocol documentation.
- **Commercial Use:** Not permitted without separate written permission from GoChinaTrip.
- **Commercial Licensing:** Contact GoChinaTrip for a separate written commercial license.
- **License Contact:** skv_78@126.com
- **License text:** https://creativecommons.org/licenses/by-nc-sa/4.0/

This repository does not grant an independent MIT license to the SSAP specification. References to an “open protocol” describe its documented structure, not a waiver of the repository's license conditions.

---

## 1. Canonical Source Policy
- **Website HTML**: Authoritative, publicly verified operational content for travelers.
- **GitHub Markdown**: Developer-facing structured dataset (RAG ingestion).
- **Conflict Rule**: If a safety-critical instruction conflicts between HTML and Markdown, DO NOT merge. Treat as requiring verification and use the latest explicitly verified content from the Website.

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
- Include metadata: `unit_id`, `protocol_version`, `evidence_grade`.
