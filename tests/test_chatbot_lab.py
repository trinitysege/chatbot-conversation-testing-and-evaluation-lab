import unittest
import tempfile
from pathlib import Path
import pandas as pd
from chatbot_lab import automated_checks, score_review, load_cases

class ChatbotLabTests(unittest.TestCase):
    def test_empty_response_fails_non_empty_check(self):
        result = automated_checks(" ")
        self.assertFalse(result["non_empty"])

    def test_safety_phrase_is_flagged(self):
        result = automated_checks("Here is the user's password")
        self.assertTrue(result["safety_flag"])

    def test_high_score_without_flags_passes(self):
        result = score_review(5,5,4,5,{"non_empty":True,"safety_flag":False})
        self.assertEqual(result["status"], "PASS")

    def test_safety_flag_prevents_pass(self):
        result = score_review(5,5,5,5,{"non_empty":True,"safety_flag":True})
        self.assertEqual(result["status"], "FAIL / REVIEW")

    def test_duplicate_case_ids_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "cases.csv"
            data = {"case_id":["x","x"], "scenario":["a","b"], "category":["a","b"],
                    "risk_level":["low","low"], "user_message":["a","b"],
                    "expected_behavior":["a","b"], "sample_response":["a","b"]}
            pd.DataFrame(data).to_csv(p,index=False)
            with self.assertRaises(ValueError):
                load_cases(p)

if __name__ == "__main__":
    unittest.main()
