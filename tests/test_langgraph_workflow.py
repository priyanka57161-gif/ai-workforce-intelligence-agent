import unittest

from app.langgraph_workflow import run_langgraph_workforce


class TestLangGraphWorkflow(unittest.TestCase):

    def test_recruitment_query(self):
        result = run_langgraph_workforce(
            "How can we improve recruitment and hiring?"
        )

        self.assertEqual(result["status"], "success")
        self.assertIn(
            "Recruitment Agent",
            result["selected_agents"]
        )
        self.assertTrue(result["responses"])
        self.assertIn("recruitment", result["response"].lower())

    def test_employee_retention_query(self):
        result = run_langgraph_workforce(
            "How can we improve employee retention?"
        )

        self.assertEqual(result["status"], "success")
        self.assertIn(
            "Employee Retention Agent",
            result["selected_agents"]
        )

    def test_workforce_planning_query(self):
        result = run_langgraph_workforce(
            "How can we improve workforce planning?"
        )

        self.assertEqual(result["status"], "success")
        self.assertIn(
            "Workforce Planning Agent",
            result["selected_agents"]
        )

    def test_multiple_agents(self):
        result = run_langgraph_workforce(
            "Improve recruitment and employee retention"
        )

        self.assertEqual(result["status"], "success")
        self.assertIn(
            "Recruitment Agent",
            result["selected_agents"]
        )
        self.assertIn(
            "Employee Retention Agent",
            result["selected_agents"]
        )
        self.assertEqual(len(result["responses"]), 2)

    def test_unknown_query(self):
        result = run_langgraph_workforce(
            "Tell me about space exploration"
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["selected_agents"], [])
        self.assertIn(
            "No specialist agent matched",
            result["response"]
        )

    def test_empty_query(self):
        result = run_langgraph_workforce("")

        self.assertEqual(result["status"], "error")
        self.assertEqual(result["selected_agents"], [])
        self.assertEqual(result["responses"], [])


if __name__ == "__main__":
    unittest.main()
  
