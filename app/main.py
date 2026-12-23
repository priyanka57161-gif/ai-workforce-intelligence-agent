from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="AI Workforce Intelligence Assistant",
    description="An AI-powered workforce intelligence platform",
    version="1.0.0"
)


class HealthResponse(BaseModel):
    status: str
    message: str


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
  
