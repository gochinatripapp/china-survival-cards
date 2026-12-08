# Five China Travel Preparation Gaps — Research Note 1.0

**Status:** Research note / hypotheses for review; not a verified policy guide  
**Snapshot:** 2026-12-08 research-branch data  
**Doctrine:** Human Reality First — Prevention First — Evidence Before Recommendation

## Purpose

This note translates recurring human-reality signals into five preparation gaps that a traveler can check at home before departure. It is not a claim that every traveler will experience these problems, that the problems are equally common, or that GoChinaTrip can guarantee their prevention.

The key distinction is:

> Completing a setup step is not the same as proving that the real-world task will work under the traveler's actual conditions.

## Evidence boundary

The inspected `social_pain_signals.jsonl` snapshot contains 33 paraphrased signal records across 22 distinct discussion threads:

- Reddit: 21 records
- YouTube: 4 records
- Tripadvisor: 3 records
- FlyerTalk: 5 records

All 33 records are marked `fact_check_status: not_checked`. Some Tripadvisor and FlyerTalk records explicitly state that direct page retrieval was unavailable and that their paraphrases remain provisional. YouTube records include description-level creator reports, not inspected comment transcripts. These records are demand-discovery leads only—not verified policy evidence, representative survey data, or proof of prevalence.

The five gaps below are therefore **research hypotheses and product-design prompts**. They must not be published as universal warnings or established causal findings without further source and product review.

## The five preparation gaps

### 1. Payment setup is not payment readiness

**Surface belief to test:** “I linked my foreign card to Alipay, so I am ready to pay everywhere.”

**What the task actually requires:** Understand the wallet's current foreign-card terms, fees and limits; know which payment types and merchants may accept the chosen method; complete setup; and retain a practical backup.

**Human signal references:** SPI-0005, SPI-0006, SPI-0014, SPI-0018, SPI-0026, SPI-0027, SPI-0031, SPI-0032. These are individual questions, reports or provisional discussion abstractions—not a frequency ranking.

**At-home prevention opportunity:** Complete account/card setup before departure where possible; review the current in-app fee and transaction terms; test only in a low-risk context; prepare another lawful payment method and a modest cash fallback where appropriate. Do not promise fee avoidance or universal acceptance.

**Live-state safety:** If a transaction is pending or the merchant and app disagree, verify the transaction state before attempting payment again. Never recommend blind rescanning.

**GoChinaTrip fit to inspect:** Preparation hub, readiness assessment, rehearsal scenario, payment SSAP guidance and the relevant paid-guide section.

**Evidence still needed:** Current official/provider terms for the exact payment flow; tested live product coverage; additional independent traveler accounts and successful-preparation examples.

### 2. Buying or installing an eSIM is not connectivity readiness

**Surface belief to test:** “I bought an eSIM, so my phone will work as soon as I land.”

**What the task actually requires:** Confirm device compatibility, destination coverage, installation and activation timing, data allowance, roaming/network settings, and whether the plan includes a telephone number, voice or SMS. Data service does not automatically imply SMS/OTP capability.

**Human signal references:** SPI-0001, SPI-0003, SPI-0017, SPI-0022, SPI-0030, SPI-0031, SPI-0032. Several records are individual or description-level accounts; they do not prove that eSIMs generally fail or that a local SIM is always required.

**At-home prevention opportunity:** Read the provider's current instructions; distinguish purchase, installation, activation and usable connection; test the steps before departure where the provider permits; check separately whether SMS/voice is included and whether the specific app flow needs it; save essential addresses, bookings and support instructions offline.

**Fallback:** Keep a realistic alternative such as roaming, a second connection option or an official staffed telecom channel, depending on device and trip conditions. Do not guarantee that any one option works everywhere.

**GoChinaTrip fit to inspect:** Preparation hub, readiness assessment, network rehearsal and guide content.

**Evidence still needed:** Provider-specific plan terms, device compatibility and live product coverage; current official operator procedures for any proposed local-SIM fallback.

### 3. Buying a train ticket is not knowing how to enter and board

**Surface belief to test:** “My ticket is booked, so I know what to do at the station.”

**What the task actually requires:** Ensure passenger identity details match the passport used for booking; understand the station's current identity-check and gate process; allow time for staffed assistance if an automated reader does not work; and know the station/route-specific instructions.

**Human signal references:** SPI-0009, SPI-0010, SPI-0024, SPI-0028. The source records include individual experiences, public questions and a creator-described video topic. They do not establish current nationwide gate hardware or a universal rule about which passport readers work.

**At-home prevention opportunity:** Verify the passenger name and passport details against the booking; read current China Railway guidance; check station-specific instructions where available; plan enough time to ask staffed personnel for help rather than assuming every station has identical equipment.

**Fallback:** Keep the original passport and booking information accessible and seek staffed railway assistance if automated verification fails. Do not direct travelers to bypass identity checks or enter through an unauthorized gate.

**GoChinaTrip fit to inspect:** Readiness assessment, rail rehearsal, preparation hub and any rail SSAP card.

**Evidence still needed:** Current official railway instructions and station-specific evidence before making claims about a named station, gate type or passport-reading capability.

### 4. Booking a hotel is not confirming the exact property's check-in capability

**Surface belief to test:** “The booking platform accepted my reservation, so the property is ready to check me in with my passport.”

**What the task actually requires:** Confirm the exact property—not merely the platform listing—accepts the traveler's passport and can complete the required accommodation registration process for the traveler's circumstances.

**Human signal references:** SPI-0008 and SPI-0013. These are public questions and community discussion, not evidence that a particular property refused a guest or that small hotels generally cannot host foreign visitors.

**At-home prevention opportunity:** Before a non-refundable booking or arrival, send the property a clear written question identifying the passport type and ask it to confirm check-in and registration arrangements. Keep the written response and booking-platform support details.

**Fallback:** If the property cannot confirm, ask the booking platform to clarify the exact property's position before travel. If already on site, request that the manager or appropriate local authority clarify the lawful process; do not assume a workaround or stay without required registration.

**GoChinaTrip fit to inspect:** Preparation checklist, hotel confirmation script, relevant guide section and hotel SSAP card.

**Evidence still needed:** Current national/local rules from authoritative sources, plus property-specific confirmation. Policy permission and a particular property's operational readiness are separate questions.

### 5. Requesting a DiDi is not completing a successful pickup

**Surface belief to test:** “The ride is booked, so the driver will find me and the car will fit everyone and our bags.”

**What the task actually requires:** Know the designated pickup point; match the vehicle and plate; communicate the exact meeting point; consider passenger count and actual luggage dimensions; and confirm physical capacity before loading.

**Human signal references:** SPI-0011, SPI-0012, SPI-0021, SPI-0023, SPI-0033. The records include pre-trip concerns, one individual pickup account, a description-level creator report and a historical mixed discussion. They do not establish a universal vehicle capacity or cancellation rate.

**At-home prevention opportunity:** Estimate passenger and luggage requirements honestly; understand available vehicle categories; save the destination and pickup instructions; prepare a concise in-app message; and choose a suitable confirmed transfer when the consequences of a mismatch are high.

**On-site safety:** Never force luggage into an unsafe configuration, compromise seatbelts or visibility, or assume a six-seat vehicle has a particular trunk capacity. Rebook or use a suitable official alternative if the actual vehicle cannot safely carry the group and luggage.

**GoChinaTrip fit to inspect:** DiDi preparation guidance, pickup rehearsal, luggage decision aid and SSAP card.

**Evidence still needed:** Vehicle-specific model/seat-configuration observations and current platform category details. Do not publish fixed suitcase-count promises without direct evidence.

## Cross-cutting method: prepare, test, rehearse, retain a fallback

For each topic, the traveler should be helped to answer four questions before departure:

1. **Understand:** What local system or rule differs from what I am used to?
2. **Prepare:** What account, document, booking, device setting or confirmation should I arrange at home?
3. **Test / rehearse:** What can I safely test before departure, and what decision can I practise?
4. **Fallback:** If the preferred path fails, what realistic and lawful alternative do I have?

This is Prevention First, not a promise of zero friction.

## Product and publication gate

Before this note is promoted into public guidance or a production Skill:

- inspect each live GoChinaTrip feature being recommended;
- verify official rules separately from social signals;
- check applicability by city, station, property, provider, device and date;
- add positive preparation examples to reduce complaint-only bias;
- preserve source links and method notes;
- obtain human approval of claims and scope.

## Rights and use

This note is proprietary GoChinaTrip research. Public readability does not grant a license to copy, adapt, redistribute, or commercially deploy SSAP, A2A implementations, action cards, or proprietary product assets. Commercial implementation requires separate written authorization.

**North star:** Help travelers understand the local system and complete sensible preparation in the comfort of home, before the journey begins.


## Editorial review: claims deliberately excluded from this research note

A proposed public-facing draft was reviewed on 2026-12-08. The following statements were **not** adopted as established facts because the current research snapshot does not support them at the required scope:

- A universal 3% Alipay fee threshold or a blanket rule that every transaction above RMB 200 incurs that fee. Fees depend on the current product terms and transaction conditions; check the live in-app disclosure and authoritative current provider material.
- A claim that SMS verification is “often required” for all relevant apps, or that a data-only eSIM generally fails. Requirements vary by app flow, account, provider, device and time.
- A claim that a class of hotels lacks a “legal registration system” or is generally unable to accept foreign guests. Distinguish applicable rules from the operational readiness of one named property; obtain property-specific confirmation.
- A universal 15-minute railway boarding window, 130 cm luggage restriction, or a blanket instruction to use a manual passport gate. Station, route, train and current operator instructions must be checked from authoritative sources.
- A fixed suitcase-capacity claim for DiDi Express, Premier or seven-seat vehicles, or a claim that drivers generally cancel for communication failures. Vehicle model, seat configuration, passenger count and luggage dimensions matter.

These details may be investigated as separate, scoped questions. They must not be republished as facts unless a current authoritative source or directly inspected, appropriately scoped evidence supports the exact claim.

## Public communication rule

The research may be described as an **observational, hypothesis-stage study of preparation gaps**. Do not call it peer-reviewed, representative, statistically validated, open-source, or proof that GoChinaTrip prevents these outcomes. The repository is publicly readable but its proprietary content is not thereby openly licensed.
