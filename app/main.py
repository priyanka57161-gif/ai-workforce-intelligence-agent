from fastapi import FastAPI
from pydantic import BaseModel
from app.agent import get_workforce_insight

app = FastAPI(
    title="AI Workforce Intelligence Assistant",
    description="An AI-powered workforce intelligence platform",
    version="1.0.0"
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
    result = get_workforce_insight(request.query)
    return result
    
