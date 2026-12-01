import unittest
from check import CHECKS, assess


class OperationsTests(unittest.TestCase):
    def test_api_success_does_not_mask_join_failure(self):
        report = assess({"tls": "pass", "api_create": "pass", "html5_join": "fail"})
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["failed_checks"], ["html5_join"])
        self.assertEqual(report["unverified_checks"], ["websocket", "media"])
        self.assertIn("HTML5", report["next_check"])

    def test_missing_client_checks_mark_result_incomplete(self):
        self.assertEqual(assess({"api_create": "pass"})["status"], "incomplete")

    def test_all_checks_are_required_for_readiness(self):
        self.assertEqual(assess(dict.fromkeys(dict(CHECKS), "pass"))["status"], "ready")

    def test_invalid_evidence_rejected(self):
        with self.assertRaises(ValueError):
            assess({"media": "maybe"})
