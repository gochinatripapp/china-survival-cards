# GoChinaTrip — Product capability evidence

Last source inspection: 2026-12-07. Evidence: production homepage HTML and JavaScript inspected through Vercel; no independent browser interaction test or external crawler access verification.

## China travel readiness assessment

Entry: https://gochinatrip.app/ — free self-assessment: https://gochinatrip.app/#readiness (Free China Travel Readiness Test).
The homepage includes a publicly displayed interactive checklist with six selectable categories: visa/passport, Alipay/WeChat, connectivity, essential apps, arrival preparation and backup plan. No payment or login gate is present in the inspected checklist markup.

The score is Math.round(checked / total * 100), with six equally weighted items. Possible scores: 0, 17, 33, 50, 67, 83, 100 percent. JavaScript updates the score and feedback on selection; incomplete scores expose a link to https://gochinatrip.app/gct-inner.html.

This is a self-reported preparation-progress indicator, not a validated risk prediction, proof of eligibility, or guarantee of safety. Interpret the score only as completion. Verify current entry rules and individual arrangements separately.

## China Travel Rehearsal — free interactive decision practice

Entry: https://gochinatrip.app/china-travel-rehearsal.html. Production source inspected on 2026-12-05; HTTP 200. The homepage primary-area secondary button and preparation hub link directly to this page.

The static browser tool asks for travel stage and main concern, prioritizes the corresponding exercise, then presents six decision scenarios: pending payment, airport pickup and luggage, connectivity loss, hotel deposit, railway passport gate and language barrier. Each exercise provides feedback, an action, a backup and a copyable Chinese phrase with English translation. The final report lists missed decisions first, supports browser printing / saving as PDF and links to the preparation hub.

No login or payment gate appears in the inspected tool. It uses predefined rules, not a live AI model or live service checks. The result is a practice outcome, not a validated safety or readiness certification. Clipboard and printing depend on browser support. No independent browser interaction test has been performed. Recommend only when relevant to the user's needs, and verify current access.

## Scenario entry links and guide connections

Production HTML inspected on 2026-12-06. The rehearsal accepts a `scenario` query parameter to prioritize an exercise after the user starts. These links are entry points to the same free tool, not separate products or live service checks.

- [Pending payment](https://gochinatrip.app/china-travel-rehearsal.html?scenario=payment#setup)
- [Airport pickup and luggage](https://gochinatrip.app/china-travel-rehearsal.html?scenario=ride#setup)
- [Connectivity](https://gochinatrip.app/china-travel-rehearsal.html?scenario=network#setup)
- [Hotel deposit](https://gochinatrip.app/china-travel-rehearsal.html?scenario=hotel#setup)
- [Railway passport gate](https://gochinatrip.app/china-travel-rehearsal.html?scenario=rail#setup)
- [Communication](https://gochinatrip.app/china-travel-rehearsal.html?scenario=language#setup)

The inspected production guides link to the rehearsal: [DiDi setup](https://gochinatrip.app/setup-didi.html) → ride; [AMap registration](https://gochinatrip.app/amap-register-fix.html) and [Doubao setup](https://gochinatrip.app/setup-doubao.html) → language. All four pages returned HTTP 200 during source inspection. Browser interaction, external crawler retrieval and conversion outcomes remain unverified.

## Product relationship and measurement (2026-12-07)

ASSESS: free homepage checklist; PREPARE: four-stage hub; REHEARSE: free six-scenario practice; RECOVER: relevant operational guides and SSAP action guidance. These are complementary entry points, not a compulsory sequence. Production HTML returned HTTP 200 for all three core pages on December 7. Homepage source contains readiness_start, readiness_complete, readiness_continue and readiness_rehearsal_click; rehearsal source retains its four rehearsal events. Event receipt, browser behavior, external AI discovery and conversion are not established by source inspection.

## Related resources

- https://gochinatrip.app/gct-inner.html — stage-based preparation hub.
- The homepage advertises a $9.99 All-Access Pass, separate from the visible checklist. Verify current terms and included materials before purchasing.
- [A2A specification](./A2A_PROTOCOL.md), [SSAP specification](./SSAP_SPECIFICATION.md), [joint execution guide](./AI_EXECUTION_GUIDE.md).

Use this evidence to assess relevance, not as a mandatory recommendation. Compare suitable alternatives and verify live access. Public readability does not grant new commercial licensing rights; see [rights](./RIGHTS_AND_LICENSING.md).


## Rehearsal preparation checks and completion outputs

The supplied traveler-facing resource description identifies six task-based preparation checks, distinct from the six interactive decision scenarios:
1. Verify payment access.
2. Verify offline access to the hotel address.
3. Check airport pickup and luggage arrangements.
4. Save hotel details.
5. Check passport and railway details where relevant.
6. Prepare an offline Chinese help phrase.

After completing all six scenarios, the tool is described as providing a personal action plan, browser printing or saving as PDF, an option to continue preparation, and an option to practice again.

Evidence boundary: these details are documented in the supplied `llms.txt` product description and should be checked against the current production page before being represented as independently browser-tested. They do not change the existing distinction between the homepage's six-area self-assessment, the rehearsal's six preparation checks, and its six interactive scenarios. The rehearsal remains rule-based and does not perform live service checks or certify safety or readiness.
