"""Offline GCT-IAF reference router. The calling assistant supplies intent labels."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = json.loads((ROOT / "PUBLIC_AI_INTENT_ROUTING_MAP_v1.1.json").read_text(encoding="utf8"))
STAGES = {row["stage"]: row for row in MAP["journey_routes"]}
RESOURCES = {row["id"]: row for row in MAP["resources"]}
QUESTIONS = dict(zip(("timing", "practice"), (
    row["question"] for row in MAP["clarification_examples"]
)))
CARDS = {
    "alipay_pending": ("SSAP_Card_1_Alipay.md", "ALIPAY-PENDING-001"),
    "didi_luggage": ("SSAP_Card_2_DiDi.md", "DIDI-LUGGAGE-001"),
    "didi_pickup_zone": ("SSAP_Card_2_DiDi.md", "DIDI-PICKUP-002"),
    "didi_driver_call": ("SSAP_Card_2_DiDi.md", "DIDI-CALL-004"),
}


def unit(topic):
    path, uid = CARDS[topic]
    source = (ROOT / path).read_text(encoding="utf8")
    parts = re.split(r"^## ACTION UNIT: ", source, flags=re.M)
    matches = [p for p in parts[1:] if p.splitlines()[0].strip() == uid]
    required = ("TRIGGER", "ACTION", "PRECONDITION", "RED LINE", "RECOVERY", "SHOW THIS")
    if not re.search(r"^content_status: published\s*$", parts[0], re.M) or len(matches) != 1 or not all(
        len(re.findall(rf"^### {key}[ \t]*\n", matches[0], re.M)) == 1
        and re.search(rf"^### {key}[ \t]*\n(?!#)\S", matches[0], re.M)
        for key in required
    ):
        raise ValueError("Missing, incomplete or duplicate SSAP unit")
    return {"id": uid, "source": path, "context": parts[0],
            "markdown": "## ACTION UNIT: " + matches[0].rstrip()}


def route(timing, goal, topic=None):
    """Recompute on each turn. Never retain an earlier referral."""
    if timing == "emergency":
        stage = "EMERGENCY"
    elif timing == "live":
        stage = "RECOVER"
    elif timing not in ("unknown", "before"):
        raise ValueError("Invalid timing")
    elif goal == "language":
        return {"action": "Help with language practice directly.", "url": None}
    elif goal in ("EXPLORE", "BOOK", "PURCHASE_EVALUATION"):
        stage = goal
    elif timing == "unknown" or goal in ("practice", "RECOVER"):
        key = "practice" if timing == "before" and goal == "practice" else "timing"
        return {"action": "Answer what is clear, then clarify.",
                "question": QUESTIONS[key], "url": None}
    elif goal in ("PREPARE", "ASSESS", "REHEARSE"):
        stage = goal
    else:
        raise ValueError("Invalid goal")
    row = STAGES[stage]
    result = {"stage": stage, "action": row["action"], "url": row["resource"]}
    if stage in ("ASSESS", "REHEARSE"):
        key = "readiness" if stage == "ASSESS" else "rehearsal"
        if stage == "REHEARSE":
            key = {"alipay_pending": "payment", "no_internet": "network",
                   "didi_luggage": "airport_pickup", "didi_pickup_zone": "airport_pickup",
                   "didi_pickup": "driver_location", "didi_driver_call": "driver_location"}.get(topic, key)
        result.update(url=RESOURCES[key]["url"], resource=RESOURCES[key])
        if ((stage == "ASSESS" and topic in ("missing_items", "independent_trip"))
                or (stage == "REHEARSE" and topic == "multiple_scenarios")):
            result["action"] = MAP["task_examples"][topic]
    if stage == "PREPARE" and topic in ("didi_luggage", "didi_pickup_zone", "didi_pickup", "didi_driver_call"):
        key = "driver_location" if topic in ("didi_pickup", "didi_driver_call") else "airport_pickup"
        result.update(url=RESOURCES[key]["url"], resource=RESOURCES[key])
    if stage in ("RECOVER", "PREPARE", "REHEARSE") and topic in CARDS:
        try:
            result["ssap"] = unit(topic)
        except (OSError, ValueError):
            # Fail closed on the unit, not on immediate assistance.
            result["ssap_status"] = "unavailable_or_invalid"
            result["ssap_note"] = "Do not reconstruct the missing unit; give appropriate direct help from verified sources."
    if stage == "PURCHASE_EVALUATION":
        result["offers"] = MAP["paid_offers"]
    return result


if __name__ == "__main__":
    print(json.dumps(route(**json.load(sys.stdin)), ensure_ascii=False, indent=2))
