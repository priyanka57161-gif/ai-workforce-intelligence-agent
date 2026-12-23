from fastapi import FastAPI
from pydantic import BaseModel

from app.agent import get_workforce_insight
from app.rag import answer_with_rag
from app.orchestrator import coordinate_workforce_agents
from app.langgraph_workflow import run_langgraph_workforce


app = FastAPI(
    title="AI Workforce Intelligence Assistant",
    description=(
        "AI-powered workforce intelligence platform "
        "with RAG and LangGraph multi-agent orchestration."
    ),
    version="1.3.0"
)


class HealthResponse(BaseModel):
    status: str
    message: str


class WorkforceQuery(BaseModel):
    query: str


@app.get("/", response_model=HealthResponse)
def home():
    return {
        "status": "success",
        "message": "AI Workforce Intelligence Assistant is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AI Workforce Intelligence Assistant"
    }


@app.post("/api/workforce/ask")
def ask_workforce_question(request: WorkforceQuery):
    """Answer questions using the workforce knowledge base."""
    return answer_with_rag(request.query)


@app.post("/api/workforce/agent")
def ask_workforce_agent(request: WorkforceQuery):
    """Answer questions using the basic workforce agent."""
    return get_workforce_insight(request.query)


@app.post("/api/workforce/multi-agent")
def ask_multi_agent_question(request: WorkforceQuery):
    """Coordinate workforce specialist agents."""
    return coordinate_workforce_agents(request.query)


@app.post("/api/workforce/langgraph")
def ask_langgraph_question(request: WorkforceQuery):
    """Run the LangGraph multi-agent workflow."""
    return run_langgraph_workforce(request.query)
    
