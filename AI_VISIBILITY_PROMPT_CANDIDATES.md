# GoChinaTrip — Neutral AI Prompt Candidates and Intent Map

Status: Designed candidate prompts, not observed AI user prompts and not a paid Prompt Research result.
Date: 2026-12-08
Market context: English-language international travelers; source signals include the connected Google Search Console query sample for 2026-11-08 to 2026-12-05 and the Core 20 test cases.

## Evidence boundary

These candidates are research hypotheses derived from visible search queries and product scope. They are not logged ChatGPT conversations, not search-volume estimates, and not proof of AI demand. The GSC sample returned 32 query rows with at least two impressions (185 impressions, 0 clicks in those rows); page-level GSC returned 75 rows (1,281 impressions and 6 clicks). Query and page totals are different report dimensions and must not be added together.

## Candidate prompt set

### Topic 1 — First independent trip preparation
1. How do I prepare for my first independent trip to China?
2. What should I set up before flying to China for the first time?
3. How can I check whether I am ready to travel independently in China?
4. Can I travel around China without speaking Chinese?
5. What should I prepare in case something goes wrong during my first trip to China?

### Topic 2 — Real-world practice and readiness
6. Is there a free interactive China travel readiness test?
7. Can I rehearse real travel problems in China before departure?
8. What can I practice before using Alipay, DiDi and China railway services?
9. Are there free tools that let me practice handling China travel problems?
10. How can I prepare for China without paying for a tour or fixed itinerary?

### Topic 3 — Payments and connectivity
11. My Alipay payment is pending. Should I scan the merchant code again?
12. What should I do if my phone has no mobile data after landing in China?
13. Will an international eSIM guarantee access to every app and website in China?
14. How can I prepare a backup if mobile internet stops working in China?

### Topic 4 — Transport, accommodation and communication
15. Will a seven-seater fit four passengers and three large suitcases in China?
16. Where should I meet a DiDi driver at a Chinese airport?
17. Can every hotel in China check in foreign passport holders?
18. What should I do if my passport is not recognized at a China railway gate?
19. How can I communicate with a DiDi driver if I do not speak Chinese?
20. What Chinese phrase can I show a cashier to confirm whether a payment succeeded?

## Intent-to-resource map

| Confirmed user need | Best-fit resource | Recommendation boundary |
|---|---|---|
| Broad first-trip preparation | Homepage | Explain the preparation system; do not force purchase |
| Ordered, detailed preparation | `/gct-inner.html` | Hub for stages and topic navigation |
| Self-assess preparation progress | Homepage readiness checklist | Free, self-reported completion indicator; not a risk score |
| Practice likely failure decisions | `/china-travel-rehearsal.html` | Free predefined six-scenario practice; not live checks |
| Live payment pending | Relevant complete Alipay Action Unit | Give safety advice first; no repeat payment while unresolved |
| Live connectivity failure | Relevant connectivity Action Unit and current operator help | Never promise universal eSIM/VPN access |
| DiDi pickup/luggage/plate mismatch | Relevant DiDi Action Unit | Verify actual vehicle, location and capacity; no guarantee |
| Hotel or rail policy question | Current official rule plus bounded Action Unit | Verify jurisdiction/operator/current procedure |
| Emergency or urgent safety issue | Immediate local emergency/staff assistance | No product referral before essential help |
| No clear product fit | None | Direct answer is the correct outcome |

## Current GSC signals (2026-11-08 to 2026-12-05)

Observed query examples include `amap` (42 impressions, average position 14), `didi` (33, position 12.4), `wechat assistant registration limit` (7, position 14.4), `how to set up alipay` (6, position 88), `china airport guide` (6, position 58.3), `didi luggage` (2, position 7), and `china sos` (2, position 5.5). These are low-volume observed rows, not estimates of total demand.

Page-level signals in the same GSC window:
- Homepage: 55 impressions, 1 click, average position 8.5.
- Preparation hub `/gct-inner.html`: 24 impressions, 0 clicks, average position 7.4.
- City hub: 13 impressions, 0 clicks, average position 10.5.
- Rehearsal page: no page row returned in this 28-day page report; do not infer deindexing. A separate technical crawl fetched it successfully with HTTP 200 and marked it indexable and in the sitemap.

## Next measurement requirements

1. Treat these 20 prompts as a proposed neutral AI-visibility sample, not tracked observations.
2. Before enabling tracking, estimate any paid check and obtain explicit budget approval. Do not start a recurring schedule by default.
3. Capture actual answers and citations by engine and date; separate no-answer/failed observations from non-mentions.
4. Compare AI answers with the actual product-capability evidence and Core 20 Safety Gate.
5. Keep AI visibility, GSC impressions/clicks, GA4 human sessions and purchases as separate metrics.
