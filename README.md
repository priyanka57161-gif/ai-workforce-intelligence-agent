# AI-Powered Workforce Intelligence & Multi-Agent Assistant

An AI-powered workforce intelligence platform that uses Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), specialist agents, and LangGraph orchestration to answer workforce-related questions.

## Project Overview

This project demonstrates how AI can support workforce decision-making through knowledge retrieval, intelligent query routing, and specialized AI agents.

It provides workforce insights related to recruitment, employee retention, workforce planning, employee training, performance management, employee engagement, and skill gap analysis.

## Key Features

- **LLM Integration:** Supports local LLM response generation using Ollama and Llama 3.2.
- **RAG Pipeline:** Retrieves relevant workforce knowledge and uses it as contextual information.
- **Multi-Agent Architecture:** Includes Recruitment, Employee Retention, and Workforce Planning specialist agents.
- **LangGraph Workflow:** Uses a state-based workflow with conditional routing.
- **Prompt Engineering:** Uses structured prompts to guide specialist agent responses.
- **REST API:** Provides workforce intelligence endpoints using FastAPI.
- **Knowledge Retrieval:** Uses TF-IDF and cosine similarity to identify relevant workforce information.
- **Fallback Responses:** Supports rule-based responses when local LLM integration is disabled.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM | Ollama, Llama 3.2 |
| AI Framework | LangChain |
| Agent Orchestration | LangGraph |
| Retrieval | TF-IDF, Scikit-learn |
| API Framework | FastAPI |
| Database | SQLite |
| Testing | Pytest, Unittest, HTTPX |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |

## Project Architecture

1. User submits a workforce-related query.
2. The application retrieves relevant information from its knowledge base.
3. The query is classified and routed to an appropriate specialist agent.
4. The specialist agent uses the retrieved context and configured prompt.
5. When enabled, the local Ollama model generates an AI response.
6. The application returns the workforce insight through the API.

## Specialist Agents

### Recruitment Agent
Provides insights on recruitment strategies, candidate sourcing, resume screening, and candidate selection.

### Employee Retention Agent
Provides insights on employee engagement, retention strategies, and workplace improvement.

### Workforce Planning Agent
Provides insights on workforce requirements, resource planning, and skill gap analysis.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application information |
| GET | `/health` | Health check |
| POST | `/api/workforce/ask` | RAG-based workforce question answering |
| POST | `/api/workforce/agent` | Workforce specialist insights |
| POST | `/api/workforce/multi-agent` | Multi-agent coordination |
| POST | `/api/workforce/langgraph` | LangGraph workflow execution |

## Local LLM Configuration

The project supports local LLM generation through Ollama without requiring a paid API key.

Set the following environment variables:

```bash
USE_LOCAL_LLM=true
OLLAMA_MODEL=llama3.2:1b
OLLAMA_BASE_URL=http://localhost:11434
```

Make sure Ollama is installed and the selected model is available locally.

## Installation

Clone the repository:

```bash
git clone https://github.com/priyanka57161-gif/ai-workforce-intelligence-agent.git
cd ai-workforce-intelligence-agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI application:

```bash
uvicorn app.main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Testing

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

GitHub Actions is configured to run automated tests on repository changes.

## Learning Outcomes

- Local LLM integration using Ollama.
- Prompt engineering and contextual AI responses.
- Retrieval-based question answering.
- Multi-agent system design.
- LangGraph workflow orchestration.
- REST API development using FastAPI.
- Automated testing and CI/CD practices.

## Future Enhancements

- Embedding-based semantic retrieval.
- Persistent vector database integration.
- Advanced agent collaboration.
- Workforce analytics dashboard.
- Additional specialist agents.

## Author

**Priyanka**

GitHub: [priyanka57161-gif](https://github.com/priyanka57161-gif)
