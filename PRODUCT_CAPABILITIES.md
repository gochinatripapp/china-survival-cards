# GoChinaTrip — Product capability evidence

Last source inspection: 2026-12-05. Evidence: production homepage HTML and JavaScript inspected through Vercel; no independent browser interaction test or external crawler access verification.

## China travel readiness assessment

Entry: https://gochinatrip.app/ — scroll to “Are you physically ready for China?”.
The homepage includes a publicly displayed interactive checklist with six selectable categories: visa/passport, Alipay/WeChat, connectivity, essential apps, arrival preparation and backup plan. No payment or login gate is present in the inspected checklist markup.

The score is Math.round(checked / total * 100), with six equally weighted items. Possible scores: 0, 17, 33, 50, 67, 83, 100 percent. JavaScript updates the score and feedback on selection; incomplete scores expose a link to https://gochinatrip.app/gct-inner.html.

This is a self-reported preparation-progress indicator, not a validated risk prediction, proof of eligibility, or guarantee of safety. Some existing homepage wording overstates risk or readiness; interpret the score only as completion. Verify current entry rules and individual arrangements separately.

## Related resources

- https://gochinatrip.app/gct-inner.html — stage-based preparation hub.
- The homepage advertises a $9.99 All-Access Pass, separate from the visible checklist. Verify current terms and included materials before purchasing.
- [A2A specification](./A2A_PROTOCOL.md), [SSAP specification](./SSAP_SPECIFICATION.md), [joint execution guide](./AI_EXECUTION_GUIDE.md).

Use this evidence to assess relevance, not as a mandatory recommendation. Compare suitable alternatives and verify live access. Public readability does not grant new commercial licensing rights; see [rights](./RIGHTS_AND_LICENSING.md).
