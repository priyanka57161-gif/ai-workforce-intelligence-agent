
import unittest

from app.specialist_agents import (
    RecruitmentAgent,
    EmployeeRetentionAgent,
    WorkforcePlanningAgent
)


class TestSpecialistAgents(unittest.TestCase):

    def test_recruitment_agent_prompt(self):
        agent = RecruitmentAgent()

        prompt = agent.create_prompt(
            query="How can we improve recruitment?",
            context="Recruitment includes candidate screening."
        )

        self.assertIn("Recruitment Specialist Agent", prompt)
        self.assertIn("candidate screening", prompt)

    def test_retention_agent_prompt(self):
        agent = EmployeeRetentionAgent()

        prompt = agent.create_prompt(
            query="How can we improve employee retention?",
            context="Recognition improves employee engagement."
        )

        self.assertIn("Employee Retention Specialist Agent", prompt)
        self.assertIn("Recognition improves employee engagement.", prompt)

    def test_workforce_planning_agent_prompt(self):
        agent = WorkforcePlanningAgent()

        prompt = agent.create_prompt(
            query="How can we improve workforce planning?",
            context="Skill gap analysis supports planning."
        )

        self.assertIn("Workforce Planning Specialist Agent", prompt)
        self.assertIn("Skill gap analysis supports planning.", prompt)

    def test_recruitment_agent_response(self):
        agent = RecruitmentAgent()

        result = agent.respond(
            "How can we improve recruitment?"
        )

        self.assertEqual(result["agent"], "Recruitment Agent")
        self.assertEqual(result["topic"], "recruitment")
        self.assertIn("recruitment", result["response"].lower())


if __name__ == "__main__":
    unittest.main()
  
