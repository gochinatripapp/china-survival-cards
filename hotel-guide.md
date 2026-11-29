---
id: ssap-cn-hotel-006
title: Hotel Check-in & Deposits
protocol: SSAP
card_version: "3.2.0"
schema_version: "1.0.0"
language: en
jurisdiction: CN-mainland
topic: [hotel, accommodation, check-in, deposit, rejection]
applies_to: [foreign-travellers]
evidence_grade: field_observation
last_verified: 2026-11-29
content_status: published
---

# SSAP Action Card: Hotel Check-in & Deposits

## Mandatory Metadata
- **Applies To:** Foreign travelers checking into Chinese hotels.
- **Known Limitations:** Deposit policies and legal registration capabilities vary strictly by hotel brand.

---

## ACTION UNIT: HOTEL-BOOKING-001
### TRIGGER
You are booking a hotel online.

### ACTION
Filter for **"Foreign Guest Friendly" (涉外酒店)**.

### PRECONDITION
Check the booking page carefully. 4- and 5-star international chains are almost always compliant.

### RED LINE
**DO NOT** book budget chains, local homestays, or random Airbnbs without verifying they have the legal license to register foreign passports.

### RECOVERY
If rejected, contact your booking platform (e.g., Trip.com) immediately.

---

## ACTION UNIT: HOTEL-REJECTION-002
### TRIGGER
You arrive at a hotel, but the front desk illegally refuses to accept your foreign passport.

### ACTION
Step aside, open the Trip.com (or booking platform) app, and call their English customer service.

### PRECONDITION
Have your booking confirmation ready.

### RED LINE
**DO NOT** argue or fight with the receptionist. It will not solve the problem. 
**DO NOT** hand over your passport and walk away.

### RECOVERY
Let the platform force the hotel to comply, or demand the platform move you to a compliant hotel for free.

### SHOW THIS
(This is handled via English customer service on the phone).

---

## ACTION UNIT: HOTEL-DEPOSIT-003
### TRIGGER
The front desk asks for a 1,000–3,000 RMB deposit at check-in.

### ACTION
Hand the front desk your **physical Visa or Mastercard** for a pre-authorization hold.

### PRECONDITION
Confirm the hotel accepts physical card pre-authorizations.

### RED LINE
**AVOID** using Alipay or WeChat for large deposits if possible. It may incur the 3% platform fee and trigger risk-control.
**DO NOT** pay cash unless you have no other option.

### RECOVERY
If the physical card is declined, ask if cash is accepted or use a different card.

### SHOW THIS
你好，我想用实体信用卡刷预授权交押金，请问可以吗？
(Hello, I would like to use my physical credit card for a pre-authorization deposit. Is that okay?)

---

## ACTION UNIT: HOTEL-PAYMENT-004
### TRIGGER
You try to pay with a foreign card at the hotel, and the terminal declines it.

### ACTION
Ask the front desk to try a different payment terminal, or switch to Alipay/WeChat.

### PRECONDITION
Ensure your Alipay/WeChat is working.

### RED LINE
**DO NOT** repeatedly swipe the same physical card if the terminal says "Declined". It may trigger a lock on your card.
**DO NOT** assume the hotel is trying to scam you. Foreign card network routing in China is notoriously unstable.

### RECOVERY
If all digital wallets and cards fail, ask if they accept cash (RMB).

### SHOW THIS
我的卡刷不出来，请问可以用支付宝或现金吗？
(My card is not working, can I use Alipay or cash?)
