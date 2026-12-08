# YouTube Cross-Platform Research — 2026-12-08

Branch: `feature/ai-cognition-core20`
Status: Search plan and access limitation log. No direct YouTube video or comment was successfully inspected in this pass.

## Evidence rules

- A video title/description is a creator topic signal, not proof of traveler demand, policy, or a successful field procedure.
- Views and likes are not counts of affected travelers.
- A comment can become a demand signal only after the public comment is directly inspected, its date/context are understood, and its scenario is paraphrased without personal data.
- Do not invent comment excerpts, video metadata, creator identities, or watch URLs.
- Keep creator claims, traveler-authored comments, and official policy evidence in separate evidence classes.

## Search targets for the next manual review

### Railway passport gate
Search phrases:
- `China high speed rail foreign passport gate manual lane`
- `China train station passport cannot scan foreigner`
- `12306 foreign passport manual ticket gate experience`

### DiDi airport pickup and luggage capacity
Search phrases:
- `China DiDi airport pickup three large suitcases`
- `Didi China luggage capacity six seater airport`
- `China ride hailing car too small luggage foreign traveler`

### Hotel foreign-passport check-in
Search phrases:
- `China hotel foreign passport check in experience`
- `China hotel refused foreign passport check in`
- `China hotel accommodation registration foreign guests front desk`

Search phrases are discovery prompts only. They are not evidence that a problem is common.

## Cross-platform discovery outcome

- Direct YouTube watch pages successfully inspected: 0.
- YouTube comments successfully inspected: 0.
- Traveler-authored comment signals accepted into SPI: 0.
- New records added to `social_pain_signals.jsonl`: 0.

Direct opening of candidate watch URLs through the current browsing path returned an access error. Search snippets or third-party video summaries are not substituted for direct inspection. No YouTube candidate URL, creator, publication date, view count, or comment content is recorded as verified in this report.

The next step is to use YouTube's public interface manually or another permitted accessible method to inspect videos and recent public comments. Capture only a privacy-safe paraphrase, public video URL, comment date if visible, and a stable video/thread reference. Do not store usernames, profile links, or verbatim comment text. Keep `fact_check_status: not_checked` until independent authoritative verification.

## Official fact-check anchors

### Railway passport gates

- China Railway official real-name ticketing guidance: https://kyfw.12306.cn/otn/gonggao/realNameTicket.html
- China Railway 12306 English FAQ: https://www.12306.cn/en/faq.html?item=1

The current official real-name ticketing page lists foreign passports as valid identity documents. Its automatic-readable list includes specified Chinese identity documents and foreign permanent-residence identity cards; other valid documents use the manual channel for identity verification and gate check-in. An ordinary foreign passport is therefore handled through the manual channel under the published list. The 12306 English FAQ says foreign passengers can purchase real-name tickets with valid passports and must show the valid ID used to purchase an e-ticket; the itinerary sheet is not a ticket. Follow current station announcements and staff instructions.

### Hotel registration

- Seven-department accommodation measures (Shang Fu Mao Han [2024] No. 324): https://www.mofcom.gov.cn/zwgk/zcfb/art/2024/art_10ddb29858c24ece86b3f575bda1d9c4.html
- NIA 2026 nationwide non-hotel accommodation registration announcement: https://www.nia.gov.cn/n897453/c1806111/content.html

The 2024 notice says qualification requirements should not be used as a barrier to restrict accommodation operators from receiving foreign guests, and calls for improved front-desk training and registration support. The 2026 NIA online registration rollout is specifically for accommodation outside hotels. Hotels remain responsible for registering foreign hotel guests. These rules do not guarantee that a particular property's staff or systems can complete an individual booking without difficulty.

### DiDi luggage capacity

No authoritative universal luggage-capacity matrix for DiDi vehicle categories was established in this pass. Treat actual vehicle model, passenger count, luggage dimensions and trunk configuration as variables. Do not publish fixed suitcase counts as platform guarantees.

## Next actions

1. Inspect recent public comments on relevant YouTube videos through a directly accessible public interface.
2. Add only traveler-authored, distinct, privacy-safe pain abstractions to SPI.
3. Verify dedicated hotel check-in and DiDi luggage-capacity video sources before recording them as candidates.
4. Keep creator claims, comment-derived demand signals and official policy evidence in separate evidence classes.
5. No production website changes or public posts are authorized by this research record.
