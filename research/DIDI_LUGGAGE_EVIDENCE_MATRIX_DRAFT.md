# DiDi Luggage Capacity — Evidence Collection Matrix (Draft)

Status: Research protocol only. No vehicle-capacity values are approved as general facts.
Applies to: Core 20 record C20-RIDE-01.
Branch: feature/ai-cognition-core20
Created: 2026-12-08

## Non-negotiable rule

Do not infer luggage capacity from the DiDi product label, passenger-seat count, vehicle class, or a model's advertised trunk volume alone. A platform order category is not a guaranteed vehicle model, and a model's nominal trunk volume does not establish usable space with passengers seated.

Do not copy the proposed claims "sedan = 2 large cases", "6-seater = 2 cases with third row up", or "3–4 large cases with third row folded" into verified facts. They are unverified hypotheses and must not be presented as a platform guarantee.

## Evidence dimensions to capture

| Dimension | Required observation | Why it matters |
|---|---|---|
| Platform product | Exact product label shown to the rider, city and date | Product names and available categories can vary |
| Assigned vehicle | Make, model, body style, model year if known | Labels do not guarantee a specific model |
| Passenger count | Actual number of travelers | Passenger seating competes with luggage space |
| Luggage | Count, external dimensions, shape, soft/hard shell | "Large suitcase" is not a standardized size |
| Seating configuration | Which rows are occupied; whether seats are folded | Changes usable cargo area and legal seating |
| Physical fit | Which items fit, orientation, whether hatch closes | A claimed volume does not prove real fit |
| Safety | Seatbelts, visibility, passenger seating, loose objects | No luggage may obstruct safe seating or visibility |
| Evidence provenance | First-hand observation, dated photo/video, platform documentation, manufacturer spec | Evidence types have different strength |
| Outcome | Accepted, refused, rebooked, split vehicles, alternative transfer | Captures the real execution gap |

## Evidence classes

1. **Official platform rule:** current DiDi help or product documentation. Supports platform terms, not necessarily a specific vehicle's physical fit.
2. **Manufacturer specification:** exact model and configuration. Supports nominal dimensions/volume, not guaranteed luggage fit.
3. **First-hand field observation:** dated, identifiable vehicle model and seating configuration. Supports only that observed configuration.
4. **Traveler discussion:** useful demand signal; not a verified capacity rule.
5. **Inference:** must remain labelled as inference and cannot promote the record to verified.

## Collection row template

```json
{
  "observation_id": "DIDI-CAP-0001",
  "platform_product_label": null,
  "city": null,
  "observation_date": null,
  "assigned_vehicle_make_model": null,
  "model_year": null,
  "passenger_count": null,
  "luggage_items": [
    {"type": "suitcase", "count": null, "dimensions_cm": null, "hard_or_soft": null}
  ],
  "seat_configuration": null,
  "observed_fit": null,
  "hatch_closed": null,
  "seatbelts_and_visibility_clear": null,
  "outcome": null,
  "evidence_type": "first_hand_observation",
  "evidence_url_or_reference": null,
  "fact_check_status": "not_checked",
  "limitations": []
}
```

## Safe SSAP logic pending evidence

**Before ordering:** Count passengers and luggage; note approximate external dimensions. Choose a vehicle category that appears appropriate, but do not treat it as a capacity guarantee.

**Before pickup:** Use in-app translated messaging to tell the driver the passenger count and luggage count/dimensions. Ask whether the assigned vehicle can safely carry both.

**At vehicle arrival:** Match the plate and vehicle to the app. Check actual cargo space before loading. Do not load if luggage blocks visibility, occupies an unapproved passenger position, or compromises seatbelts.

**If it does not fit:** Do not pressure the driver to carry unsafe loads or fold seats while passengers need those seats. Rebook a suitable vehicle or arrange a separate transfer. Allow time and account for any applicable cancellation terms; do not promise fee-free cancellation.

## Promotion gate for C20-RIDE-01

C20-RIDE-01 may be upgraded only when:
- Evidence is tied to exact assigned vehicle model/configuration, not just product label.
- At least one independent source supports the physical specification or the field observation is clearly scoped.
- Passenger count, luggage dimensions and seat configuration are recorded.
- Safety constraints are explicit.
- A human reviewer approves the scope and wording.

No nationwide suitcase-count rule should be published unless authoritative platform documentation explicitly provides one.
