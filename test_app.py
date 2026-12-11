import unittest
from app import check_eligibility, load_scholarships

class EligibilityTests(unittest.TestCase):
    def test_matching_student_results_are_sorted(self):
        student = {"name":"Test","state":"Telangana","category":"OBC","annual_income":180000,"marks_percentage":82}
        result = check_eligibility(student, load_scholarships())
        self.assertGreaterEqual(len(result), 1)
        self.assertEqual(result[0]["amount"], max(x["amount"] for x in result))

    def test_high_income_has_no_matches(self):
        student = {"name":"Test","state":"Telangana","category":"OBC","annual_income":900000,"marks_percentage":95}
        self.assertEqual(check_eligibility(student, load_scholarships()), [])

if __name__ == "__main__":
    unittest.main()
