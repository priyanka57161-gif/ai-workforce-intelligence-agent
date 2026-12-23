from typing import Dict, List

from app.specialist_agents import specialist_agents


class WorkforceOrchestrator:
    """
    Coordinates multiple workforce specialist agents.
    Routes user queries to the most relevant agent.
    """

    def __init__(self, agents=None):
        self.agents = agents or specialist_agents

    def route_query(self, query: str) -> List:
        """Identify specialist agents that can handle the query."""

        if not query or not query.strip():
            return []

        return [
            agent
            for agent in self.agents
            if agent.can_handle(query)
        ]

    def process_query(self, query: str) -> Dict:
        """Coordinate agents and combine their responses."""

        if not query or not query.strip():
            return {
                "status": "error",
                "query": query,
                "selected_agents": [],
                "responses": [],
                "response": "Please enter a workforce-related question."
            }

        selected_agents = self.route_query(query)

        if not selected_agents:
            return {
                "status": "success",
                "query": query,
                "selected_agents": [],
                "responses": [],
                "response": (
                    "No specialist agent matched your question. "
                    "Try asking about recruitment, employee retention, "
                    "or workforce planning."
                )
            }

        responses = [
            agent.respond(query)
            for agent in selected_agents
        ]

        combined_response = " ".join(
            item["response"] for item in responses
        )

        return {
            "status": "success",
            "query": query,
            "selected_agents": [
                agent.name for agent in selected_agents
            ],
            "responses": responses,
            "response": combined_response
        }


workforce_orchestrator = WorkforceOrchestrator()


def coordinate_workforce_agents(query: str) -> Dict:
    """Public function for multi-agent coordination."""
    return workforce_orchestrator.process_query(query)
  
