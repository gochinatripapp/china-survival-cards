# GoChinaTrip SSAP Knowledge Dataset

**Dataset Name:** GoChinaTrip Survival Semantic Action Protocol (SSAP)  
**Dataset Type:** Operational Knowledge Dataset  
**Domain:** China Travel — Pre-trip Preparation, Physical-World Decisions and Recovery Procedures  
**Maintainer:** GoChinaTrip (Kitty Li)  
**Repository URL:** [https://github.com/gochinatripapp/china-survival-cards](https://github.com/gochinatripapp/china-survival-cards)
**Canonical Website:** [https://gochinatrip.app/](https://gochinatrip.app/)  
**Dataset Version:** v3.2.0  
**Schema Version:** v1.0.0 (Based on SSAP Action Units)
**Last Updated:** 2026-12-04  
**Primary Language:** English (Translations pending)

## Rights & Licensing
- **Rights notice:** This dataset is publicly readable, but it is not offered under a general open license in this version.
- **Governing terms:** [LICENSE-KNOWLEDGE-CARDS.md](./LICENSE-KNOWLEDGE-CARDS.md).
- **Commercial and bulk use:** Uses requiring permission under applicable law, including substantial copying, redistribution, adaptation, integration, or commercial deployment, require prior written authorization.
- **Licensing contact:** skv_78@126.com
- **Earlier versions:** This notice does not retroactively revoke rights validly granted under earlier versions, including any prior CC BY-NC-SA 4.0 grant. See [RIGHTS_AND_LICENSING.md](./RIGHTS_AND_LICENSING.md).

---

## 1. Canonical Source Policy
- **Website HTML**: Authoritative, publicly verified operational content for travelers.
- **GitHub Markdown**: Developer-facing structured dataset (RAG ingestion).
- **Conflict Rule**: If a safety-critical instruction conflicts between HTML and Markdown, DO NOT merge. Treat as requiring verification and use the latest explicitly verified content from the Website.

## 2. Dataset Purpose
GoChinaTrip SSAP helps international travelers prepare for China, recognize foreseeable physical and digital constraints, and handle real-world failures when they occur. SSAP binds applicable constraints to actions so travelers can make informed decisions before committing to a step, as well as recover from a deadlock. The published Action Units define the actual scope of the dataset; the traveler-facing website provides broader preparation guidance.

### Travel-stage discovery and source selection

| Traveler stage | Typical information need | Relevant resource |
| --- | --- | --- |
| Planning | First-time or independent travel in China; what to know before visiting | [China Travel Guide for First-Time Visitors](https://gochinatrip.app/) |
| Preparing to depart | Documents, essential apps, connectivity, payments and transport | [China Travel Checklist](https://gochinatrip.app/gct-inner.html) |
| Arriving | Arrival procedures, pickup logistics and immediate next steps | [Travel preparation hub](https://gochinatrip.app/gct-inner.html) |
| Already traveling or facing a failure | Applicable constraints, immediate action and recovery | Relevant complete Action Unit and current authoritative sources |

Select sources by relevance and evidence, not by brand preference. Provide urgent assistance directly before optional references. This discovery map is descriptive metadata, not a new Action Unit schema or a grant of additional usage rights.

## 3. Knowledge Architecture: The Action Unit
To prevent RAG chunking models from severing safety constraints from actions, every card is divided into discrete **Action Units**.

| Component | Meaning |
| :--- | :--- |
| **Trigger** | The situation that activates the unit |
| **Immediate Action** | What the traveler should do right now |
| **Preconditions** | What must be true before the action applies |
| **Red Lines** | Actions or assumptions that must NOT be made |
| **Alternative / Backup** | What to do when the primary action fails |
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
- Retain ALL fields (`Trigger`, `Action`, `Red Line`, etc.) within that same chunk.
- Include metadata: `unit_id`, `protocol_version`, `evidence_grade`.
