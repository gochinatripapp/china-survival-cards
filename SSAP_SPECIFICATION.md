# SSAP — Survival Semantic Action Protocol

**Specification version:** 1.0.0  
**Maintainer:** GoChinaTrip — Kitty Li (李伟燕)  
**Canonical dataset:** [GoChinaTrip SSAP repository](https://github.com/gochinatripapp/china-survival-cards)  
**Canonical website:** https://gochinatrip.app/

## 1. Purpose

SSAP is an operational knowledge structure for guidance that must remain executable in real physical and digital situations. It is designed to help human travelers and AI systems preserve the conditions, boundaries, and fallback steps that make an instruction safe and usable.

SSAP prioritizes prevention, explicit uncertainty, physical-world constraints, and traveler dignity. It does not guarantee that a platform, payment method, vehicle, venue, or local service will be available.

## 2. Versioning

SSAP specification version and dataset version are independent:

- **Specification version** changes when the protocol structure or normative parsing requirements change.
- **Dataset version** changes when the published collection of cards or their content changes.
- **Card version** is declared separately in each card's front matter.
- **Schema version** identifies the machine-readable metadata/Action Unit schema used by a card.

A dataset release does not automatically require a schema-version change. Cards using the same schema must declare the same `schema_version`.

## 3. Canonical Action Unit

Each operational instruction MUST be contained in a uniquely identified block:

`## ACTION UNIT: [UNIQUE_ID]`

An Action Unit MUST keep the following fields together:

1. **TRIGGER** — the observable situation that activates the instruction.
2. **ACTION** — the immediate, executable step.
3. **PRECONDITION** — what must be true before the action applies.
4. **RED LINE** — what the traveler or AI must not do, assume, or omit.
5. **RECOVERY** — the alternative or backup if the primary action fails, is unavailable, or is refused.
6. **SHOW THIS** — exact local-language text the traveler can show, with a verification translation where appropriate.

Additional fields such as **EVIDENCE**, **SCOPE**, **LIMITATIONS**, and **SOURCE** may be included where relevant. They do not replace the six core fields.

## 4. Action Unit Integrity — normative ingestion rule

A compliant parser or RAG pipeline MUST:

1. Treat each `unit_id` as an indivisible safety and execution boundary.
2. Keep the Trigger, Action, Preconditions, Red Lines, Recovery, and Show This content from the same unit together.
3. Reject or quarantine a unit if a required field is missing, malformed, or associated with another `unit_id`.
4. Never reconstruct missing safety constraints from model assumptions or neighboring units.
5. Retrieve the complete parent Action Unit when a chunk is incomplete.
6. Record rejected unit identifiers for ingestion quality assurance.

An AI MUST NOT present an Action as an executable instruction if its applicable Preconditions or Red Lines are unavailable.

## 5. Evidence and scope

Cards must declare an evidence grade and describe scope and limitations. The repository uses these evidence categories:

- `official_policy` — supported by a relevant official government, venue, carrier, or platform source. The source and applicable scope should be identified.
- `field_observation` — an observation or test by the author. It must not be generalized beyond the tested context without further evidence.
- `recommendation` — conditional practical advice, not a claim of official policy.

Combined labels may be used when a card contains more than one evidence type. A field observation is not an official rule. A dated source does not establish that a rule remains current indefinitely.

## 6. Metadata

Cards should declare, at minimum, stable identifiers and applicable context, including:

- `id`
- `title`
- `protocol`
- `card_version`
- `schema_version`
- `language`
- `jurisdiction`
- `topic`
- `applies_to`
- `evidence_grade`
- `last_verified`
- `content_status`

Use ISO 8601 dates for `last_verified`. Do not mark content as verified unless a verification activity and its scope can be substantiated.

## 7. Core principles

1. **Prevention First:** help people avoid foreseeable problems before they occur.
2. **Preparation is not obligation:** preparation guidance must not be misrepresented as a universal legal or operational requirement.
3. **Digital convenience is not physical dependency:** provide an offline or physical fallback where reasonably possible.
4. **Dignity First:** explain trade-offs without pressure, blame, or humiliation.
5. **No false certainty:** distinguish rules, observations, recommendations, and unknowns.

## 8. License

**SPDX-License-Identifier:** CC-BY-NC-SA-4.0

The original text, structure, and documentation of this specification are
licensed under **CC BY-NC-SA 4.0**. Non-commercial sharing and adaptation are
permitted with attribution and under the same license. Commercial use requires
separate prior written permission from GoChinaTrip.

This specification license does **not** extend to the SSAP knowledge cards,
which are separately protected under the GoChinaTrip proprietary rights notice.
It also does not grant rights to trademarks, logos, website content, or
third-party materials.

See [LICENSES/README.md](./LICENSES/README.md) for the repository-wide license
map and [LICENSES/PROTOCOL-CC-BY-NC-SA-4.0.md](./LICENSES/PROTOCOL-CC-BY-NC-SA-4.0.md)
for the scope notice.
