import json
from pathlib import Path
import unittest
from run_demo import event_summary, rsvp_summary, metric_summary

DATA = json.loads(Path(__file__).with_name("synthetic-fixtures.json").read_text())


class DemoTests(unittest.TestCase):
    def test_event_duplicate_and_distinct_session(self):
        out = event_summary(DATA["events"])
        self.assertEqual(len(out["accepted_candidates"]), 2)
        self.assertEqual(len(out["review_queue"]), 2)

    def test_missing_timezone_fails(self):
        item = dict(DATA["events"][0], start="2027-01-09T10:00:00")
        self.assertEqual(len(event_summary([item])["accepted_candidates"]), 0)

    def test_bad_source_fails(self):
        item = dict(DATA["events"][0], source="javascript:example")
        self.assertEqual(len(event_summary([item])["accepted_candidates"]), 0)

    def test_rsvp_no_double_count_and_conflict_hold(self):
        out = rsvp_summary(DATA["rsvps"])
        self.assertEqual(out["submission_rows"], 6)
        self.assertEqual(out["valid_distinct_requests"], 2)
        self.assertEqual(out["requested_party_slots"], 5)
        self.assertIsNone(out["actual_attendance"])
        self.assertIsNone(out["confirmed_guests"])
        self.assertEqual(len(out["review_queue"]), 3)

    def test_invalid_party_size(self):
        self.assertEqual(rsvp_summary([{"contact_code":"demo", "party_size":True}])["valid_distinct_requests"], 0)

    def test_missing_metric_not_zero(self):
        out = metric_summary(DATA["metrics"])
        self.assertEqual(out["delivered"]["complete_total"], 1650)
        self.assertEqual(out["total_clicks"]["complete_total"], 90)
        self.assertEqual(out["website_sessions"]["known_sum"], 18)
        self.assertIsNone(out["website_sessions"]["complete_total"])
        self.assertEqual(out["website_sessions"]["coverage"], "1/2")

    def test_negative_metric_rejected(self):
        with self.assertRaises(ValueError):
            metric_summary([{"delivered": -1}])


if __name__ == "__main__":
    unittest.main()
