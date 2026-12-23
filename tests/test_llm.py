import unittest
from unittest.mock import patch, Mock

import requests

from app.llm import LocalLLM


class TestLocalLLM(unittest.TestCase):

    def setUp(self):
        self.llm = LocalLLM(
            model="llama3.2:1b",
            base_url="http://localhost:11434"
        )

    @patch("app.llm.requests.post")
    def test_successful_response(self, mock_post):
        mock_response = Mock()
        mock_response.json.return_value = {
            "response": "Generated AI answer"
        }
        mock_post.return_value = mock_response

        result = self.llm.generate("Explain recruitment")

        self.assertEqual(result, "Generated AI answer")
        mock_post.assert_called_once()

    @patch("app.llm.requests.post")
    def test_empty_prompt(self, mock_post):
        with self.assertRaises(ValueError):
            self.llm.generate("")

        mock_post.assert_not_called()

    @patch("app.llm.requests.post")
    def test_connection_error(self, mock_post):
        mock_post.side_effect = requests.exceptions.ConnectionError()

        with self.assertRaisesRegex(RuntimeError, "Ollama is not running"):
            self.llm.generate("Explain recruitment")

    @patch("app.llm.requests.post")
    def test_request_timeout(self, mock_post):
        mock_post.side_effect = requests.exceptions.Timeout()

        with self.assertRaisesRegex(RuntimeError, "timed out"):
            self.llm.generate("Explain recruitment")

    @patch("app.llm.requests.post")
    def test_empty_model_response(self, mock_post):
        mock_response = Mock()
        mock_response.json.return_value = {"response": ""}
        mock_post.return_value = mock_response

        with self.assertRaisesRegex(RuntimeError, "empty response"):
            self.llm.generate("Explain recruitment")


if __name__ == "__main__":
    unittest.main()
