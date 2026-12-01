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
A hotel asks for a large deposit (e.g., 1,000 - 3,000 RMB).

### ACTION
Hand the front desk your physical Visa/Mastercard for a pre-authorization hold.

### PRECONDITION
Confirm the hotel accepts physical card pre-authorizations.

### RED LINE
**AVOID** using Alipay or WeChat for large hotel deposits if possible. It may incur the 3% platform fee, and high amounts may occasionally trigger risk-control limits depending on your card issuer.

### RECOVERY
If the physical card fails, ask if cash is accepted for the deposit or use a different card.

### SHOW THIS
你好，我想用实体信用卡刷预授权交押金，请问可以吗？
(Hello, I would like to use my physical credit card for a pre-authorization deposit. Is that okay?)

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
