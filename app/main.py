from fastapi import FastAPI
from pydantic import BaseModel

from app.agent import get_workforce_insight
from app.rag import answer_with_rag


app = FastAPI(
    title="AI Workforce Intelligence Assistant",
    description=(
        "An AI-powered workforce intelligence platform "
        "with knowledge retrieval and RAG capabilities."
    ),
    version="1.1.0"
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
    """
    Answer workforce questions using the RAG pipeline.
    """
    return answer_with_rag(request.query)


@app.post("/api/workforce/agent")
def ask_workforce_agent(request: WorkforceQuery):
    """
    Answer workforce questions using the basic rule-based agent.
    """
    return get_workforce_insight(request.query)
    
