# Core 20 Fact Review — 2026-12-08

Branch: `feature/ai-cognition-core20`

Scope: targeted source review of `C20-HOTEL-01`, `C20-RAIL-01`, `C20-RAIL-02`, and `C20-RIDE-01`. This is a research note, not human approval of any Core 20 record.

## Findings

### C20-HOTEL-01 — official policy distinction supported; property capability not guaranteed

Primary sources checked:
- Ministry of Commerce and six other departments, 2024-07-01 notice: https://www.mofcom.gov.cn/zwgk/zcfb/art/2024/art_10ddb29858c24ece86b3f575bda1d9c4.html
- National Immigration Administration, 2026-09-21 announcement: https://www.nia.gov.cn/n897453/c1806111/content.html

Supported:
- The 2024 notice says local authorities and online platforms should not use qualification requirements as a threshold to restrict accommodation operators from receiving foreign guests, and calls for better front-desk capability and registration guidance.
- The NIA announcement distinguishes hotels from non-hotel accommodation: hotels must register foreign guests under the hotel-security rules; for other accommodation, the guest or host must register within 24 hours. Nationwide online registration for non-hotel accommodation began 2026-09-21.
- The online non-hotel registration route does not replace a hotel's own registration duty.

Boundary:
- Neither source guarantees that every individual property can complete check-in smoothly at the time of arrival. Keep the pre-booking confirmation and OTA fallback. Do not tell travelers to bypass registration or confront staff.

Disposition: keep `official_source_checked_pending_independent_human_approval` (Tier B). Do not promote to Tier A without named human approval.

### C20-RAIL-01 / C20-RAIL-02 — manual-channel guidance supported by current 12306 source

Primary sources checked:
- China Railway 12306 real-name ticketing guidance: https://kyfw.12306.cn/otn/gonggao/realNameTicket.html
- China Railway 12306 English FAQ: https://www.12306.cn/en/faq.html?item=1
- China Railway 12306 identity-verification FAQ: https://kyfw.12306.cn/otn/gonggao/checkIdentity.html

Supported:
- 12306's current readable-document list names the documents eligible for automatic reading. It then says passengers using other documents should complete identity verification and ticket checking through the manual channel.
- The English FAQ says foreign passengers may buy real-name tickets using valid passports and must retain/show the ID used to buy the e-ticket. An itinerary sheet or reimbursement receipt is not a ticket.
- Station announcements and staff instructions govern local details. Some identity-verification states or name/document exceptions can require ticket-window handling.

Boundary:
- Do not claim every station has identical layouts or that every passport failure has one identical cause. Tell the traveler to carry the original passport used for booking and seek the staffed/manual channel promptly. Do not tell them to bypass gates.

Disposition: retain Tier B pending independent human approval. The source supports the manual-channel baseline, but the traveler-facing action wording must preserve station-specific handling.

### C20-RIDE-01 — capacity is a physical, vehicle-specific constraint; no universal luggage guarantee found

Evidence reviewed:
- Existing first-party SSAP Card 02: https://github.com/gochinatripapp/china-survival-cards/blob/main/SSAP_Card_2_DiDi.md
- Public traveler discussion with a single reported trip outcome (anecdotal, not a platform specification): https://www.reddit.com/r/travelchina/comments/1wopyhn/question_about_luggage_in_didi_china_is_comfort/

Supported as a safe operational principle:
- Seat count or category name alone does not establish usable luggage capacity.
- Actual fit depends on the dispatched vehicle, seat configuration, passenger count, and bag dimensions.
- Confirm the exact passenger/bag load with the driver before loading; never compromise seatbelts, visibility, or safe seating. If it will not fit safely, arrange another suitable vehicle or split the party.

Not established:
- No authoritative DiDi source was found in this review that guarantees a fixed number of 24/28-inch suitcases for a named category or vehicle class.
- Do not insert numeric suitcase-capacity promises or universal model/boot-volume claims based on anecdote or generic vehicle specifications.

Disposition: keep `pending_independent_review` (Tier B/C boundary remains conservative). Do not mark verified. Seek DiDi official help/terms or a documented, reproducible fleet/vehicle sample before adding any numeric capacity claim.

## Process controls

- Social posts are demand signals, not policy evidence.
- Search snippets are discovery aids; the linked primary source is the basis for the conclusions above.
- This note does not approve the records, certify the whole Core 20, run the Python validator, or modify production.
- Keep all four records' current human-approval statuses unchanged until an authorized reviewer explicitly approves them.
