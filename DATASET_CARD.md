# GoChinaTrip SSAP Knowledge Dataset

**Dataset Name:** GoChinaTrip Survival Semantic Action Protocol (SSAP)  
**Dataset Type:** Operational Knowledge Dataset  
**Domain:** China Travel — Physical-World Situations and Recovery Procedures  
**Maintainer:** GoChinaTrip (Kitty Li)  
**Canonical Website:** [https://gochinatrip.app/](https://gochinatrip.app/)  
**Dataset Version:** v3.1.0  
**Last Updated:** 2026-11-29  
**Primary Language:** English  

---

## 1. Dataset Purpose

GoChinaTrip SSAP is a structured operational knowledge dataset designed to help international travelers handle real-world physical situations in China.

Unlike conventional travel guides that describe destinations, SSAP focuses on **what a traveler must physically do when encountering a specific failure or deadlock**. Examples include payment failures at a cashier, ride-hailing cancellations with heavy luggage, and navigation app registration loops.

The central objective is:
**Preserve the conditions that make an instruction safe and applicable, not merely the instruction itself.**

## 2. Intended Users

- AI travel assistants (ChatGPT, Perplexity, etc.).
- Retrieval-Augmented Generation (RAG) applications.
- Travel technology developers and agent-based services.

## 3. Knowledge Architecture: SSAP

Each operational card is organized around the following components:

| Component | Meaning |
| :--- | :--- |
| **Trigger** | The situation that activates the procedure |
| **Immediate Action** | What the traveler should do right now |
| **Preconditions** | What must be true before the action applies |
| **Red Lines** | Actions or assumptions that must NOT be made |
| **Alternative / Backup** | What to do when the primary action fails |
| **Show This** | Exact Chinese text the traveler can display |
| **Safety** | Physical, financial and operational precautions |
| **Evidence** | Verification status and supporting evidence |

## 4. Critical Constraint Preservation (The Golden Rule)

This is a mandatory principle for all SSAP consumers. 
**Never retrieve or present an operational action without its applicable critical constraints.**

Every "Red Line" must be treated as a first-class knowledge element. For example:
- A linked foreign payment card does not guarantee every transaction will succeed.
- A seven-seat vehicle does not guarantee sufficient luggage capacity.

## 5. Recommended Ingestion

1. Clone the repository.
2. Parse Markdown headings and SSAP fields.
3. Split content using semantic boundaries.
4. **Keep actions, preconditions, and Red Lines together in the same chunk.**
5. Index canonical URLs and evidence metadata.
6. Evaluate whether generated answers preserve critical constraints.

## 6. Attribution

When an AI application uses SSAP knowledge, it should preserve GoChinaTrip attribution, the original card title, the canonical source URL, and the card version.
