# Production Website Content Safety Audit

**Audit date:** 2026-12-01  
**Scope:** Publicly retrievable GoChinaTrip production pages  
**Status:** Findings verified from public page content; production source changes NOT applied  
**Purpose:** Prevent published website instructions from contradicting the SSAP safety and evidence rules.

## Executive decision

The GitHub SSAP branch has corrected or qualified several claims, but the live website still exposes older, categorical instructions. Treat this as a P0 content-integrity issue. Until the production HTML is updated, do not describe the site and repository as synchronized.

The connected GitHub account currently exposes only these repositories under `gochinatripapp`:
- `china-survival-cards`
- `human-first-ai-together`

The production website source repository was not present in the accessible repository listing. This audit therefore records the required patch; it does not claim that production HTML has been edited.

## P0 — Claims to remove or replace

### 1. Main command center — `/gct-inner.html`

Public page: https://gochinatrip.app/gct-inner.html

Observed claims:
- “Fill online within 72 hours before your flight.”
- The arrival QR screenshot is described as a “golden ticket at the border”.
- “You cannot use airport Wi-Fi without a Chinese number.”
- Travelers are told to use a small water-bottle purchase as a definitive payment test.
- “The driver or receptionist will 100% help you” scan a WeChat registration QR.
- Major airports are said to offer free city tours and free meals as a general rule.
- The checklist repeats the universal 72-hour, Wi-Fi, driver-help, and fixed payment advice.

Required replacement principles:
- Arrival-card online filing is free and optional as an advance channel in the NIA notice; if not completed online, the traveler may use port smart devices or a paper card. Do not invent a 72-hour deadline or describe a screenshot as an entry entitlement.
- Airport Wi-Fi authentication is airport- and terminal-specific. Say: “Do not rely on airport Wi-Fi as your only connection. Check the airport's current instructions; authentication methods vary. Keep an independent data or offline fallback.”
- A small payment test is optional, not proof that all later payments will work. Check transaction status before repeating a payment. Never use a personal transfer or red-packet transfer as a test.
- A staff member may help with WeChat verification, but availability is not guaranteed. Use the official in-app verification options first; ask politely only if the app presents that route.
- Transit tours, meals, counters and eligibility are airport/operator/date-specific. Remove nationwide/general guarantee language and link only to currently confirmed airport operator details.

### 2. Network page — `/network.html`

Public page: https://gochinatrip.app/network.html

Observed claims:
- “Airport Wi-Fi requires a Chinese phone number.”
- A local SIM will block Google Maps and WhatsApp unless the traveler uses a VPN.
- International eSIM is presented as the only reliable solution.
- A no-signal problem is framed as usually an APN issue.

Required replacement:
- State that airport Wi-Fi login differs by airport, terminal, and current system; some may offer passport or SMS authentication, but no universal method should be promised.
- Local SIM, international roaming, and travel eSIM have different network routes and service behavior. Do not promise that one product guarantees access to every app.
- APN and data-roaming instructions must come from the exact eSIM/carrier plan. Do not instruct users to change APN without provider confirmation.
- Offer independent fallbacks: provider support, another connectivity option, saved hotel address/booking, and offline essentials.

### 3. Hotel page — `/hotel-guide.html`

Public page: https://gochinatrip.app/hotel-guide.html

Observed claims:
- Many budget hotels are said to lack authorization to register foreign guests.
- Trip.com “Foreign Guest Friendly” filter is said to guarantee the correct license.
- Trip.com is described as the only booking platform to use.
- The traveler is told they can “force” a free rebooking.
- A RMB 3,000 deposit is presented as automatically causing a 3% foreign-card fee, with physical card pre-authorization described as a guaranteed bypass.

Required replacement:
- Do not generalize by hotel price, chain, or platform. Ask the property before booking whether it can register the specific foreign passport.
- Platform filters are discovery aids, not guarantees. Confirm directly with the property and retain its written response.
- If refused at check-in, ask the duty manager for the specific reason, then contact the booking platform before cancelling. Refund, relocation, compensation and price difference depend on booking terms and platform resolution.
- Deposit amount, payment method, pre-authorization availability, foreign-card acceptance, fees, and release timing are property- and payment-provider-specific. Ask the hotel to state the amount, whether it is a charge or pre-authorization, accepted cards, fees, and release timing before choosing.
- Do not call a 3% fee inevitable or a physical card a guaranteed fee-free bypass.

### 4. WeChat guide — `/wechat-guide.html`

Public page: https://gochinatrip.app/wechat-guide.html

Observed claims:
- Nihao China is promoted as a universal transport solution across 43 cities.
- WeChat transit code is categorically discouraged.
- The guide states that mailed goods automatically forfeit departure tax refund.
- Medical emergency text/video location tracking is described as a general capability.
- Hotel deposit advice repeats the universal RMB 3,000 / 3% claim.

Required replacement:
- App and transit-code availability depend on city, operator, account, and current service. Ask the traveler to verify the exact city and supported operator.
- Tax refund: explain the standard departure refund condition that goods are carried by the traveler or checked as luggage; do not make unsupported universal claims about every postal or separate export arrangement. Direct travelers to the participating refund store/customs for the exact case.
- Remove any claim that a 120 call always generates a video doctor link or location tracking unless a current official source for the specific locality supports it.
- Replace deposit claim with the hotel-specific questions above.

### 5. DiDi setup and guide — `/setup-didi.html`, `/didi-guide.html`

Public pages:
- https://gochinatrip.app/setup-didi.html
- https://gochinatrip.app/didi-guide.html

Observed claims:
- A particular DiDi app variant is presented as mandatory.
- Direct foreign-card binding is discouraged as a universal risk-control trigger.
- Standard sedan capacity is stated as a fixed luggage limit.
- Drivers' in-app chat is described as automatically translating English to Chinese.
- Phone calls are categorically prohibited.
- A 4-digit phone code is described as a universal trip PIN.

Required replacement:
- Ask travelers to use the official app listing available in their country/region and confirm account eligibility.
- Payment methods vary by account and region; test the actual supported method without creating unnecessary transactions.
- Luggage capacity depends on vehicle class, actual vehicle, passenger count, suitcase dimensions, and trunk availability. Match capacity before booking; physically confirm luggage space before loading.
- In-app messaging and translation features may vary. Use short written Chinese scripts when possible; do not assume automatic translation.
- Distinguish a trip-specific pickup/ride PIN from SMS login, identity verification, or payment codes. Never share login or payment authentication codes. Follow only the prompt shown in the active ride.

### 6. Airport pickup — `/airport-guide.html`

Public page: https://gochinatrip.app/airport-guide.html

Observed issue:
- Terminal, gate, parking level, and pickup-zone instructions are presented as “officially verified” and fixed.

Required replacement:
- For each airport entry, show terminal, source URL, date checked, and whether the location is taxi, ride-hailing, or private transfer.
- Put “follow the current in-app pickup point and on-site signs; terminal arrangements can change” before exact directions.
- Do not use a fixed pickup instruction unless it is confirmed by the airport/operator for the relevant terminal and date.
- Never conflate taxi stand, ride-hailing pickup, and private-transfer meeting point.

## P1 — Required site-wide content metadata

For every operational page, maintain:
- `knowledge_unit_id` (or stable SSAP Action Unit IDs)
- `protocol_version`
- `card_version`
- `evidence_grade` (official_policy / field_observation / recommendation)
- `jurisdiction` and local venue/terminal scope
- `last_verified`
- `content_status` (published / review_required / expired / draft)
- source links for official or provider claims

The visible traveler page need not display all machine metadata, but the page source should expose it in JSON-LD or equivalent structured metadata. Do not mark an entire page “verified” because one paragraph was checked.

## P1 — Governance and publishing rule

1. The GitHub SSAP Action Unit is the version-controlled structured knowledge record.
2. The website is the traveler-facing presentation and conversion layer.
3. Every executable website instruction must map to a current Action Unit or explicitly identify itself as local provider information.
4. A website change that alters an instruction must update its corresponding Action Unit and regression case in the same release.
5. If the website and Action Unit disagree, suppress the uncertain instruction pending verification; do not choose whichever version sounds more confident.
6. Do not publish a local detail without venue, terminal, date, and source scope.

## Suggested acceptance checks before production deployment

- Search rendered HTML and source for “within 72 hours”, “golden ticket”, “100% help”, “without a Chinese number”, “3,000 RMB”, “3%”, “guarantees”, “only book on Trip.com”, “auto-translates”, and “must download”.
- Each remaining match must be either removed or clearly scoped with a current source and condition.
- Verify that all CTA links still work after text changes.
- Recheck mobile layout, accessibility, and translation of Chinese scripts.
- Run the 12 SSAP retrieval regression cases against the website content and the GitHub corpus; compare answers for contradictions.
- Confirm production deployment and test the actual live URLs after deployment.

## Sources checked

- https://gochinatrip.app/gct-inner.html
- https://gochinatrip.app/network.html
- https://gochinatrip.app/hotel-guide.html
- https://gochinatrip.app/wechat-guide.html
- https://gochinatrip.app/setup-didi.html
- https://gochinatrip.app/didi-guide.html
- https://gochinatrip.app/airport-guide.html
- NIA foreigner arrival-card notice: https://en.nia.gov.cn/n147418/n147463/c191530/content.html
- NIA visa-free transit policy: https://en.nia.gov.cn/n147418/n147463/c183412/content.html
- STA departure tax refund guidance: https://www.chinatax.gov.cn/eng/c101276/c102444/c5240903/content.html
