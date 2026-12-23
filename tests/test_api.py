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

    def test_workforce_question_endpoint(self):
        response = client.post(
            "/api/workforce/ask",
            json={"query": "How can we improve recruitment?"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["topic"], "recruitment")

    def test_empty_question_endpoint(self):
        response = client.post(
            "/api/workforce/ask",
            json={"query": ""}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "error")


if __name__ == "__main__":
    unittest.main()
  
