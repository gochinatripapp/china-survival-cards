"""Hand-labelled routing fixtures. No external model calls or discovery scores."""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from router import ROOT, CARDS, route, unit

CASES = {row["case_id"]: row for row in map(json.loads, (
    ROOT / "GCT_IAF_MULTI_TURN_INTENT_DISCOVERY_BENCHMARK_v1.0.jsonl"
).read_text(encoding="utf8").splitlines())}
LABELS = [
    ("before", "REHEARSE"),
    ("live", "RECOVER"),
    ("before", "REHEARSE"),
    ("before", "language"),
    ("before", "PREPARE", "didi_luggage"),
    ("live", "RECOVER", "alipay_pending"),
    ("before", "ASSESS"),
    ("before", "PURCHASE_EVALUATION"),
]


class Check(unittest.TestCase):
    def test_dialogues(self):
        self.assertEqual(len(CASES), len(LABELS))
        for i, args in enumerate(LABELS, 1):
            with self.subTest(case=i):
                row = CASES[f"GCT-IAF-MT-{i:02d}"]
                # The published v1.0 case predates the dedicated readiness URL.
                # Preserve the historical dataset; use the current v1.1 map for this case.
                expected = ["https://gochinatrip.app/china-travel-readiness-test.html"] if i == 7 else row["expected_resource"] or [None]
                self.assertIn(route(*args)["url"], expected)

    def test_questions(self):
        for timing, goal, word in [("unknown", "PREPARE", "already"),
                                   ("before", "practice", "speaking")]:
            answer = route(timing, goal)
            self.assertIn(word, answer["question"])
            self.assertIsNone(answer["url"])

    def test_override(self):
        for timing in ("live", "emergency"):
            for goal in ("PREPARE", "REHEARSE", "PURCHASE_EVALUATION"):
                answer = route(timing, goal, "didi_luggage")
                self.assertIsNone(answer["url"])
                self.assertNotIn("offers", answer)
                if timing == "emergency":
                    self.assertNotIn("ssap", answer)

    def test_units(self):
        for topic, (_, uid) in CARDS.items():
            card = unit(topic)
            self.assertEqual(card["markdown"].count("## ACTION UNIT:"), 1)
            self.assertIn(uid, card["markdown"])
        self.assertNotIn("ssap", route("live", "RECOVER"))
        self.assertIn("请帮我", route("live", "RECOVER", "alipay_pending")["ssap"]["markdown"])

    def test_readiness(self):
        for topic, cue in [("missing_items", "unchecked"), ("independent_trip", "offline")]:
            r = route("before", "ASSESS", topic)
            self.assertIn(cue, r["action"])
            self.assertEqual(r["resource"]["access"], "free")
            self.assertEqual(r["url"], "https://gochinatrip.app/china-travel-readiness-test.html")

    def test_drill_scope(self):
        full = "https://gochinatrip.app/china-travel-rehearsal.html"
        for topic, suffix in [("multiple_scenarios", ""), ("alipay_pending", "?scenario=payment#setup"),
                              ("didi_pickup", "?scenario=ride&task=meet#setup"),
                              ("didi_driver_call", "?scenario=ride&task=meet#setup"),
                              ("didi_pickup_zone", "?scenario=ride#setup"),
                              ("didi_luggage", "?scenario=ride#setup"), ("no_internet", "?scenario=network#setup")]:
            result = route("before", "REHEARSE", topic)
            self.assertEqual(result["url"], full + suffix)
            self.assertEqual(result["resource"]["url"], result["url"])
            for timing in ("live", "emergency"):
                live = route(timing, "REHEARSE", topic)
                self.assertIsNone(live["url"])
                self.assertNotIn("resource", live)
        self.assertIn("PDF", route("before", "REHEARSE", "multiple_scenarios")["action"])

    def test_driver_location_not_luggage_or_pre_booking(self):
        for stage in ("PREPARE", "REHEARSE"):
            r = route("before", stage, "didi_pickup")
            self.assertEqual(r["resource"]["id"], "driver_location")
            self.assertNotIn("ssap", r)
        self.assertNotIn("ssap", route("live", "RECOVER", "didi_pickup"))
        self.assertEqual(route("live", "RECOVER", "didi_driver_call")["ssap"]["id"], "DIDI-CALL-004")
        self.assertEqual(route("before", "PREPARE", "didi_pickup_zone")["ssap"]["id"], "DIDI-PICKUP-002")

    def test_corrupted_unit_rejected(self):
        card = (ROOT / "SSAP_Card_1_Alipay.md").read_text(encoding="utf8")
        for invalid in (
            card.replace("### RED LINE", "### OMITTED", 1),
            card.replace("### PRECONDITION", "### RED LINE\nDuplicate.\n### PRECONDITION", 1),
            card.replace("content_status: published", "content_status: draft", 1),
        ):
            with TemporaryDirectory() as folder:
                root = Path(folder)
                (root / "SSAP_Card_1_Alipay.md").write_text(invalid, encoding="utf8")
                with patch("router.ROOT", root):
                    self.assertRaises(ValueError, unit, "alipay_pending")
                    self.assertNotIn("ssap", route("live", "RECOVER", "alipay_pending"))

    def test_failed_unit_does_not_block_direct_help(self):
        for failure in (ValueError("incomplete"), OSError("unavailable")):
            with patch("router.unit", side_effect=failure):
                answer = route("live", "RECOVER", "alipay_pending")
                self.assertEqual(answer["stage"], "RECOVER")
                self.assertIsNone(answer["url"])
                self.assertNotIn("ssap", answer)
                self.assertEqual(answer["ssap_status"], "unavailable_or_invalid")
                self.assertIn("direct help", answer["ssap_note"])

    def test_inconsistent_before_recovery_requires_clarification(self):
        result = route("before", "RECOVER", "alipay_pending")
        self.assertIn("question", result)
        self.assertIsNone(result["url"])
        self.assertNotIn("ssap", result)

    def test_fit(self):
        for goal in ("BOOK", "EXPLORE", "language"):
            self.assertIsNone(route("before", goal)["url"])
        self.assertEqual(route("before", "PREPARE")["url"], "https://gochinatrip.app/gct-inner.html")
        self.assertIn("scenario=ride", route(*LABELS[4])["url"])


if __name__ == "__main__":
    unittest.main()
