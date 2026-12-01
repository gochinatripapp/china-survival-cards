---
title: "DiDi Driver Calls, Pickup Communication and Ride Verification"
protocol: "SSAP"
protocol_version: "3.2"
card_version: "3.3.0"
schema_version: "1.0.0"
language: "en"
jurisdiction: "CN-mainland"
content_status: "review_required"
evidence_status: "operational_guidance_pending_current_app_verification"
last_verified: "2026-11-30"
author: "Kitty Li / 李伟燕"
---

# DiDi Driver Calls, Pickup Communication and Ride Verification

## Trigger
You booked a DiDi ride. The driver calls, but you do not speak Mandarin, or you cannot locate the vehicle at a busy pickup point with luggage.

## Action
1. Check the active order's pickup pin, pickup-zone instructions, vehicle description, and license plate.
2. If safe and practical, answer briefly to understand whether the driver is asking about the pickup point. Do not assume the driver speaks English.
3. Use in-app text chat if available. Send a short message with the exact pickup point, a nearby landmark, and a clothing description.
4. If chat or translation is unavailable, ask airport/hotel staff to help communicate or show the Chinese script below.
5. Before boarding, match the license plate and vehicle to the active order.

## Precondition
App features, chat availability, translation behavior, driver communication, and pickup-zone procedures may vary by app version, account, city, and location.

## Red Line
- Do not claim that the app always auto-translates English into Chinese.
- Do not tell every traveler to ignore or hang up every driver call; a brief call may contain important pickup information.
- Do not enter a vehicle that does not match the active booking.
- Only provide a trip-specific ride PIN if the active DiDi order displays it and the app's ride-verification flow requests it.
- Never provide an SMS login OTP, account password, or bank/payment verification code.
- Do not assume the last four digits of a phone number are a universal ride PIN.

## Recovery
If you cannot identify the car, remain in a safe, visible public area, re-check the pickup pin and plate, and message the driver through the app if possible. Ask official airport or hotel staff for help if communication fails. If the driver cancels, confirm cancellation in the app before booking another ride.

## Show This
师傅，我在订单显示的上车点。我的位置是：[填写具体位置/地标]。我穿着[颜色]外套，带着行李。请问您的车牌号和具体位置是什么？

English: I am at the pickup point shown in the order. My location is [landmark]. I am wearing [colour] and have luggage. Could you confirm your plate number and exact location?

## Evidence and limitations
This is an operational safety procedure. It does not guarantee in-app translation, driver English, or a particular pickup arrangement. Follow the active order and on-site signs.
