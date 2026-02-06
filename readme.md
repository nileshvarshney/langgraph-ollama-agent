# LangGraph + Ollama AI Agent (Docker)

This project demonstrates how to build and run a **local AI agent** using **LangGraph** with **Ollama** as the LLM runtime, fully containerized using **Docker Compose**.

The setup is ideal for:
- Local / offline LLM development
- Agentic AI experiments (routing, tools, memory)
- Data engineering agents (QA, schema exploration, SQL generation)

---

## Architecture Overview

```
┌─────────────────┐        ┌────────────────────┐
│ LangGraph Agent │  --->  │ Ollama LLM Server   │
│ (Python)        │        │ (Local Models)     │
└─────────────────┘        └────────────────────┘
        Docker Network (service name: ollama)
```

---

## Prerequisites

- Docker Desktop (v24+ recommended)
- Docker Compose v2
- ~8 GB RAM (for 7B models; 3B models work with less)

Verify:
```bash
docker version
docker compose version
```

---

## Project Structure

```
langgraph-ollama-agent/
├── docker-compose.yml
└── agent/
    ├── Dockerfile
    ├── requirements.txt
    └── main.py
```

---

## Step-by-Step Setup

### 1. Start containers
```bash
docker compose up -d --build
```

---

### 2. Pull a model (first run only)
Models must be pulled **inside the Ollama container**.

```bash
docker exec -it ollama ollama pull qwen2.5:7b-instruct
```

Smaller / faster alternatives:
```bash
docker exec -it ollama ollama pull qwen2.5:3b-instruct
docker exec -it ollama ollama pull llama3.2:3b-instruct
```

Verify:
```bash
docker exec -it ollama ollama list
```

---

### 3. Run the agent
```bash
docker logs -f langgraph-agent
```

---

## Configuration

Defined in `docker-compose.yml`:
```yaml
environment:
  - OLLAMA_BASE_URL=http://ollama:11434
  - OLLAMA_MODEL=qwen2.5:7b-instruct
```

---

## Troubleshooting

### Model not found (404)
```bash
docker exec -it ollama ollama list
docker exec -it ollama ollama pull <exact_model_name>
```

### Connection refused
Always use:
```
http://ollama:11434
```
inside Docker containers (never localhost).

---

## Cleanup

```bash
docker compose down
docker compose down -v   # removes downloaded models
```

---

## Next Enhancements
- Multi-node LangGraph agents
- Tool calling (SQL, APIs)
- FastAPI or Streamlit UI
- Enterprise guardrails

---

## License
MIT
