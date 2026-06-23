from fastapi import FastAPI, HTTPException

from app.rag import RAGPipeline
from app.schemas import AskRequest, AskResponse

app = FastAPI(title="RAG FastAPI Service", version="1.0.0")
rag = RAGPipeline()


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(payload: AskRequest) -> AskResponse:
    try:
        result = rag.ask(payload.question)
        return AskResponse(**result)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
