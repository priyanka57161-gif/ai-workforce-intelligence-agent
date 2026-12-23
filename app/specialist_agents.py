from typing import Dict, List


class BaseWorkforceAgent:
    """Base class for workforce specialist agents."""

    def __init__(self, name: str, keywords: List[str]):
        self.name = name
        self.keywords = keywords

    def can_handle(self, query: str) -> bool:
        normalized_query = query.lower()
        return any(
            keyword in normalized_query
            for keyword in self.keywords
        )

    def respond(self, query: str) -> Dict:
        raise NotImplementedError(
            "Specialist agents must implement respond()."
        )


class RecruitmentAgent(BaseWorkforceAgent):
    """Specialist agent for recruitment-related questions."""

    def __init__(self):
        super().__init__(
            "Recruitment Agent",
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

    def respond(self, query: str) -> Dict:
        return {
            "agent": self.name,
            "topic": "recruitment",
            "query": query,
            "response": (
                "Recruitment can be improved through clear job "
                "requirements, candidate sourcing, resume screening, "
                "structured interviews, and consistent selection criteria."
            )
        }


class EmployeeRetentionAgent(BaseWorkforceAgent):
    """Specialist agent for employee retention questions."""

    def __init__(self):
        super().__init__(
            "Employee Retention Agent",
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

    def respond(self, query: str) -> Dict:
        return {
            "agent": self.name,
            "topic": "employee retention",
            "query": query,
            "response": (
                "Employee retention can be strengthened through "
                "career development, recognition, employee engagement, "
                "regular feedback, and a positive workplace culture."
            )
        }


class WorkforcePlanningAgent(BaseWorkforceAgent):
    """Specialist agent for workforce planning questions."""

    def __init__(self):
        super().__init__(
            "Workforce Planning Agent",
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

    def respond(self, query: str) -> Dict:
        return {
            "agent": self.name,
            "topic": "workforce planning",
            "query": query,
            "response": (
                "Workforce planning involves forecasting staffing "
                "requirements, identifying skill gaps, evaluating "
                "current capabilities, and allocating resources "
                "to meet organizational goals."
            )
        }


recruitment_agent = RecruitmentAgent()
retention_agent = EmployeeRetentionAgent()
workforce_planning_agent = WorkforcePlanningAgent()


specialist_agents = [
    recruitment_agent,
    retention_agent,
    workforce_planning_agent
]
