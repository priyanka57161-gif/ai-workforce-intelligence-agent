from typing import TypedDict, List, Dict, Any

from langgraph.graph import StateGraph, START, END

from app.specialist_agents import specialist_agents


class WorkforceState(TypedDict):
    query: str
    selected_agents: List[str]
    responses: List[Dict[str, Any]]
    response: str


def classify_query(state: WorkforceState) -> WorkforceState:
    """Identify specialist agents for the user's query."""

    query = state["query"]

    selected = [
        agent
        for agent in specialist_agents
        if agent.can_handle(query)
    ]

    return {
        **state,
        "selected_agents": [agent.name for agent in selected]
    }


def run_specialist_agents(state: WorkforceState) -> WorkforceState:
    """Execute all selected specialist agents."""

    query = state["query"]

    selected = [
        agent
        for agent in specialist_agents
        if agent.name in state["selected_agents"]
    ]

    responses = [
        agent.respond(query)
        for agent in selected
    ]

    combined_response = " ".join(
        item["response"] for item in responses
    )

    return {
        **state,
        "responses": responses,
        "response": combined_response
    }


def handle_unknown_query(state: WorkforceState) -> WorkforceState:
    """Handle queries without a matching specialist."""

    return {
        **state,
        "responses": [],
        "response": (
            "No specialist agent matched your question. "
            "Try asking about recruitment, employee retention, "
            "or workforce planning."
        )
    }


def choose_next_step(state: WorkforceState) -> str:
    """Route the workflow based on agent selection."""

    if state["selected_agents"]:
        return "specialists"

    return "fallback"


def build_workforce_graph():
    """Build and compile the LangGraph workflow."""

    workflow = StateGraph(WorkforceState)

    workflow.add_node("classify", classify_query)
    workflow.add_node("specialists", run_specialist_agents)
    workflow.add_node("fallback", handle_unknown_query)

    workflow.add_edge(START, "classify")

    workflow.add_conditional_edges(
        "classify",
        choose_next_step,
        {
            "specialists": "specialists",
            "fallback": "fallback"
        }
    )

    workflow.add_edge("specialists", END)
    workflow.add_edge("fallback", END)

    return workflow.compile()


workforce_graph = build_workforce_graph()


def run_langgraph_workforce(query: str) -> Dict[str, Any]:
    """Run the workforce multi-agent LangGraph workflow."""

    if not query or not query.strip():
        return {
            "status": "error",
            "query": query,
            "selected_agents": [],
            "responses": [],
            "response": "Please enter a workforce-related question."
        }

    initial_state = {
        "query": query,
        "selected_agents": [],
        "responses": [],
        "response": ""
    }

    result = workforce_graph.invoke(initial_state)

    return {
        "status": "success",
        **result
    }
  
