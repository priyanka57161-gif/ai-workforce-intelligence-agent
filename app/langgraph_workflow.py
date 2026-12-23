from typing import TypedDict, List, Dict, Any

from langgraph.graph import StateGraph, START, END

from app.specialist_agents import specialist_agents
from app.rag import answer_with_rag


class WorkforceState(TypedDict):
    query: str
    selected_agents: List[str]
    responses: List[Dict[str, Any]]
    retrieved_documents: List[Dict[str, Any]]
    rag_response: str
    response: str


def retrieve_workforce_knowledge(state: WorkforceState) -> WorkforceState:
    """Retrieve relevant information from the workforce knowledge base."""

    rag_result = answer_with_rag(state["query"])

    return {
        **state,
        "retrieved_documents": rag_result["retrieved_documents"],
        "rag_response": rag_result["response"]
    }


def classify_query(state: WorkforceState) -> WorkforceState:
    """Identify specialist agents for the user's query."""

    selected = [
        agent
        for agent in specialist_agents
        if agent.can_handle(state["query"])
    ]

    return {
        **state,
        "selected_agents": [agent.name for agent in selected]
    }


def run_specialist_agents(state: WorkforceState) -> WorkforceState:
    """Run specialist agents with retrieved knowledge context."""

    query = state["query"]
    context = state["rag_response"]

    selected = [
        agent
        for agent in specialist_agents
        if agent.name in state["selected_agents"]
    ]

    responses = []

    for agent in selected:
        prompt = agent.create_prompt(
            query=query,
            context=context
        )

        agent_result = agent.respond(query)

        agent_result["prompt"] = prompt
        agent_result["context_used"] = context

        responses.append(agent_result)

    specialist_response = " ".join(
        item["response"] for item in responses
    )

    combined_response = (
        f"{specialist_response} "
        f"Knowledge base context: {context}"
    )

    return {
        **state,
        "responses": responses,
        "response": combined_response
    }


def handle_unknown_query(state: WorkforceState) -> WorkforceState:
    """Handle queries without a matching specialist agent."""

    return {
        **state,
        "responses": [],
        "response": (
            "No specialist agent matched your question. "
            + state["rag_response"]
        )
    }


def choose_next_step(state: WorkforceState) -> str:
    """Route workflow based on specialist agent selection."""

    if state["selected_agents"]:
        return "specialists"

    return "fallback"


def build_workforce_graph():
    """Build and compile the contextual RAG multi-agent workflow."""

    workflow = StateGraph(WorkforceState)

    workflow.add_node("retrieve", retrieve_workforce_knowledge)
    workflow.add_node("classify", classify_query)
    workflow.add_node("specialists", run_specialist_agents)
    workflow.add_node("fallback", handle_unknown_query)

    workflow.add_edge(START, "retrieve")
    workflow.add_edge("retrieve", "classify")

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
    """Run the contextual RAG multi-agent workflow."""

    if not query or not query.strip():
        return {
            "status": "error",
            "query": query,
            "selected_agents": [],
            "responses": [],
            "retrieved_documents": [],
            "rag_response": "",
            "response": "Please enter a workforce-related question."
        }

    initial_state = {
        "query": query,
        "selected_agents": [],
        "responses": [],
        "retrieved_documents": [],
        "rag_response": "",
        "response": ""
    }

    result = workforce_graph.invoke(initial_state)

    return {
        "status": "success",
        **result
    }
    
