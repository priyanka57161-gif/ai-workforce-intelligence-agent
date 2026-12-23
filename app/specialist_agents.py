import os
from typing import Dict, List

from app.prompts import build_workforce_prompt
from app.llm import generate_ai_response


class BaseWorkforceAgent:
    """Base class for workforce specialist agents."""

    def __init__(
        self,
        name: str,
        topic: str,
        keywords: List[str]
    ):
        self.name = name
        self.topic = topic
        self.keywords = keywords

    def can_handle(self, query: str) -> bool:
        normalized_query = query.lower()

        return any(
            keyword in normalized_query
            for keyword in self.keywords
        )

    def create_prompt(self, query: str, context: str = "") -> str:
        return build_workforce_prompt(
            query=query,
            topic=self.topic,
            context=context
        )

    def respond(self, query: str, context: str = "") -> Dict:
        raise NotImplementedError(
            "Specialist agents must implement respond()."
        )

    def generate_response(
        self,
        query: str,
        context: str,
        fallback_response: str
    ) -> Dict:
        prompt = self.create_prompt(query, context)

        use_local_llm = (
            os.getenv("USE_LOCAL_LLM", "false").lower() == "true"
        )

        if use_local_llm:
            try:
                response = generate_ai_response(prompt)
                response_source = "ollama"
            except RuntimeError as error:
                response = (
                    f"{fallback_response} "
                    f"Local LLM unavailable: {error}"
                )
                response_source = "fallback"
        else:
            response = fallback_response
            response_source = "rule-based"

        return {
            "agent": self.name,
            "topic": self.topic,
            "query": query,
            "prompt": prompt,
            "context_used": context,
            "response": response,
            "response_source": response_source
        }


class RecruitmentAgent(BaseWorkforceAgent):
    """Specialist agent for recruitment-related questions."""

    def __init__(self):
        super().__init__(
            "Recruitment Agent",
            "recruitment",
            [
                "recruitment",
                "hiring",
                "candidate",
                "interview",
                "resume",
                "applicant",
                "talent acquisition"
            ]
        )

    def respond(self, query: str, context: str = "") -> Dict:
        return self.generate_response(
            query,
            context,
            (
                "Recruitment can be improved through clear job "
                "requirements, candidate sourcing, resume screening, "
                "structured interviews, and consistent selection criteria."
            )
        )


class EmployeeRetentionAgent(BaseWorkforceAgent):
    """Specialist agent for employee retention questions."""

    def __init__(self):
        super().__init__(
            "Employee Retention Agent",
            "employee retention",
            [
                "retention",
                "employee engagement",
                "employee satisfaction",
                "attrition",
                "turnover",
                "workplace culture",
                "employee motivation"
            ]
        )

    def respond(self, query: str, context: str = "") -> Dict:
        return self.generate_response(
            query,
            context,
            (
                "Employee retention can be strengthened through "
                "career development, recognition, employee engagement, "
                "regular feedback, and a positive workplace culture."
            )
        )


class WorkforcePlanningAgent(BaseWorkforceAgent):
    """Specialist agent for workforce planning questions."""

    def __init__(self):
        super().__init__(
            "Workforce Planning Agent",
            "workforce planning",
            [
                "workforce planning",
                "staffing",
                "skill gap",
                "resource allocation",
                "headcount",
                "workforce demand",
                "capacity planning"
            ]
        )

    def respond(self, query: str, context: str = "") -> Dict:
        return self.generate_response(
            query,
            context,
            (
                "Workforce planning involves forecasting staffing "
                "requirements, identifying skill gaps, evaluating "
                "current capabilities, and allocating resources "
                "to meet organizational goals."
            )
        )


recruitment_agent = RecruitmentAgent()
retention_agent = EmployeeRetentionAgent()
workforce_planning_agent = WorkforcePlanningAgent()


specialist_agents = [
    recruitment_agent,
    retention_agent,
    workforce_planning_agent
]
