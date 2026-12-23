import unittest

from app.agent import get_workforce_insight


class TestWorkforceAgent(unittest.TestCase):

    def test_recruitment_query(self):
        result = get_workforce_insight(
            "How can we improve recruitment?"
        )
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["topic"], "recruitment")

    def test_employee_retention_query(self):
        result = get_workforce_insight(
            "How can we improve employee retention?"
        )
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["topic"], "employee retention")

    def test_workforce_planning_query(self):
        result = get_workforce_insight(
            "Explain workforce planning"
        )
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["topic"], "workforce planning")

    def test_empty_query(self):
        result = get_workforce_insight("")
        self.assertEqual(result["status"], "error")

    def test_general_query(self):
        result = get_workforce_insight(
            "Tell me about something unrelated"
        )
        self.assertEqual(result["topic"], "general")


if __name__ == "__main__":
    unittest.main()
    
