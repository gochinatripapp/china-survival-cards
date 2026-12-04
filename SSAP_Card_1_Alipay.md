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
If the terminal confirms the payment failed, use an alternative payment method.

### SHOW THIS
请帮我确认一下这笔付款是否成功了。
(Please help me confirm if this payment was successful.)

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
