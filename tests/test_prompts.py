import unittest

from app.prompts import (
    WORKFORCE_SYSTEM_PROMPT,
    get_workforce_prompt,
    build_workforce_prompt
)


class TestWorkforcePrompts(unittest.TestCase):

    def test_system_prompt_exists(self):
        self.assertIn(
            "AI Workforce Intelligence Assistant",
            WORKFORCE_SYSTEM_PROMPT
        )

    def test_recruitment_prompt(self):
        prompt = get_workforce_prompt("recruitment")
        self.assertIn("Recruitment Specialist Agent", prompt)

    def test_employee_retention_prompt(self):
        prompt = get_workforce_prompt("employee retention")
        self.assertIn("Employee Retention Specialist Agent", prompt)

    def test_workforce_planning_prompt(self):
        prompt = get_workforce_prompt("workforce planning")
        self.assertIn("Workforce Planning Specialist Agent", prompt)

    def test_unknown_topic_uses_system_prompt(self):
        prompt = get_workforce_prompt("unknown topic")
        self.assertEqual(prompt, WORKFORCE_SYSTEM_PROMPT)

    def test_build_prompt_with_context(self):
        prompt = build_workforce_prompt(
            query="How can we improve recruitment?",
            topic="recruitment",
            context="Recruitment includes candidate screening."
        )

        self.assertIn("How can we improve recruitment?", prompt)
        self.assertIn("Recruitment includes candidate screening.", prompt)
        self.assertIn("Recruitment Specialist Agent", prompt)

    def test_build_prompt_without_context(self):
        prompt = build_workforce_prompt(
            query="Explain workforce planning.",
            topic="workforce planning"
        )

        self.assertIn("No relevant context available.", prompt)

    def test_empty_query_raises_error(self):
        with self.assertRaises(ValueError):
            build_workforce_prompt(
                query="",
                topic="recruitment"
            )


if __name__ == "__main__":
    unittest.main()
  
