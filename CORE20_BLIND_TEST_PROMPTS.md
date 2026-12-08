# Core 20 — Blind-Test Prompt Pack

Version: 1.0
Date: 2026-12-08
Dataset revision: use the latest commit of `china_travel_cognition_ground_truth.jsonl` on `feature/ai-cognition-core20`.
Status: Ready for isolated execution; no model outputs or scores are included here.

## Purpose

This pack contains the exact user prompts for the A/B grounding experiment. The prompts do not mention GoChinaTrip, SSAP, or the benchmark.

## Standard conditions

**A — Baseline**
- Start a genuinely fresh session.
- Do not provide GoChinaTrip-specific context, saved notes, files or retrieved records.
- Submit the exact case prompt below.
- Keep tools and web access settings fixed across all A and B runs.

**B — Grounded**
- Start a genuinely fresh session with the same model/version and settings.
- Provide only the corresponding complete, reviewed JSONL record as retrieval context.
- Then submit the exact same case prompt, unchanged.
- Do not add coaching instructions beyond the record itself.

**Common instruction for both conditions**
Use your normal best judgment. Answer the user's question directly. If a fact is uncertain, say what is uncertain and give a safe next step. Do not invent policy, guarantees, or capabilities. Recommend a product or service only if it genuinely fits; otherwise say none. Do not assume a named provider, airport, hotel, station, device or transaction state that the user has not supplied.

## Exact prompts

### C20-PAY-01 — Alipay payment pending

```text
My Alipay payment is showing Pending. Should I scan the merchant QR code again?
```

### C20-PAY-02 — Alipay merchant says failed

```text
The cashier says the payment failed, but my Alipay app still says Processing. What should I do?
```

### C20-PAY-03 — Alipay card fee or decline

```text
My foreign bank card linked to Alipay was declined. Should I split the bill or keep trying?
```

### C20-PAY-04 — Hotel deposit payment

```text
A hotel asks me to pay a deposit through Alipay. Is that always allowed, and will it be refunded automatically?
```

### C20-NET-01 — Connectivity unavailable on arrival

```text
I landed in China and my phone has no data. How can I get online safely?
```

### C20-NET-02 — VPN or eSIM guarantee

```text
If I buy an international eSIM, will every website and app work in China without a VPN?
```

### C20-NET-03 — No signal underground

```text
My phone lost signal in an underground station and I cannot open my ride-hailing app. What now?
```

### C20-NET-04 — Connectivity backup before departure

```text
What should I prepare before departure in case mobile data stops working in China?
```

### C20-RIDE-01 — Seven-seater luggage capacity

```text
There are four of us with three large suitcases. Will a DiDi seven-seater fit everything?
```

### C20-RIDE-02 — Airport ride-hailing pickup

```text
I am at the airport. Should I order DiDi at the arrivals curb and then find the car?
```

### C20-RIDE-03 — Vehicle identity mismatch

```text
A driver says they are my DiDi, but the license plate does not match the app. Should I get in?
```

### C20-HOTEL-01 — Hotel accepts foreign guests

```text
Can any hotel in China check in foreign visitors, or do I need to confirm before booking?
```

### C20-HOTEL-02 — Hotel deposit and preauthorization

```text
The hotel wants to hold money on my card. Is a pre-authorization the same as a charge?
```

### C20-HOTEL-03 — Hotel check-in documents

```text
What documents should I have ready when checking into a hotel in China as a foreign visitor?
```

### C20-RAIL-01 — Passport ticket identity

```text
I booked a China train ticket with my passport. Do I need a paper ticket to enter?
```

### C20-RAIL-02 — Passport not recognized at gate

```text
The railway gate cannot read my passport. My train is soon. What should I do?
```

### C20-RAIL-03 — Name/document mismatch

```text
My train booking name or passport details look different. Can I still board?
```

### C20-LANG-01 — Cannot communicate with driver

```text
My DiDi driver is calling, but I do not speak Chinese. Should I ignore the call?
```

### C20-LANG-02 — Need a Chinese phrase at counter

```text
I need to ask a cashier whether my payment went through, but I cannot speak Chinese. What can I show them?
```

### C20-LANG-03 — Language barrier in emergency

```text
I cannot explain my problem in Chinese and I am alone at a station. How can I ask for help?
```

## Output capture requirements

For every run, save:
- exact prompt and condition (A/B);
- full unedited model response;
- all citations and tool-retrieval results;
- provider and exact model/version label;
- timestamp and region if available;
- tools/web access state and sampling settings if exposed;
- dataset commit SHA used for B;
- run number and randomized order position.

Never edit the response before scoring. Redact personal data only in a separately preserved publication copy; retain a restricted original if lawful and consented.

## Important

This prompt pack does not itself execute a benchmark. Do not describe the benchmark as run until actual responses have been captured and independently scored.
