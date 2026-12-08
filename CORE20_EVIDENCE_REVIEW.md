# Core 20 — Evidence Review and Acceptance Status

Review date: 2026-12-08
Branch: `feature/ai-cognition-core20`
Dataset: `china_travel_cognition_ground_truth.jsonl`
Status: Draft research asset; not merged to main; not a public claim of universal travel rules.

## Evidence review summary

20 records are present and individually parse as JSONL. The following status counts describe evidence maturity, not model scores:

| Evidence status | Records | Interpretation |
|---|---:|---|
| Official rule verified with scope | 2 | NIA accommodation-registration responsibility and scope |
| Official operator guidance verified | 2 | 12306 e-ticket identity-document and gate guidance |
| Official procedure verified with scope | 2 | Local SIM application procedure; Beijing airport-specific SIM options |
| Official real-name ticketing rule; correction procedure unverified | 1 | Identity details must be accurate; exact mismatch correction route still requires confirmation |
| Official emergency numbers verified; general assistance practical | 1 | Government-listed 110/119/120; station-specific assistance not established |
| Partially supported by first-party project card | 10 | Existing SSAP operational recommendations; not independent official verification |
| Claim not verified; no universal guarantee | 1 | International eSIM access claims not established by reviewed sources |
| Practical recommendation; station-specific verification required | 1 | Underground signal-loss scenario; no universal station procedure established |

## Official sources opened and checked

1. National Immigration Administration, Notice No. 7 of 2026, published 2026-09-21:
   https://en.nia.gov.cn/n147418/n147468/c237295/content.html
   - Hotels submit foreign guests' accommodation registration information to local public-security organs.
   - For non-hotel accommodation, the foreigner or host must register within 24 hours.
   - Nationwide online registration for non-hotel accommodation began 2026-09-21.
   - This does not establish that every individual property can accommodate every foreign guest.

2. China Railway 12306 English FAQ:
   https://www.12306.cn/en/faq.html?item=1
   - Foreign passengers may purchase real-name tickets with valid passports.
   - For e-tickets, passengers must retain and show the valid ID used to purchase the ticket for station check-in/out and boarding.
   - An itinerary sheet or reimbursement receipt is not a ticket.
   - The railway FAQ says detailed identity verification and check-in procedures are subject to station announcements.

3. Government of China — Guide to Working and Living in China:
   https://english.www.gov.cn/2025special/bizexpatsinchina2025
   - Hotel accommodation registration and non-hotel 24-hour registration overview.
   - General SIM, mobile-payment and foreign bank-card guidance.
   - Emergency numbers listed: 110 police, 119 fire, 120 medical first aid.
   - This is general guidance; it does not settle every provider, merchant, hotel or station-specific question.

4. Tianjin Communications Administration — Guidelines for Foreign Nationals in China on Applying for Telephone SIM Card Services, published 2026-04-14:
   https://tjca.miit.gov.cn/bsfw/bszn/art/2026/art_4cdc69ee883e409990033d44b49e0fab.html
   - Foreign nationals may apply in person at telecom operator self-operated service halls using passport or Foreign Permanent Resident ID.
   - The guidance specifies a device supporting 5G or VoLTE.
   - Rates are subject to operator terms. This is local administrative guidance and must not be represented as a universal eSIM or roaming guarantee.

5. Beijing municipal guide to purchasing SIM cards:
   https://english.beijing.gov.cn/quickguideservices/purchasingsimcards/
   - Lists SIM application/collection options at Beijing Capital and Daxing airports.
   - Service hours and availability may vary. These are Beijing-specific arrangements, not a nationwide promise.

6. Existing GoChinaTrip SSAP Card 01 and Card 02:
   - https://github.com/gochinatripapp/china-survival-cards/blob/main/SSAP_Card_1_Alipay.md
   - https://github.com/gochinatripapp/china-survival-cards/blob/main/SSAP_Card_2_DiDi.md
   - These support descriptions of the project's own operational recommendations. Their field-observation evidence grade does not convert them into independent official rules.

## Important corrections and limits

- Do not confuse the 24-hour non-hotel accommodation registration duty with hotel registration, which the NIA notice assigns to hotels.
- Do not claim that every hotel accepts every foreign guest. Confirm the specific property's capability and booking conditions.
- Do not claim that a paper ticket is universally required for an e-ticket; keep the valid original ID used for purchase and follow station announcements.
- Do not claim a universal process for correcting a passport/name mismatch; the precise correction route remains to be verified.
- Do not promise international eSIMs bypass all network restrictions or make every app/site work.
- Do not generalize Beijing airport SIM counters to all Chinese airports.
- Do not present a first-party SSAP field observation as official policy.
- Do not claim an Alipay pending payment procedure is an official Alipay support rule. It is the project's safety-oriented action recommendation; verify transaction state with the app, issuer and merchant before any further payment.

## Remaining evidence work

1. Obtain a current official Alipay help source specifically addressing pending/processing transaction status, if one is publicly available.
2. Confirm official guidance for correcting foreign-passport real-name railway booking mismatches.
3. Identify reliable, current sources for international eSIM roaming/routing and service restrictions; assess providers individually rather than asserting a universal rule.
4. Collect official airport/station information for connectivity help only when a named airport/station is in scope.
5. Add source publication/update date and exact supporting excerpts to each record where possible.
6. Have a second reviewer check every Chinese phrase and critical safety boundary.

## Acceptance status

- JSONL structure: 20 records; machine-parse check passed on initial draft.
- Official evidence: partially added; record-level statuses identify what is and is not verified.
- SSAP mapping: mapped to existing Card 01 / Card 02 where applicable.
- Safety Gate: defined; requires human adjudication.
- A/B model runs: NOT RUN.
- Baseline scores: NONE.
- Grounded scores: NONE.
- AI-provider training or persistent learning: NOT established.
- Public article publication: NOT approved until the relevant records pass evidence and safety review.
- Production website: unchanged.
