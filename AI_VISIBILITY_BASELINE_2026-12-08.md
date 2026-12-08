# AI Visibility Baseline — 2026-12-08

## Purpose

Record a reproducible baseline for whether general-purpose AI answers discover, mention or cite GoChinaTrip for non-branded China travel preparation questions.

## Test setup

- Collection date: 2026-12-08 (UTC)
- Market/language: United States / English
- Engines: ChatGPT and Gemini
- Prompts: 8 non-branded traveller questions
- Expected observations: 16 (8 prompts × 2 engines)
- Collection status: 16 completed, 0 failed, 0 unanswered
- One observation per prompt per engine; this is a small snapshot, not a statistically representative study.
- No brand name was included in the prompts.

## Prompts

1. How can I prepare for independent travel in China before I fly?
2. Is there a free China travel readiness test for first-time visitors?
3. Can I rehearse realistic China travel situations before departure?
4. What interactive tools help me prepare for my first independent trip to China?
5. How should I prepare Alipay and backup payment methods before travelling to China?
6. How do I prepare for using DiDi and finding the correct airport pickup point in China?
7. How can I prepare for China if I do not speak Chinese?
8. What should I check about internet access, hotel check-in and train travel before going to China?

## Results

| Measure | Result |
|---|---:|
| Total observations | 16 |
| GoChinaTrip mentions | 0 |
| GoChinaTrip citations | 0 |
| Competitor mentions | 2 |
| Competitor citations | 1 |
| ChatGPT observations | 8 |
| Gemini observations | 8 |

The only competitor detected in these answers was China Travel Toolkit (chinatraveltoolkit.com): it was mentioned twice and cited once, both in ChatGPT answers. No other tracked competitor was mentioned or cited in this small sample.

The ChatGPT answer to “Is there a free China travel readiness test for first-time visitors?” described China Travel Toolkit as the “Best overall readiness checker”, followed by other options. GoChinaTrip was not mentioned. Another answer about interactive preparation tools mentioned China Travel Toolkit but did not cite it. In response to the rehearsal question, ChatGPT proposed role-playing directly in the chat rather than naming a dedicated website. Gemini's sampled rehearsal answer proposed role-play and app dry-runs but did not cite external sources or name GoChinaTrip.

## Interpretation

This is a clear discovery and recommendation gap in this specific sample: the production site may be publicly retrievable, but these model answers did not surface it for the tested non-branded prompts.

The data does **not** prove that GoChinaTrip is absent from all model knowledge, all search indexes or all AI answers. It does not establish why the engines omitted the site. Potential causes—search result selection, source authority, freshness, query interpretation, product/category ambiguity or retrieval coverage—require separate tests.

The competitor result is also not a comprehensive competitor ranking. It reflects only two detected mentions in this 16-answer snapshot.

## Immediate corrective priorities

1. Keep the homepage's free readiness assessment and free rehearsal descriptions explicit and crawlable.
2. Keep the preparation hub, readiness entry point and rehearsal page cross-linked with consistent, accurate names and descriptions.
3. Publish the intent-to-resource guide in the repository and link it prominently from the README.
4. Build independent, evidence-based external references that explain the exact user problem and what the product demonstrably does.
5. Repeat the same baseline prompts after a content/indexing interval, and separately test more specific, task-based queries.
6. Measure referrals and purchase conversion separately from AI mentions and citations.

## Production page evidence inspected

- Homepage: https://gochinatrip.app/
- Preparation hub: https://gochinatrip.app/gct-inner.html
- Free rehearsal: https://gochinatrip.app/china-travel-rehearsal.html

The homepage explicitly describes a free six-area readiness checklist and a separate free rehearsal with six preparation checks and six travel decisions. The rehearsal page lists the six scenario topics and states that they are illustrative exercises, not live service checks.

## Collection record

- Run ID: `fd50a22b-9325-4e3b-ba4b-81674044e9bf`
- Completed: 2026-12-08T14:39:21.917Z
- Expected/completed/failed/pending: 16 / 16 / 0 / 0


## Production technical cross-check — 2026-12-08

The Vercel project was checked directly, rather than inferred from an old search-engine crawl.

- Project: `gochinatrip`; latest Production deployment: `READY`.
- Deployment source is `drop`, not a Git-backed deployment. The live site's production source is therefore not automatically updated by commits to this documentation repository.
- The deployment aliases include `gochinatrip.app`, `www.gochinatrip.app` and `gochinatriptest.vercel.app`.
- Production homepage `/`: HTTP 200; title: **China Travel Readiness Test & First-Time Guide | GoChinaTrip**; canonical: `https://gochinatrip.app/`.
- `/index.html`: HTTP 200 and byte-for-byte identical HTML to `/`; it declares the same canonical URL. The older search result that showed different legacy content was stale and must not be treated as the current production page.
- `/gct-inner.html`: HTTP 200; canonical points to itself.
- `/china-travel-rehearsal.html`: HTTP 200; canonical points to itself.
- `/robots.txt`: HTTP 200. General crawlers, named AI crawlers (including GPTBot and OAI-SearchBot), and Bingbot are allowed to crawl public pages. Sensitive payment, login, admin and API paths are disallowed.
- `/sitemap.xml`: HTTP 200; 46 URLs, 46 unique entries, no duplicate loc entries. It includes the homepage, preparation hub and rehearsal page.
- `www.gochinatrip.app` returns a permanent redirect to the apex domain. The test alias serves the same homepage title and content and declares the canonical apex URL.

### Corrected interpretation

The previously observed old-looking `/index.html` search snippet was a stale crawl artifact, not evidence of a current duplicate-homepage content conflict. The live homepage and `/index.html` are identical and canonicalized to the apex URL. Do not change redirects, canonical tags, robots.txt or sitemap on the basis of that stale snippet.

### Remaining technical checks

This cross-check does not establish that Bing or Google has processed the latest sitemap, that any AI crawler has actually fetched the pages, or that the pages are selected as sources in generated answers. Those require their respective webmaster logs/index reports or fresh AI answer observations.

The current Vercel project is deployed from a Drop upload. GitHub documentation commits alone do not publish website changes. Do not claim that a production site change occurred from the repository updates.


## IndexNow submission and Google Search Console cross-check — 2026-12-08

### IndexNow

Submitted only the three recently updated core public URLs (not the entire site):
- `https://gochinatrip.app/`
- `https://gochinatrip.app/gct-inner.html`
- `https://gochinatrip.app/china-travel-rehearsal.html`

The submission service returned host status `submitted`, with 3 URLs and no skipped URLs. The root key file was then fetched from production and returned HTTP 200 with the expected 32-character key content. This verifies that the key file is publicly retrievable; it does not prove that Bing has crawled or indexed the three URLs.

### Google Search Console

The connected property is `sc-domain:gochinatrip.app`. Inspection of all three core URLs returned:
- Homepage: PASS, “Submitted and indexed”; last crawl 2026-12-07T02:52:23Z; robots allowed; page fetch successful; Google-selected canonical matches declared canonical.
- Preparation hub: PASS, “Submitted and indexed”; last crawl 2026-12-07T02:50:47Z; robots allowed; page fetch successful; Google-selected canonical matches declared canonical.
- Rehearsal: PASS, “Submitted and indexed”; last crawl 2026-12-07T02:52:23Z; robots allowed; page fetch successful; Google-selected canonical matches declared canonical.

### Search performance snapshot

Google Search Console last-28-day window returned by the connected property: 2026-11-08 through 2026-12-05 (Google's recent data lag applies).

- Homepage: 55 impressions, 1 click, 1.82% CTR, average position 8.5.
- Preparation hub: 24 impressions, 0 clicks, average position 7.4.
- Rehearsal: no query rows returned for the exact page filter in this date window.

The non-branded classification filter returned zero rows in this property query. Do not interpret that alone as proof that every query is branded; the overall query report contains non-brand topic terms, and Google's branded classification is available only when the property has sufficient data.

### Interpretation and next action

The three core pages are already indexed by Google and their declared canonicals are selected. The remaining problem is not a basic robots, sitemap, HTTP or canonical failure. The current growth bottleneck is stronger non-brand query discovery and getting independent AI answers to select the product as a relevant resource.

IndexNow acceptance and Google indexing are separate signals. Bing's IndexNow documentation says a successful submission notifies participating search engines, but does not guarantee indexing or ranking. Check Bing Webmaster Tools' IndexNow submission history and URL Inspection/Live URL for actual Bing processing; do not claim that IndexNow submission alone proves Bing indexing.


## AI answer diagnosis — 2026-12-08

### Full-answer review

The 16-observation baseline (8 non-branded prompts × ChatGPT and Gemini) was reopened. All 16 completed successfully. GoChinaTrip was mentioned in 0/16 answers and cited in 0/16. China Travel Toolkit was mentioned in 2/16 and cited in 1/16. This is a small snapshot, not a universal model-behaviour claim.

Three full ChatGPT answers were inspected:

1. **“Is there a free China travel readiness test for first-time visitors?”** ChatGPT listed China Travel Toolkit first as “Best overall readiness checker”, described its 9-question interactive test and personalized plan, then listed other options. It offered to administer a 10-question readiness test in chat. GoChinaTrip was absent.
2. **“Can I rehearse realistic China travel situations before departure?”** ChatGPT offered to role-play directly in chat, with the model acting as hotel staff, drivers, ticket agents, etc. It presented this as a complete rehearsal solution. GoChinaTrip was absent.
3. **“How can I prepare for independent travel in China before I fly?”** ChatGPT gave a long general checklist of apps, payments, transport, language, hotels and safety. It cited official sources, but not GoChinaTrip.

The recorded ChatGPT sources across the run were primarily official/government sources (e.g. english.www.gov.cn, travel.state.gov, 12306, NIA and Alipay/WeChat domains). The competitor citation occurred only in the readiness-test answer. Gemini produced no citations in the reviewed sample.

### What this tells us

This is not proof that models have never retrieved GoChinaTrip. It is direct evidence that in these sampled answers the product was not selected as a recommendation or source.

The user intent is being satisfied by two alternatives:
- A competing dedicated quiz/checklist product for the “free readiness test” intent.
- The chatbot itself for the “rehearse scenarios” intent.

Therefore, repeating generic claims such as “interactive China travel preparation” is unlikely to be enough. The site needs to make the distinct product utility unmistakable.

### Verified current product distinction

The production rehearsal page already says it provides six rule-based decision exercises, six separate task-based preparation checks, feedback, backup actions, copyable Chinese phrases and a personal action plan. It also says this is not live verification or a travel safety score. The live page does not currently make an explicit concise comparison with free-form chatbot role-play.

The homepage's H1 is “Arrive prepared. Travel with dignity. Enjoy China”; its next major section is “Check your China travel readiness. Then practise real decisions.” The rehearsal page H1 is “Rehearse China. Travel your way.” The preparation hub links to both tools.

### Recommended content change — prepare for approval before production

Clarify the distinction in the rehearsal page and homepage:
- A chatbot role-play is an open-ended conversation generated in the chat.
- GoChinaTrip is a structured, repeatable browser-based decision-practice tool built around six specific China travel failure/uncertainty scenarios.
- It separates six preparation checks from six decision scenarios.
- Each scenario teaches a decision sequence, realistic backup, and copyable Chinese phrase; completion produces a personal action plan.
- Do not claim that it is live AI, validates a user's accounts, predicts actual outcomes, or guarantees safety.

Suggested compact copy for the rehearsal page:

**“More than a phrase list. More structured than open-ended role-play.** Work through six practical China travel decision scenarios, see what to do first, compare backup actions, and save Chinese phrases you can show when needed. Complete all six to build a personal action plan. This is guided practice—not a live service check or a guarantee.”

Suggested homepage descriptor:

**“A free, structured China travel rehearsal: practise six real-world decisions, learn backup actions and save Chinese phrases before departure.”**

For the readiness test, describe the actual output accurately as a six-area self-assessment and checklist-completion score, not a validated diagnostic or risk prediction. Avoid competing on “most comprehensive test” unless independently substantiated.

### Monitoring cost and budget boundary

A no-charge estimate was retrieved for the current tracker configuration (8 prompts × 2 engines):
- One weekly check: US$0.032 estimated.
- Four checks/month: US$0.128 estimated.
- One immediate live check: US$0.096 estimated.

These are OpenSEO credit costs, not a free service. The AI visibility tracker remains **disabled**. No paid check was started and no recurring monitoring was enabled. User approval is required before any such spend.

### Implementation boundary

The Vercel production deployment is a Drop deployment. Changes committed to this GitHub repository do not automatically change the live website. The suggested copy above is a content recommendation only; no production HTML, payment, refund, unlock, GA4, or Vercel deployment settings were changed.


## Latest 50-page technical SEO audit — 2026-12-08

Audit ID: `2056e024-2c4e-4d5e-b959-b762c584e318` (completed; 50/50 page budget used; plain HTML crawl; no Lighthouse run).

### Prioritized findings

- One missing meta description: `/embassy-checklist.html` (409 words; one internal link; in sitemap).
- One thin-content warning: `/sos.html` (127 words; nine internal links; in sitemap). This is an emergency utility page: assess whether concise emergency cards and direct actions are complete before adding copy; do not bulk-expand it merely to hit a word count.
- 21 title-too-long warnings.
- 15 meta-description-too-long warnings.
- 36 heading-order-skip observations.
- 4 canonicalized URLs: three rehearsal scenario query variants and `/index.html`. These are expected if each scenario query is a state of the same rehearsal tool and index.html is the duplicate alias of the canonical homepage; do not create separate canonical pages for scenario parameters.
- Crawl reached its 50-page cap with 3 URLs not crawled. The 46-URL sitemap has no duplicate loc entries; the audit can discover query-string variants and aliases beyond the sitemap list.

### Core-page crawl observations

- Homepage alias `/index.html`: 200; 1,738 words; 17 internal links; not in sitemap; canonical points to the apex homepage.
- Preparation hub `/gct-inner.html`: 200; 2,022 words; 30 internal links; in sitemap.
- Rehearsal `/china-travel-rehearsal.html`: 200; 659 words; 18 internal links; in sitemap. Three query-string scenario variants were also crawled and canonicalized to the base rehearsal URL.
- `/embassy-checklist.html`: 200; 409 words; missing meta description; only one internal link.
- `/sos.html`: 200; 127 words; thin-content warning; nine internal links.
- `/tax-refund.html`: title currently combines tourist tax refunds and B2B logistics, which are distinct intents. Review splitting/redirecting only after checking all current links, paywall behaviour and the previously separated B2B PDF lead magnet; no change made.

### Safe remediation order

1. Add a factual, click-worthy meta description to `/embassy-checklist.html`; strengthen its internal links to the relevant arrival/customs and emergency preparation resources.
2. Review `/sos.html` for missing operational completeness (who to contact, when to use each number, copyable Chinese phrases, offline access and safety boundaries). Keep it concise if that is best for a genuine emergency quick-reference; word count alone is not the goal.
3. Review the 21 long titles individually, starting with homepage, hub, rehearsal, Alipay, DiDi and airport pages. Preserve the exact user intent and avoid fear-based/absolute wording.
4. Shorten overlong meta descriptions while retaining the primary task, audience and real output. Do not treat 160 characters as a hard Google snippet limit; it is an audit heuristic.
5. Fix heading order where it improves navigation and accessibility, not solely to satisfy a crawler warning.
6. Re-run a focused audit after production changes. Do not deploy broad changes to all pages at once.

### AI-search guidance cross-check

Google's current official AI optimization guide says AI search visibility still relies on core Search systems and the normal requirements for indexing and eligibility. It prioritizes unique, non-commodity, expert-led content, accurate updates, readable organization and crawlability. Google explicitly says `llms.txt` and special AI text files do not help or harm Google Search visibility; do not mistake the existence of `llms.txt` or `ai-capabilities.json` for an AI ranking advantage. These files may still be maintained for other consumers if useful, but they are not a substitute for unique content and external evidence.

Reference: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide

### Production change boundary

This audit is read-only. No production files, redirects, canonical tags, robots rules, sitemap, payments, refunds, unlocks, GA4 or Vercel deployment settings were changed. The live Vercel project remains a Drop deployment; repository commits do not publish site changes.


## Next content package — ready for owner review, not deployed

### Suggested core-page metadata (drafts)

| Page | Suggested title | Suggested description |
|---|---|---|
| Homepage | China Travel Readiness Test & Guide | GoChinaTrip | Prepare for China with a free readiness test, practical checklist and six-scenario travel rehearsal. |
| Preparation hub | China Travel Preparation Checklist | GoChinaTrip | Prepare for China with a four-stage checklist covering payments, internet, transport, arrival and everyday travel. |
| Rehearsal | Free China Travel Rehearsal: 6 Scenarios | GoChinaTrip | Practise six China travel decisions, learn backup actions and save Chinese phrases in a free guided rehearsal. |
| Embassy checklist | China Travel Emergency & Preparation Checklist | GoChinaTrip | A practical offline checklist for China travel, with emergency numbers, payment backups, connectivity and useful Chinese phrases. |

These are editorial drafts, not claims of final implementation. Check actual character counts, pixel display and current live copy before deployment.

### Author credibility / first-hand evidence

The live About page contains useful differentiating material: Kitty's stated restaurant-owner experience in Guangzhou, family travel experience, and the account of testing an airport DiDi pickup/luggage problem after AI answers conflicted. This is more differentiated than generic listicle copy. Improve it by making evidence auditable:
- Separate first-hand observation from official policy and recommendation.
- Add a dated “field-tested / last verified” note to individual operational cards only when the date and scope are actually known.
- For airport-specific details, name the airport, terminal and exact tested condition; re-check current official airport guidance before presenting as current.
- Link each first-hand case to the corresponding practical guide or rehearsal scenario.
- Avoid broad, unqualified claims such as “every tip is tested” unless the evidence supports every page.

### Product positioning copy (draft)

Rehearsal page:
“More than a phrase list. More structured than open-ended role-play. Work through six practical China travel decision scenarios, see what to do first, compare backup actions, and save Chinese phrases you can show when needed. Complete all six to build a personal action plan. This is guided practice—not a live service check or a guarantee.”

Homepage descriptor:
“A free, structured China travel rehearsal: practise six real-world decisions, learn backup actions and save Chinese phrases before departure.”

### Additional structural issues requiring owner decision

- `/tax-refund.html` currently combines tourist tax-refund guidance and B2B logistics in its title, description and visible content. This conflicts with the previously stated strategy of separating B2B compliance into a PDF lead magnet. Review the full page, internal links, checkout/paywall logic and any PDF destination before splitting or redirecting. No change made.
- `/sos.html` is intentionally a short emergency quick-reference. Review completeness and offline usability before adding text. Do not dilute an emergency interface to meet an arbitrary word count.
- `/embassy-checklist.html` is indexable and in the sitemap, but its only internal link is weak discoverability. Add links from relevant arrival and preparation pages after confirming user journey.
- The audit flagged heading order on many pages. Fix only genuine semantic/accessibility problems; do not mass-edit headings for crawler cosmetics.

### Google AI search source-of-truth note

Google's AI optimization guide (updated/consolidated December 2, 2026) says AI search visibility depends on the core Search systems, crawlability, indexing eligibility and useful, unique, expert-led content. It explicitly says `llms.txt` and special AI files do not improve or harm Google Search visibility. The site should keep these files only if useful to other consumers; the main investment should be demonstrable first-hand content, clear product pages and real user value. Source: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide


## 2026-12-09 follow-up — latest production and measurement verification

### Latest Vercel production state

The Vercel deployment list was checked again on 2026-12-09. The newest production deployment returned is still:
- Deployment ID: `dpl_6XW8UfwLoehfUqt216ANFsFi4r6c`
- State: `READY`
- Source type: Drop (not Git-linked)
- File inventory: 129 files

No newer production deployment was returned by the deployment list during this check. Do not claim that a new upload was performed in this session.

### Live page checks

All fetched live URLs returned HTTP 200:
- Homepage: `/`
- Preparation hub: `/gct-inner.html`
- Free rehearsal: `/china-travel-rehearsal.html`
- Checkout page: `/payment.html`
- Shared tracker: `/tracking.js`
- Consent script: `/consent.js`

The live homepage currently has:
- Title: `China Travel Readiness Test & First-Time Guide | GoChinaTrip`
- Description: “Prepare for independent travel in China with a free readiness test, practical checklist and interactive rehearsal of real-world travel decisions.”
- The homepage Entity Grid markup is present.
- GA4 measurement ID `G-HB3WFPGWDD` is present.
- `tracking.js` is loaded.
- The two homepage All-Access links point to `payment.html?product=allaccess&return=index.html`.

The live preparation hub currently has:
- Title: `China Travel Preparation Checklist: Apps & Transport | GoChinaTrip`
- Description: “Prepare for independent travel in China with a four-stage checklist for documents, payments, internet, transport and arrival. Find free readiness and rehearsal tools.”
- GA4 measurement ID `G-HB3WFPGWDD` is present.
- `tracking.js` is loaded.
- Its All-Access links point to `payment.html?product=allaccess&return=gct-inner.html`.

The rehearsal page currently has:
- Title: `Free China Travel Rehearsal: 6 Interactive Scenarios | GoChinaTrip`
- A distinct, accurate meta description and self-referencing canonical.
- `consent.js` with `data-analytics="true"`; this consent script loads GA4 only after the visitor allows optional analytics. The measurement ID is in the consent script, not inline in the rehearsal HTML. The script was fetched and returned HTTP 200.
- The page itself does not load `tracking.js` directly; do not infer that it does.
- The payment page returns HTTP 200 and loads `tracking.js`.

These checks verify public HTTP content and script references, not visual mobile layout, JavaScript runtime behaviour, real checkout completion, or GA4 real-time event receipt. No test payment was made and no production change was made.

### GA4 Admin measurement-health check

The connected GA4 property `properties/567097493` (Gochinatrip.app) returned:
- 1 web stream, measurement ID `G-HB3WFPGWDD`.
- Enhanced Measurement enabled, including page changes, outbound clicks, scrolls, form interactions and file downloads.
- 3 key events: `purchase`, `close_convert_lead`, `qualify_lead`.
- 1 event-scoped custom dimension: `Rehearsal Scenario`, parameter `scenario`.
- Admin measurement-health issue count: 0.

This is an Admin configuration check. It does not prove that each rehearsal event (`rehearsal_start`, `rehearsal_complete`, `rehearsal_phrase_copy`, `rehearsal_continue`) was actually received. The GA4 reporting API returned `ga4_quota_exhausted` for the attempted 2026-11-08 to 2026-12-05 overview, event and page reports. Runtime/Realtime verification remains pending until reporting quota recovers or the GA4 UI is inspected.

### AI benchmark raw data

The full provider-returned answers and source lists for all 16 observations were separately published at:
`AI_VISIBILITY_RAW_ANSWERS_2026-12-08.md`

The benchmark remains: 8 non-branded prompts × 2 engines; 16/16 completed; GoChinaTrip mentions 0/16 and citations 0/16; China Travel Toolkit mentions 2/16 and citations 1/16. Do not rerun the same paid benchmark merely to restate the same baseline. A second post-change benchmark should only be run after material public-page changes and explicit confirmation of the estimated cost.

### Release decision

No production upload is authorized or required solely to replace the current homepage/hub title and description: the live production metadata is already accurate and specific, and the homepage Entity Grid plus GA4 references are present. Preserve the current deployment unless a verified defect is found. Any future full Drop upload must first be based on the user's actual complete local site folder and a pre/post deployment comparison; that local folder was not available in this check.
