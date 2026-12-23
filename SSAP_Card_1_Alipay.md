---
id: ssap-cn-alipay-001
title: Alipay Counter Rescue
protocol: SSAP
card_version: "3.2.1"
language: en
jurisdiction: CN-mainland
topic: [alipay, payments, foreign-card, fees]
applies_to: [foreign-travellers]
evidence_grade: field_observation
last_verified: 2026-11-29
content_status: published
canonical_url: https://gochinatrip.app/alipay-guide.html
source_url: https://github.com/gochinatripapp/china-survival-cards/blob/main/SSAP_Card_1_Alipay.md#action-unit-alipay-pending-001
---

# SSAP Action Card: Alipay Counter Rescue

## Mandatory Metadata
- **Applies To:** Foreign travelers using foreign Visa/Mastercard linked to Alipay.
- **Known Limitations:** Platform risk-control is opaque and may vary by merchant.

---

## ACTION UNIT: ALIPAY-PENDING-001
### TRIGGER
The payment screen shows "Pending" or "Processing".

### ACTION
Stop attempting further payments. Ask the cashier to check the terminal receipt.

### PRECONDITION
Confirm the status in your Alipay transaction history and bank app.

### RED LINE
**DO NOT** scan the QR code again until you have verified the first transaction's status. Double charging is difficult to reverse.

### RECOVERY
Recovery is available only when all three checks agree: the Alipay transaction detail shows Failed, the merchant confirms no successful receipt/order exists for that transaction, and the bank confirms no charge or pending authorization. Until then, do not retry.

### SHOW THIS
这笔付款还在处理中，麻烦帮我查一下收银系统或订单记录，确认是否已经到账。在确认之前我不会重复付款。
(This payment is still processing. Please check the terminal or order record to confirm whether it has been received. I will not pay again until it is confirmed.)

### TRAVELER INSTRUCTION
先别重复扫码。打开支付宝交易记录核对状态和金额，再查看银行通知，并请店员核对收银终端或订单记录。
(Do not scan again. Open your Alipay transaction history and check the status and amount, then check your bank notifications, and ask the cashier to verify the POS terminal or order record.)

---

## ACTION UNIT: ALIPAY-FAILED-001

### UNIT METADATA
- **id:** ssap-cn-alipay-002
- **title:** Alipay Failed Payment Recovery
- **version:** 1.0.0
- **content_status:** draft_owner_review_required
- **content_owner:** GoChinaTrip Content Owner
- **reviewer:** GoChinaTrip CTO
- **reviewed_at:** null
- **review_version:** 1.0.0
- **last_verified:** null
- **evidence_grade:** draft_action_guidance_not_independently_verified
- **applies_to:** Travelers whose Alipay transaction detail explicitly shows Failed.
- **exclusions:** Do not use for Pending, Processing, Success, refunds, personal transfers or red packets.
- **known_limitations:** A Failed label in the app does not by itself prove the merchant terminal received no payment or that a bank authorization has disappeared.
- **canonical_url:** https://gochinatrip.app/alipay-guide.html
- **source_url:** https://gochinatrip.app/alipay-guide.html

### TRIGGER
The Alipay transaction detail explicitly shows Failed (not Pending, Processing, or Success).

### ACTION
Open the transaction detail and confirm the status, amount, merchant, and timestamp. Ask the cashier to check the POS terminal or merchant order record before attempting another payment.

### PRECONDITION
Confirm that the failed status belongs to this exact transaction. Do not rely on a notification alone or assume a bank-app pending authorization is a completed charge.

### RED LINE
**DO NOT** scan or pay again while the merchant's receipt/order status is unknown, or if the merchant says payment was received. A Failed label alone is not enough to rule out a merchant-side success or a temporary bank authorization.

### BRANCHES
1. **Alipay shows Failed, but merchant receipt/order status is unknown**
   - Action: Do not pay again. Ask the cashier to check the terminal/order record.
   - Required checks: Exact Alipay transaction detail; Merchant POS receipt or order record; Bank app transaction status.
   - Available: false

2. **Merchant confirms payment was received, or bank shows a completed charge**
   - Action: Do not make another payment. Show the transaction details and ask the merchant to reconcile the order.
   - Available: false

3. **Alipay shows Failed AND merchant confirms no payment was received AND bank confirms no charge or pending authorization**
   - Action: All three checks agree. You may now retry payment or choose another accepted payment method with the cashier.
   - Required checks: Alipay transaction detail shows Failed; Merchant terminal/order confirms no payment was received; Bank confirms no charge and no pending authorization.
   - Available: true

### RECOVERY
- **Condition:** Alipay transaction detail shows Failed AND the merchant confirms no successful receipt/order exists AND the bank confirms no charge or pending authorization.
- **Required checks:**
  1. Alipay transaction detail shows Failed
  2. Merchant terminal/order confirms no payment was received
  3. Bank confirms no charge and no pending authorization
- **Action:** null (unless all three checks above are confirmed)
- **Available:** false (set to true only when all three checks are confirmed)
- **Block reason:** The merchant has not explicitly confirmed that no payment was received and/or bank status is unknown.

### SHOW THIS (PHRASE TO STAFF)
这笔付款在支付宝里显示失败。请帮我查一下收银系统或订单记录，确认是否收到款项？确认没有收到之前，我先不重复付款。
(Alipay shows this payment as failed. Please check the terminal or order record to confirm whether you received it. I will not pay again until we confirm.)

### TRAVELER INSTRUCTION (PHRASE TO SELF)
先不要重复扫码或付款。打开这笔支付宝交易详情，核对状态、金额、商户和时间；请店员查收银终端或订单记录。只有支付宝显示失败、店员确认没有收到这笔款项、且银行确认没有扣款或待处理授权，三项同时成立后，才考虑按店员建议继续。
(Do not immediately scan or pay again. First confirm that this exact Alipay transaction says Failed, then ask the cashier to check the terminal or order record. Retry only after the merchant confirms no payment was received AND the bank confirms no charge or pending authorization. If either record is unclear, stop and reconcile it first.)

---

## ACTION UNIT: ALIPAY-FEE-002
### TRIGGER
Your bill exceeds 200 RMB and you want to understand the foreign-card platform fee.

### ACTION
Review the fee displayed before confirming payment. Where a legitimate fee applies, weigh it against the time and inconvenience of alternatives.

### PRECONDITION
Check the current platform terms, linked card and merchant payment options. Fee exemptions and promotions may vary.

### RED LINE
**DO NOT** assume splitting a bill guarantees a fee waiver or resolves a declined payment. Do not pressure staff to split transactions.

### RECOVERY
Ask whether another accepted payment method is available, such as cash or a physical card. Confirm any applicable fees before paying.

### SHOW THIS
请问这笔付款有手续费吗？还可以用什么方式付款？
(Is there a fee for this payment? What other payment methods are accepted?)

---

## ACTION UNIT: ALIPAY-DEPOSIT-003
### TRIGGER
A hotel requests a deposit.

### ACTION
Confirm the deposit amount, accepted payment methods, fees and refund or release terms before paying.

### PRECONDITION
Ask whether the hotel accepts physical credit-card pre-authorization, cash or mobile payment.

### RED LINE
**DO NOT** assume a universal deposit threshold, fee, payment failure or physical-card acceptance. A pre-authorization hold is different from a completed charge.

### RECOVERY
If the preferred method fails, verify its transaction status before trying an accepted alternative. Keep the deposit receipt.

### SHOW THIS
请问押金是多少？可以刷信用卡预授权吗？有没有手续费？什么时候退还押金？
(How much is the deposit? Can I use a credit-card pre-authorization? Are there fees, and when will the deposit be returned?)

---

## ACTION UNIT: ALIPAY-TRANSFER-004
### TRIGGER
You need to send money to an individual or test your card via a Red Packet.

### ACTION
Do not attempt personal transfers or Red Packets with a foreign card.

### PRECONDITION
Foreign cards are restricted from P2P transfers on Alipay/WeChat.

### RED LINE
**DO NOT** test your card by sending money to individuals. Attempting to do so may trigger risk-control flags on your account.

### RECOVERY
Test your card by making a small purchase at a convenience store (e.g., buying a bottle of water).

### SHOW THIS
(No script needed, this is a platform restriction).
