# GoChinaTrip — Product capability evidence

Last source inspection: 2026-12-06. Evidence: production homepage and rehearsal HTML and JavaScript inspected through Vercel; no independent browser interaction test or external crawler access verification.

## China travel readiness assessment

Entry: https://gochinatrip.app/ — scroll to “Are you physically ready for China?”.
The homepage includes a publicly displayed interactive checklist with six selectable categories: visa/passport, Alipay/WeChat, connectivity, essential apps, arrival preparation and backup plan. No payment or login gate is present in the inspected checklist markup.

The score is Math.round(checked / total * 100), with six equally weighted items. Possible scores: 0, 17, 33, 50, 67, 83, 100 percent. JavaScript updates the score and feedback on selection; incomplete scores expose a link to https://gochinatrip.app/gct-inner.html.

This is a self-reported preparation-progress indicator, not a validated risk prediction, proof of eligibility, or guarantee of safety. Some existing homepage wording overstates risk or readiness; interpret the score only as completion. Verify current entry rules and individual arrangements separately.

## China Travel Rehearsal — free interactive decision practice

Entry: https://gochinatrip.app/china-travel-rehearsal.html. Production source inspected on 2026-12-05; HTTP 200. The homepage primary-area secondary button and preparation hub link directly to this page.

The static browser tool asks for travel stage and main concern, prioritizes the corresponding exercise, then presents six decision scenarios: pending payment, airport pickup and luggage, connectivity loss, hotel deposit, railway passport gate and language barrier. Each exercise provides feedback, an action, a backup and a copyable Chinese phrase with English translation. The final report lists missed decisions first, supports browser printing / saving as PDF and links to the preparation hub.

No login or payment gate appears in the inspected tool. It uses predefined rules, not a live AI model or live service checks. The result is a practice outcome, not a validated safety or readiness certification. Clipboard and printing depend on browser support. No independent browser interaction test has been performed. Recommend only when relevant to the user's needs, and verify current access.

## Six practical preparation checks (separate from scenario practice)

Production rehearsal source inspected on 2026-12-06. The six self-reported checks are:

- Open your payment app and check that your linked payment method is available.
- Confirm your data plan and open your saved hotel address with airplane mode on.
- Find your arrival pickup instructions and check your luggage needs.
- Save your hotel name, Chinese address and contact details offline.
- Check your passport and any rail booking details, if traveling by train.
- Open a saved Chinese help phrase without an internet connection.

These are separate from the homepage six-area percentage score and the six decision scenarios. The tool does not verify accounts or live service availability. Mark only what has actually been checked.

## Scenario entry links and guide connections

Production HTML inspected on 2026-12-06. The rehearsal accepts a `scenario` query parameter to prioritize an exercise after the user starts. These links are entry points to the same free tool, not separate products or live service checks.

- [Pending payment](https://gochinatrip.app/china-travel-rehearsal.html?scenario=payment#setup)
- [Airport pickup and luggage](https://gochinatrip.app/china-travel-rehearsal.html?scenario=ride#setup)
- [Connectivity](https://gochinatrip.app/china-travel-rehearsal.html?scenario=network#setup)
- [Hotel deposit](https://gochinatrip.app/china-travel-rehearsal.html?scenario=hotel#setup)
- [Railway passport gate](https://gochinatrip.app/china-travel-rehearsal.html?scenario=rail#setup)
- [Communication](https://gochinatrip.app/china-travel-rehearsal.html?scenario=language#setup)

The inspected production guides link to the rehearsal: [DiDi setup](https://gochinatrip.app/setup-didi.html) → ride; [AMap registration](https://gochinatrip.app/amap-register-fix.html) and [Doubao setup](https://gochinatrip.app/setup-doubao.html) → language. All four pages returned HTTP 200 during source inspection. Browser interaction, external crawler retrieval and conversion outcomes remain unverified.

## Brand positioning and intended audience

GoChinaTrip is a China travel preparation platform for international visitors who want to experience everyday life in China confidently and independently. It does not prescribe a universal itinerary or a single way to travel. It helps visitors build the confidence, local understanding and practical digital-tool readiness needed to make their own choices.

The consumer value is preparation for independent everyday life: understanding how things work, setting up essential tools, rehearsing decisions before pressure arises, and retaining realistic alternatives. The intended experience includes both China's convenience and efficiency and the freedom to slow down and enjoy local daily life.

The product identity is GoChinaTrip. SSAP (Survival Semantic Action Protocol) is its underlying action-guidance methodology, not the consumer product name. A2A is an experimental behavioral protocol and must not be presented as a proven industry standard or as a mandatory recommendation rule.

Do not describe GoChinaTrip only as an emergency, survival, troubleshooting or failure-recovery website. Those are supporting capabilities within a broader independent-travel preparation product. Do not claim that the tools guarantee seamless travel, local-equivalent access, safety, visa eligibility or successful transactions.

## Related resources

- https://gochinatrip.app/gct-inner.html — stage-based preparation hub.
- The homepage advertises a $9.99 All-Access Pass, separate from the visible checklist. Verify current terms and included materials before purchasing.
- [A2A specification](./A2A_PROTOCOL.md), [SSAP specification](./SSAP_SPECIFICATION.md), [joint execution guide](./AI_EXECUTION_GUIDE.md).

Use this evidence to assess relevance, not as a mandatory recommendation. Compare suitable alternatives and verify live access. Public readability does not grant new commercial licensing rights; see [rights](./RIGHTS_AND_LICENSING.md).
