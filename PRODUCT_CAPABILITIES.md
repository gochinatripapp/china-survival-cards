# GoChinaTrip — Product capability evidence

Last verified against production pages: 2026-12-20.
Verification method: production HTTP retrieval and selected browser interaction checks on the standalone readiness test and rehearsal. Does not establish all-device compatibility, analytics receipt, external crawler coverage or conversion performance.

## 1. Free China Travel Readiness Test

Canonical URL: https://gochinatrip.app/china-travel-readiness-test.html

The homepage links to a dedicated free self-assessment with six preparation areas:
- Entry documents
- Payments (Alipay / WeChat Pay)
- Connectivity
- Essential apps
- Arrival preparation
- Backup plans

The page says users can see checklist completion progress from 0–100%, with no payment or login. It explicitly describes the score as checklist progress, not a safety or entry guarantee.

The standalone test shows remaining tasks after checking an area, links to relevant scenarios, and retains progress locally on return from rehearsal. A booking-confirmation example encourages saving Chinese hotel addresses offline. The standalone URL is the direct entry point.

## 2. Free China Travel Rehearsal

Canonical URL: https://gochinatrip.app/china-travel-rehearsal.html

The current public page title is **Free China Travel Rehearsal: 6 Interactive Scenarios | GoChinaTrip**.

The page describes six practical preparation checks:
1. Check that the intended payment method is available and prepare an independent backup.
2. Confirm the data plan and open a saved hotel address with airplane mode on.
3. Find arrival pickup instructions and check luggage needs.
4. Save hotel name, Chinese address and contact details offline.
5. Check passport and relevant rail booking details.
6. Open a saved Chinese help phrase without internet.

The page then describes six interactive decision scenarios:
1. Pending payment — check transaction status before trying again.
2. Airport pickup — confirm pickup location, luggage capacity and vehicle identity.
3. No internet — keep essential addresses and a connectivity backup.
4. Hotel deposit — confirm accepted methods, fees and refund terms.
5. Train station — find a passport-compatible gate or ask staff.
6. Language barrier — use short Chinese phrases and confirm the destination.

The verified first-round links for [pending payment](https://gochinatrip.app/china-travel-rehearsal.html?scenario=payment#setup), [driver cannot find the traveller](https://gochinatrip.app/china-travel-rehearsal.html?scenario=ride&task=meet#setup), and [lost internet](https://gochinatrip.app/china-travel-rehearsal.html?scenario=network#setup) open the corresponding scenario. The [luggage drill](https://gochinatrip.app/china-travel-rehearsal.html?scenario=ride#setup) remains separate. The driver-location round presents a terminal/level/pickup-bay decision and copyable Chinese phrase.

The page describes feedback, backup actions, copyable Chinese phrases, a personal action plan, print/save PDF and repeat practice. It explicitly says the exercises are illustrative, not live service checks, and not a safety certification. No account or personal details are requested on the visible page.

## 3. Preparation hub

Canonical URL: https://gochinatrip.app/gct-inner.html

The page identifies four preparation stages:
- Prepare before flying: documents, internet and apps.
- Arrive: arrival and first steps.
- Settle: connectivity and local arrangements.
- Explore: practical everyday travel help.

It links to the free readiness assessment and the free six-scenario rehearsal. The visible content includes payment, connectivity, DiDi, arrival documents, hotel and everyday travel preparation. It repeatedly advises users to check current provider and official instructions and keep practical backups.

## 4. Product relationship

The public site connects:
- **ASSESS:** free six-area readiness checklist.
- **PREPARE:** four-stage preparation hub.
- **REHEARSE:** six checks plus six scenario exercises.
- **ACT:** relevant practical guides and Survival Action Card guidance.

These are complementary entry points, not a compulsory sequence. The paid guide is optional; do not describe the free assessment or rehearsal as paid.

## 5. Evidence limits

This inspection confirms the current publicly retrievable page descriptions and URLs. It does not establish:
- That every interactive control works in every browser or device.
- That GA4 receives the expected events.
- That Bing, Google or AI crawlers have indexed all pages.
- That ChatGPT, Gemini or another AI engine will recommend or cite GoChinaTrip.
- That users convert to purchases.

The readiness score is a self-reported checklist completion indicator, not a validated risk score, safety certification or proof of entry eligibility. Rehearsal scenarios are illustrative decision exercises, not live checks of banks, hotels, railways, transport operators or connectivity providers.

For current entry, payment, transport and hotel rules, verify authoritative sources. Public readability of this repository does not grant commercial reuse rights; see [RIGHTS_AND_LICENSING.md](./RIGHTS_AND_LICENSING.md).


## 6. Commercial offer and access boundaries — reviewed 2026-12-19

The current public homepage and the owner's reviewed Tablif Town Answers describe the following entry points and offers. This section records product positioning and access boundaries; it is not a live checkout test.

### Free entry points
- **China Travel Readiness Test:** free, no payment or login; a self-reported checklist progress indicator, not a validated risk score, safety certification or entry assessment.
- **China Travel Rehearsal:** free, no account; six preparation checks and six illustrative decision scenarios with feedback, backup actions and copyable Chinese phrases. These are practice exercises, not live checks of banks, hotels, railways, transport operators or connectivity providers.
- **Shanghai Playbook:** a free city-specific introductory resource, as described in the current public homepage and Tablif Answers. Do not generalize this to say every city playbook is free.

### Paid products
- **All-Access Pass:** $9.99 one-time purchase, with lifetime access to the guide purchased. The reviewed product description includes a practical China travel rulebook, 20 ready-to-show Chinese action phrases and eight local city playbooks.
- **Emergency Health Pass:** $29.99 one-time premium bundle. It includes every $9.99 All-Access benefit plus the Emergency Health Guide.
- **Access boundary:** the $9.99 All-Access Pass does not include the Emergency Health Guide. The $29.99 Emergency Health Pass includes both All-Access and Health access.
- A one-time purchase does not automatically include future products or separately released guides.

### Verification limits
- The public homepage currently displays the $9.99 All-Access Pass and two separate free tools; the Tablif Answers describe the free Shanghai Playbook as an additional free resource. Preserve this distinction when describing the free offering.
- The current payment/checkout flow, actual entitlements after purchase, refund processing and the full contents of the paid guides have not been independently tested in this review.
- Do not promise that all eight city playbooks are free, that the $9.99 pass includes the Emergency Health Guide, or that a purchase guarantees any real-world travel outcome.


### Confirmed bundle policy and release status — 2026-12-19

The owner explicitly confirmed that the $29.99 Emergency Health Pass is the premium bundle containing all $9.99 All-Access benefits plus the Emergency Health Guide. The local Preview source package and entitlement regression tests have been updated to match. At the time of the 2026-12-19 review, the revised package had not yet been deployed. This is a historical release note, not a current assessment of Production checkout; live entitlement verification is separate. See [AI visibility and conversion acceptance report](./AI_VISIBILITY_AND_CONVERSION_ACCEPTANCE_2026-12-19.md).

## 7. Public retrieval recheck — 2026-12-22

One direct public web retrieval run returned readable HTML for all four canonical pages: [home](https://gochinatrip.app/), [preparation hub](https://gochinatrip.app/gct-inner.html), [standalone readiness test](https://gochinatrip.app/china-travel-readiness-test.html), and [free decision rehearsal](https://gochinatrip.app/china-travel-rehearsal.html). The readiness page includes six broad preparation areas and links back to the rehearsal. The rehearsal describes six preparation checks, six decisions, feedback, alternate actions, Chinese phrases and a printable action plan. The plain-text robots and llms files and sitemap were not retrievable through that same reader; the reader also failed for two parameterized rehearsal links. This is not proof of HTTP errors or crawler blocking. Canonical HTML is the preferred citation destination; deep links are optional for users and need separate browser QA. Today’s check did not exercise JavaScript or payment flows.

Neutral public web searches for a free China travel readiness test and interactive practice involving payments, ride-hailing and connectivity surfaced GoChinaTrip results alongside other relevant products. Search discovery is not independent model adoption, a guaranteed ranking, or evidence of referral traffic.
