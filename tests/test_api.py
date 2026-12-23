import unittest

from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)


class TestWorkforceAPI(unittest.TestCase):

    def test_home_endpoint(self):
        response = client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "success")

    def test_health_endpoint(self):
        response = client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "healthy")

    def test_rag_workforce_question(self):
        response = client.post(
            "/api/workforce/ask",
            json={"query": "How can organizations improve recruitment?"}
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "success")
        self.assertTrue(data["retrieved_documents"])
        self.assertIn("recruitment", data["response"].lower())

    def test_rag_empty_question(self):
        response = client.post(
            "/api/workforce/ask",
            json={"query": ""}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "error")

    def test_rule_based_agent_endpoint(self):
        response = client.post(
            "/api/workforce/agent",
            json={"query": "Explain workforce planning"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "success")
        self.assertEqual(response.json()["topic"], "workforce planning")

    def test_rule_based_agent_empty_question(self):
        response = client.post(
            "/api/workforce/agent",
            json={"query": ""}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "error")

    def test_multi_agent_recruitment(self):
        response = client.post(
            "/api/workforce/multi-agent",
            json={"query": "How can we improve recruitment and hiring?"}
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "success")
        self.assertIn("Recruitment Agent", data["selected_agents"])
        self.assertTrue(data["responses"])

    def test_multi_agent_employee_retention(self):
        response = client.post(
            "/api/workforce/multi-agent",
            json={"query": "How can we improve employee retention?"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "Employee Retention Agent",
            response.json()["selected_agents"]
        )

    def test_multi_agent_workforce_planning(self):
        response = client.post(
            "/api/workforce/multi-agent",
            json={"query": "How can we improve workforce planning?"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            "Workforce Planning Agent",
            response.json()["selected_agents"]
        )

    def test_multi_agent_empty_question(self):
        response = client.post(
            "/api/workforce/multi-agent",
            json={"query": ""}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "error")

    def test_multi_agent_unknown_question(self):
        response = client.post(
            "/api/workforce/multi-agent",
            json={"query": "Tell me about space exploration"}
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "success")
        self.assertEqual(data["selected_agents"], [])
        self.assertIn("No specialist agent matched", data["response"])

    def test_langgraph_recruitment_endpoint(self):
        response = client.post(
            "/api/workforce/langgraph",
            json={"query": "How can we improve recruitment and hiring?"}
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "success")
        self.assertIn("Recruitment Agent", data["selected_agents"])
        self.assertTrue(data["responses"])

    def test_langgraph_empty_question(self):
        response = client.post(
            "/api/workforce/langgraph",
            json={"query": ""}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "error")


if __name__ == "__main__":
    unittest.main()
    
