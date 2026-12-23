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


if __name__ == "__main__":
    unittest.main()
    
