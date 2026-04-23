# Chatbot Backend (FastAPI)

A simple FastAPI chatbot backend using OpenAI, with request validation, domain-based prompts, logging, and JSON-based chat history storage.

## Features
- `POST /chat` to get chatbot responses
- `GET /chat/history` to retrieve stored conversations
- `GET /health` for health check
- Pydantic validation (`query`, `max_tokens`, `domain`)
- Domain switching (`general`, `finance`)

## Run locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload