import unittest

from domain import EXAMPLE, analyse


class TestRouting(unittest.TestCase):
    def test_critical_item_first(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["next"], "F01-26")
        self.assertEqual(result["queue"][0]["unit"], "U06")
        self.assertIn("variant 2", result["queue"][0]["next"])

    def test_pause_and_refer(self):
        entry = {"id": "F01-40", "rounds": 2}
        task = analyse({"unresolved": [entry]})["queue"][0]
        self.assertIn("Pause", task["next"])
        self.assertIn("08-integrated-reports.md", task["lesson"])

    def test_repeated_record_rejected(self):
        with self.assertRaises(ValueError):
            analyse({"unresolved": EXAMPLE["unresolved"] * 2})

    def test_no_errors_reported_does_not_imply_success(self):
        self.assertIn("coverage", analyse({"unresolved": []})["next"])
