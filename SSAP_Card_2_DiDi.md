---
id: ssap-cn-didi-002
title: DiDi Cancellation, Luggage & Communication
protocol: SSAP
card_version: "3.2.1"
schema_version: "1.0.0"
license: "LicenseRef-GoChinaTrip-Proprietary"
language: en
jurisdiction: CN-mainland
topic: [didi, ride-hailing, cancellation, luggage, communication]
applies_to: [foreign-travellers]
evidence_grade: field_observation
last_verified: 2026-11-29
content_status: published
---

# SSAP Action Card: DiDi Cancellation, Luggage & Communication

## Mandatory Metadata
- **Applies To:** Foreign travelers using DiDi in mainland China.
- **Known Limitations:** Vehicle availability, specific pickup zones, and driver behavior vary by city and time.

---

## ACTION UNIT: DIDI-LUGGAGE-001
### TRIGGER
You have 2 or more large suitcases (e.g., 28-inch+) and need to book a ride.

### ACTION
Select **Premier (专车)** or a **7-seater** vehicle class, not standard Express (快车).

### PRECONDITION
Understand that a "7-seater" describes passenger seating, not physical trunk capacity.

### RED LINE
**DO NOT** assume a larger vehicle guarantees space for all luggage. **DO NOT** force luggage into a car if it blocks the driver's vision or obstructs seatbelts.

### RECOVERY
If the car arrives and the luggage physically does not fit, do not argue. Cancel the order through the app and walk to the official taxi queue.

### SHOW THIS
我有三个大行李箱，请问您的车能全部装下吗？
(I have three large suitcases. Can your car fit all of them?)

---

## ACTION UNIT: DIDI-PICKUP-002
### TRIGGER
You are at an airport or train station and want to call a DiDi.

### ACTION
Walk to the designated "网约车" (Ride-hailing) pickup zone **before** opening the app.

### PRECONDITION
Confirm the exact terminal, floor, and pillar number matching the app's map.

### RED LINE
**DO NOT** drop the pin at the main entrance, a taxi rank, or a curb where stopping is illegal. The driver will cancel and you may be charged a fee.

### RECOVERY
If you are lost, ask airport staff for directions to the "网约车候车区" (Ride-hailing waiting area).

### SHOW THIS
你好，请问网约车上车点怎么走？
(Hello, how do I get to the ride-hailing pickup point?)

---

## ACTION UNIT: DIDI-BOARD-003
### TRIGGER
A car arrives at your pickup location.

### ACTION
Match the physical license plate, car model, and color with the app's display.

### PRECONDITION
Check the last 3-4 characters of the license plate.

### RED LINE
**NEVER** board a car if the license plate does not match. **DO NOT** trust a driver who says "I am your driver" without matching the plate. (Photos are often unreliable due to lighting).

### RECOVERY
If the car is wrong, step back to a safe area. Use the app to contact the driver or cancel and rebook.

### SHOW THIS
(No script needed, this is a visual check).

---

## ACTION UNIT: DIDI-CALL-004
### TRIGGER
Your phone rings, and it is the DiDi driver calling you.

### ACTION
If you can, answer briefly to identify the pickup issue; do not rely on spoken English being understood. Then use the in-app text chat and its translation feature where available.

### PRECONDITION
Open the DiDi in-app chat. The current DiDi China app listing describes bilingual English-Chinese messaging, but feature availability can depend on the app version and account.

### RED LINE
**DO NOT** assume the driver speaks English or that in-app translation is available in every app version. Keep the message short and specific; do not send sensitive account or payment codes.

### RECOVERY
Send a short message with your exact pickup point, a nearby landmark, and clothing description. If chat or translation is unavailable, show the Chinese script below to airport/hotel staff or ask them to help communicate. Re-check that you are standing at the app's pickup pin.

### SHOW THIS
师傅您好，我不会说中文。麻烦您通过滴滴软件发文字消息联系我，谢谢！
(Hello driver, I don't speak Chinese. Please contact me via text in the DiDi app. Thank you.)

---

## ACTION UNIT: DIDI-PIN-005
### TRIGGER
The driver asks for a code before the trip starts or after you are seated.

### ACTION
Only provide a trip-specific ride PIN displayed by the DiDi app for this active booking, and only when the app's ride-verification flow calls for it.

### PRECONDITION
Match the vehicle and license plate first. Check the app's current ride-verification prompt and follow only that trip-specific instruction.

### RED LINE
**NEVER** share an SMS login OTP, account password, or payment/bank verification code. Do not assume the last four digits of your phone number are a universal ride PIN; follow only the active trip's in-app instruction.

### RECOVERY
If the driver asks for an SMS login or payment code, refuse. Do not start the trip; move to a safe public place and contact DiDi support through the app.

### SHOW THIS
我不能提供短信登录验证码或支付验证码。请按照滴滴订单页面显示的行程验证方式操作。
(I cannot provide SMS login or payment verification codes. Please follow the trip-verification method shown in the DiDi order screen.)

---

## ACTION UNIT: DIDI-CANCEL-006
### TRIGGER
The driver cancels the order while you are waiting, or a stranger offers you a ride.

### ACTION
Check the app to confirm the order is fully cancelled. 

### PRECONDITION
Verify the order status and ensure no cancellation fee was unjustly charged.

### RED LINE
**DO NOT** accept an off-platform ride from a stranger who says "your driver cancelled." **DO NOT** pay cash to an unverified driver. You lose all GPS tracking and dispute protection.

### RECOVERY
Once the old order is confirmed dead, move the pin to a legal spot and book a new one. If it fails twice, go to the official Taxi Queue.

### SHOW THIS
请问这个订单已经取消了吗？我需要确认后再重新叫车。
(Has this order been cancelled? I need to confirm before booking another car.)
