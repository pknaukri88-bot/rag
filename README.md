# RAG FastAPI + Streamlit Service

A minimal retrieval-augmented generation app using LangChain, Chroma, FastAPI, and Streamlit.

## What is included

- `GET /health` — service status
- `POST /ask` — accepts a question and returns a grounded answer with sources
- `streamlit_app.py` — web UI for asking questions
- `ingest.py` — indexes `.txt`, `.md`, and `.pdf` files from `data/`

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Add your documents to `data/`, then index them:

```bash
python ingest.py
```

Run the API:

```bash
uvicorn app.main:app --reload
```

Test the API:

```bash
curl -X POST http://127.0.0.1:8000/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What is the refund policy?"}'
```

Run Streamlit locally:

```bash
streamlit run streamlit_app.py
```

## Deploy to GitHub + Streamlit Cloud

See [`GITHUB_STREAMLIT_DEPLOY.md`](GITHUB_STREAMLIT_DEPLOY.md).

In Streamlit Cloud, use this main file path:

```text
streamlit_app.py
```

## Optional LLM

Set `OPENAI_API_KEY` in `.env` or Streamlit secrets to use OpenAI via LangChain. Without it, the app still retrieves sources and returns a simple extractive grounded answer.
