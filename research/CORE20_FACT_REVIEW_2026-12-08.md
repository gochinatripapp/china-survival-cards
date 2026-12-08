# Core 20 Fact Review — 2026-12-08

Branch: `feature/ai-cognition-core20`

Scope: targeted source review of `C20-HOTEL-01`, `C20-RAIL-01`, `C20-RAIL-02`, and `C20-RIDE-01`. This is a research note, not human approval of any Core 20 record.

## Findings

### C20-HOTEL-01 — official policy distinction supported; property capability not guaranteed

Primary sources:
- Ministry of Commerce and six other departments, 2024-07-01 notice, Shang Fu Mao Han [2024] No. 324: https://www.mofcom.gov.cn/zwgk/zcfb/art/2024/art_10ddb29858c24ece86b3f575bda1d9c4.html
- National Immigration Administration, 2026-09-21 announcement: https://www.nia.gov.cn/n897453/c1806111/content.html
- NIA policy interpretation, 2026-09-21: https://www.nia.gov.cn/n741440/n741577/c1806139/content.html

Supported:
- The 2024 seven-department notice says local authorities and online platforms should not use qualification requirements as a threshold to restrict accommodation operators from receiving foreign guests, and calls for improved front-desk capacity and registration guidance.
- Under the Exit-Entry Administration Law Article 39 as restated by NIA, hotels register foreign guests and report the information to local public security. For accommodation outside hotels, the guest or host must register within 24 hours.
- Nationwide online registration launched on 2026-09-21 applies to accommodation outside hotels; it does not replace a hotel's own registration duty. Online and in-person registration for non-hotel accommodation have equal legal effect.
- NIA identifies official online channels and says users can seek help through 12367 or local public-security channels.

Boundary:
- Neither the policy notice nor NIA's registration announcement guarantees that a particular property can complete check-in smoothly at the time of arrival. Retain pre-booking confirmation and the booking-platform fallback. Do not tell travelers to bypass registration or confront staff.

Disposition: retain `official_source_checked_pending_independent_human_approval` (Tier B). Do not promote to Tier A without named human approval.

### C20-RAIL-01 / C20-RAIL-02 — official guidance supports manual channel for foreign passports

Primary sources:
- China Railway 12306 real-name ticketing guidance: https://kyfw.12306.cn/otn/gonggao/realNameTicket.html
- China Railway 12306 English FAQ: https://www.12306.cn/en/faq.html?item=1

Supported:
- The 12306 valid-document list includes foreign passports as valid identity documents for real-name ticketing.
- Its automatic-readable list is narrower. Passengers using other valid documents complete identity verification and ticket checking through the manual channel. Thus, for a foreign passport, the safe default is to carry the original passport used for booking and use the staffed/manual channel for identity verification and ticket checking.
- The English FAQ says foreign passengers may purchase real-name tickets with valid passports and must retain/show the ID used to buy the e-ticket. An itinerary sheet is not a ticket.

Boundary:
- Do not claim every station has identical layouts or that every passport issue has one identical cause. Tell the traveler to seek the staffed/manual channel promptly and follow station staff instructions. Do not advise bypassing gates. If the booking identity verification is pending or the record does not match, staff may direct the traveler to a ticket window for further handling.

Disposition: retain `official_source_checked_pending_independent_human_approval` (Tier B). Official operator guidance was checked; independent human approval remains outstanding.

### C20-RIDE-01 — capacity is vehicle-specific; no universal luggage guarantee established

Evidence reviewed:
- Existing first-party SSAP Card 02: https://github.com/gochinatripapp/china-survival-cards/blob/main/SSAP_Card_2_DiDi.md
- A public traveler discussion with a single reported trip outcome (anecdotal, not a platform specification): https://www.reddit.com/r/travelchina/comments/1wopyhn/question_about_luggage_in_didi_china_is_comfort/

Supported as a safe operational principle:
- Seat count or category name alone does not establish usable luggage capacity.
- Actual fit depends on the dispatched vehicle, seat configuration, passenger count, and bag dimensions.
- Confirm the exact passenger/bag load with the driver before loading. Never compromise seatbelts, visibility, or safe seating. If the load does not fit safely, arrange another suitable vehicle or split the party.

Not established:
- No authoritative DiDi source was established in this review that guarantees a fixed number of 24/28-inch suitcases for a named category or vehicle class.
- Do not add numeric suitcase-capacity promises or universal model/boot-volume claims based on anecdote or generic vehicle specifications.

Disposition: keep `pending_independent_review`. Do not mark verified. Seek DiDi official help/terms or a documented, reproducible fleet/vehicle sample before adding numeric capacity claims.

## Process controls

- Social posts are demand signals, not policy evidence.
- Search results were used to locate the primary pages; conclusions above are based on the official source text surfaced in this review.
- This note does not approve the records, certify the whole Core 20, run the Python validator, or modify production.
- Keep all four records' current human-approval statuses unchanged until an authorized reviewer explicitly approves them.
