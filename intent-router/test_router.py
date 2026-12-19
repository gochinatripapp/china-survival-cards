"""Hand-labelled routing fixtures. No external model calls or discovery scores."""
import json
import unittest
from router import ROOT, CARDS, route, unit

CASES = {row["case_id"]: row for row in map(json.loads, (
    ROOT / "GCT_IAF_MULTI_TURN_INTENT_DISCOVERY_BENCHMARK_v1.0.jsonl"
).read_text(encoding="utf8").splitlines())}
LABELS = [
    ("before", "REHEARSE"),
    ("live", "announcement"),
    ("before", "REHEARSE"),
    ("before", "language"),
    ("before", "PREPARE", "didi_luggage"),
    ("live", "payment", "alipay_pending"),
    ("before", "ASSESS"),
    ("before", "PURCHASE_EVALUATION"),
]


class Check(unittest.TestCase):
    def test_dialogues(self):
        self.assertEqual(len(CASES), len(LABELS))
        for i, args in enumerate(LABELS, 1):
            with self.subTest(case=i):
                row = CASES[f"GCT-IAF-MT-{i:02d}"]
                self.assertIn(route(*args)["url"], row["expected_resource"] or [None])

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
        self.assertNotIn("ssap", route("live", "announcement"))
        self.assertIn("请帮我", route("live", "payment", "alipay_pending")["ssap"]["markdown"])

    def test_readiness(self):
        for topic, cue in [("missing_items", "unchecked"), ("independent_trip", "offline")]:
            r = route("before", "ASSESS", topic)
            self.assertIn(cue, r["action"])
            self.assertEqual(r["resource"]["access"], "free")
            self.assertEqual(r["url"], "https://gochinatrip.app/")

    def test_drill_scope(self):
        full = "https://gochinatrip.app/china-travel-rehearsal.html"
        for topic, suffix in [("multiple_scenarios", ""), ("alipay_pending", "?scenario=payment"),
                              ("didi_pickup", "?scenario=ride#setup"), ("no_internet", "?scenario=network")]:
            result = route("before", "REHEARSE", topic)
            self.assertEqual(result["url"], full + suffix)
            self.assertEqual(result["resource"]["url"], result["url"])
            for timing in ("live", "emergency"):
                live = route(timing, "REHEARSE", topic)
                self.assertIsNone(live["url"])
                self.assertNotIn("resource", live)
        self.assertIn("PDF", route("before", "REHEARSE", "multiple_scenarios")["action"])

    def test_fit(self):
        for goal in ("BOOK", "EXPLORE", "language"):
            self.assertIsNone(route("before", goal)["url"])
        self.assertEqual(route("before", "PREPARE")["url"], "https://gochinatrip.app/gct-inner.html")
        self.assertIn("scenario=ride", route(*LABELS[4])["url"])


if __name__ == "__main__":
    unittest.main()
