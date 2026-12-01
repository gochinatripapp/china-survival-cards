---
id: ssap-cn-alipay-001
title: Alipay Counter Rescue
protocol: SSAP
card_version: "3.2.1"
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
You are considering a person-to-person transfer or Red Packet as a way to test a foreign card linked to Alipay or WeChat Pay.

### ACTION
Do not use a person-to-person transfer or Red Packet as a payment-card test. Foreign-card merchant-payment support does not establish that person-to-person transfers are supported.

### PRECONDITION
A foreign card linked for merchant payments may not be eligible for person-to-person transfers or Red Packets; eligibility and restrictions depend on the wallet's current rules and account.

### RED LINE
**DO NOT** test your card by sending money to individuals. Attempting to do so may trigger risk-control flags on your account.

### RECOVERY
If you need to confirm merchant-payment functionality, use the card for a genuine, low-value purchase at a merchant that accepts the wallet. Do not make an unnecessary purchase solely to test it; keep a physical card or cash backup.

### SHOW THIS
(No script needed; check the current wallet's supported payment functions.)
