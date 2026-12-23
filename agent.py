from typing import Dict


class WorkforceIntelligenceAgent:
    """
    A rule-based workforce intelligence agent.
    Provides basic insights about recruitment,
    employee management, and workforce planning.
    """

    def __init__(self):
        self.knowledge_base = {
            "recruitment": (
                "Recruitment involves identifying job requirements, "
                "screening candidates, conducting interviews, "
                "and selecting suitable applicants."
            ),
            "employee retention": (
                "Employee retention can be improved through career "
                "development, employee engagement, recognition, "
                "and a positive work environment."
            ),
            "workforce planning": (
                "Workforce planning helps organizations identify "
                "current staffing needs, forecast future requirements, "
                "and manage talent effectively."
            ),
            "training": (
                "Employee training improves workforce skills, "
                "productivity, and readiness for changing business needs."
            ),
            "performance": (
                "Performance management evaluates employee contributions "
                "using goals, feedback, and measurable outcomes."
            )
        }

    def analyze_query(self, query: str) -> Dict[str, str]:
        if not query or not query.strip():
            return {
                "status": "error",
                "topic": "unknown",
                "response": "Please enter a workforce-related question."
            }

        normalized_query = query.lower().strip()

        for topic, information in self.knowledge_base.items():
            if topic in normalized_query:
                return {
                    "status": "success",
                    "topic": topic,
                    "response": information
                }

        return {
            "status": "success",
            "topic": "general",
            "response": (
                "I can help with recruitment, employee retention, "
                "workforce planning, training, and performance management. "
                "Please ask a question related to one of these topics."
            )
        }


workforce_agent = WorkforceIntelligenceAgent()


def get_workforce_insight(query: str) -> Dict[str, str]:
    return workforce_agent.analyze_query(query)
  
