---
id: ssap-cn-alipay-001
title: Alipay Counter Rescue
protocol: SSAP
card_version: "3.2.0"
schema_version: "1.0.0"
license: "LicenseRef-GoChinaTrip-Proprietary"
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
Your bill exceeds 200 RMB and you want to avoid the 3% cross-border platform fee.

### ACTION
Ask the cashier if they can split the bill into multiple transactions (each at or below 200 RMB).

### PRECONDITION
The merchant must agree to split the transaction. Platform rules and merchant policies vary.

### RED LINE
**DO NOT** insist if the cashier refuses. It creates extra bookkeeping work. **DO NOT** assume splitting the bill guarantees a fee waiver.

### RECOVERY
If the merchant refuses, use a physical Visa/Mastercard. The merchant may or may not absorb the fee depending on their payment terminal.

### SHOW THIS
不好意思，请问能不能麻烦您帮我分两笔扫？十分感谢！
(Excuse me, could you please split the bill into two payments? Thank you very much!)

---

## ACTION UNIT: ALIPAY-DEPOSIT-003
### TRIGGER
A hotel asks you to provide a deposit or card pre-authorization.

### ACTION
Ask which deposit methods the hotel accepts. If it offers physical-card pre-authorization, ask to use your Visa/Mastercard and confirm the hold amount and release process.

### PRECONDITION
Confirm whether the amount is a temporary authorization hold or an actual charge, which payment methods are accepted, and when/how the deposit will be released.

### RED LINE
**DO NOT** assume a universal deposit threshold, a guaranteed 3% fee, or that every hotel accepts physical-card pre-authorization. The hotel's policy, payment route, and issuer controls may differ.

### RECOVERY
If the preferred method is unavailable, ask the hotel to state its accepted alternatives and any fees in advance. Get a receipt or written confirmation of the amount and refund/release conditions.

### SHOW THIS
您好，请问押金可以用实体信用卡做预授权吗？押金金额和预计退还时间是多少？
(Hello, can I use a physical credit card for a pre-authorization hold? What is the amount and expected release time?)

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
