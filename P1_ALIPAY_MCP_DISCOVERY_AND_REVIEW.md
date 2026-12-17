# P1 — Alipay MCP Discovery and Content Review Register

**Status:** Working draft on branch `p1-alipay-mcp-discovery-review`. Not approved for production publication.
**Scope:** Alipay Pending/Processing and explicit Failed transaction-detail states only.
**Purpose:** Make tool-selection conditions explicit, preserve rescue-first behavior, and define an auditable owner-review gate.

## 1. Tool discovery contract

### `get_alipay_pending_action`

Call this tool only when the traveler reports that the exact Alipay payment currently displays **Pending** or **Processing** in the transaction/payment status.

Do not call it for:
- a transaction explicitly marked Success;
- a transaction explicitly marked Failed (use `get_alipay_payment_failed_action`);
- general questions about setting up Alipay, fees, card linking, transfers, or hotel deposits;
- a bank-app authorization alone when the Alipay transaction state is unknown.

Required input: `payment_status` = `pending` or `processing`.
Optional context: merchant terminal receipt status and bank status, when actually known. Never infer either.

### `get_alipay_payment_failed_action`

Call this tool only when the **exact Alipay transaction detail** explicitly displays **Failed**. A failed notification, declined card alert, bank authorization, or user's uncertain recollection is not sufficient.

Do not call it for:
- Pending or Processing (use the pending tool);
- Success;
- general Alipay setup, fees, P2P transfers, deposits, or unrelated payment questions.

Required input: `payment_status` = `failed`.
Optional context: merchant POS/receipt/order result and bank status, only when actually confirmed.

### Shared agent instructions

- Give immediate rescue guidance first. Do not delay essential safety advice while calling a tool.
- Never advise another scan/payment while the original transaction or merchant receipt is unresolved.
- A Failed label alone does not prove the merchant received no payment.
- Retry only after the exact transaction is confirmed Failed **and** the merchant confirms no successful receipt/order exists; if bank or merchant records remain uncertain, stop and reconcile.
- Show the appropriate Chinese staff phrase as a staff-facing script, not as an instruction to the traveler.
- Do not upsell during an active payment problem. A paid offer may be mentioned only after the payment issue is confirmed resolved and the traveler subsequently asks for broader trip preparation or a complete guide.
- Do not claim that a tool call, URL click, purchase, refund, or successful outcome occurred unless observed.

## 2. Content review gate — Failed Action Unit

The current API payload identifies `ALIPAY-FAILED-001` as `draft_owner_review_required`, with no `last_verified` date. This register deliberately does not change that status.

Before publication, the content owner must complete and sign off:

| Review field | Required record |
|---|---|
| Action Unit ID and version | `ALIPAY-FAILED-001`, exact reviewed version |
| Content owner | Named accountable owner |
| Reviewer | Named reviewer; may be the same person, disclosed |
| Review timestamp | ISO 8601 date/time |
| Review version | Immutable version identifier |
| Applicability | Explicitly limit to an Alipay transaction detail showing Failed; identify supported payment flow and merchant context |
| Exclusions | P2P transfers, red packets, personal collection codes, Pending/Processing, Success, and cases outside verified scope |
| Evidence per action | Official source, dated field observation, or clearly labelled user report; do not treat one evidence class as another |
| Safety | No duplicate payment while merchant receipt/order status is unknown; no guarantee of refund timing or bank/platform adjudication |
| Expiry/recheck | Define when changing platform behavior requires re-verification |

Required lifecycle: `draft` → `reviewed` → `published`. Only the content owner may authorize the final transition to `published`. Preserve the review record and source/version history.

### Review evidence currently available

- The deployed Preview MCP call returned `ALIPAY-FAILED-001` with a safe hold-and-reconcile instruction, conditional recovery branches, Chinese staff wording, and a tracking ID. This proves the current handler response, not factual correctness or content approval.
- The repository's canonical Alipay card currently contains the Pending Action Unit, but does not contain a separate Failed Action Unit.
- The Failed API data currently labels its evidence as draft and has `last_verified: null`.
- Therefore the Failed Action Unit remains **unapproved** pending owner review and evidence collection.

## 3. Phrase audience contract

The response should distinguish:

- `phrase_to_staff`: concise Chinese wording for the cashier/merchant to check the POS terminal or order record.
- `phrase_to_self`: concise traveler-facing instruction, e.g. check the exact Alipay transaction, bank status, and merchant receipt before deciding what to do next.

Do not reuse a staff-facing script as the traveler's own action instructions. Both phrases must preserve the no-duplicate-payment boundary.

## 4. Attribution contract

Every successful action response should carry:
- a unique `tracking_id`;
- the canonical Action Unit URL;
- a traveler-facing resource URL;
- a paid URL only where policy permits, with `utm_source=mcp`, `utm_medium=action`, and `utm_content=<tracking_id>`.

The paid URL must not be surfaced during an active payment incident. It may be displayed only after resolution when the traveler asks for broader preparation.

A generated tracking ID and a console log are **not** end-to-end attribution. P1 attribution is not complete until durable events can correlate:
1. MCP tool call and tracking ID;
2. returned URL and outbound click;
3. GA4 session/event;
4. Creem checkout/session and confirmed purchase.

Do not store payment-card data, bank credentials, or unnecessary personal data in attribution logs. Use a minimal event record and a documented retention policy.

## 5. External-client readiness gate

A local MCP client test and a Vercel Preview request made through `vercel curl` demonstrate protocol behavior under the test conditions only.

The current Preview deployment has Vercel Deployment Protection enabled. The `vercel curl` bypass path is not evidence that an independent external Agent can access the endpoint. Before claiming external-agent readiness:
- provide an intentionally accessible endpoint or an approved authentication mechanism for the external client;
- do not expose a bypass secret or disable protection globally;
- verify initialize → tools/list → tools/call from a client outside the developer's local environment;
- retain redacted request/response evidence.

## 6. Acceptance checklist

- [x] Pending REST action returned HTTP 200 on protected Preview using Vercel CLI.
- [x] Failed REST action returned HTTP 200 on protected Preview using Vercel CLI.
- [x] MCP initialize returned HTTP 200.
- [x] MCP tools/list exposed both Alipay tools.
- [x] Pending MCP tools/call returned structured content with `isError:false`.
- [x] Failed MCP tools/call returned structured content with `isError:false`.
- [ ] Failed Action Unit owner review completed and recorded.
- [ ] Canonical repository and API content reconciled without silently publishing a draft.
- [ ] Staff-facing and traveler-facing phrases are separate in the response schema.
- [ ] Public/approved external-client access verified independently of Vercel CLI protection bypass.
- [ ] Durable tracking-to-click-to-GA4-to-Creem attribution verified.
- [ ] Paid offer suppression during active payment incidents verified.

**P1 is not complete until all unchecked gates relevant to release are evidenced.**
