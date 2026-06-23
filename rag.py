from __future__ import annotations

from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from app.config import settings


PROMPT = ChatPromptTemplate.from_template(
    """You are a careful RAG assistant. Answer only from the provided context.
If the context does not contain the answer, say you do not know from the provided documents.
Cite the source names in plain text when useful.

Context:
{context}

Question: {question}

Grounded answer:"""
)


def _embedding_model():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


def _format_docs(docs: list[Document]) -> str:
    chunks: list[str] = []
    for idx, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page")
        page_text = f", page {page}" if page is not None else ""
        chunks.append(f"[Source {idx}: {source}{page_text}]\n{doc.page_content}")
    return "\n\n".join(chunks)


def _extractive_answer(question: str, docs: list[Document]) -> str:
    if not docs:
        return "I do not know from the provided documents."
    context = "\n\n".join(doc.page_content.strip() for doc in docs[:2])
    return (
        "Based on the retrieved documents, the most relevant context is:\n\n"
        f"{context}\n\n"
        "Set OPENAI_API_KEY to enable a synthesized answer from the same grounded context."
    )


class RAGPipeline:
    def __init__(self) -> None:
        self.vectorstore = Chroma(
            persist_directory=settings.chroma_dir,
            embedding_function=_embedding_model(),
        )
        self.retriever = self.vectorstore.as_retriever(search_kwargs={"k": settings.top_k})
        self.llm = None
        if settings.openai_api_key:
            self.llm = ChatOpenAI(model=settings.openai_model, temperature=0)

    def ask(self, question: str) -> dict:
        docs = self.retriever.invoke(question)
        if self.llm:
            messages = PROMPT.format_messages(context=_format_docs(docs), question=question)
            answer = self.llm.invoke(messages).content
        else:
            answer = _extractive_answer(question, docs)

        sources = []
        for doc in docs:
            sources.append(
                {
                    "source": doc.metadata.get("source", "unknown"),
                    "page": doc.metadata.get("page"),
                    "content_preview": doc.page_content[:280].replace("\n", " "),
                }
            )
        return {"answer": answer, "sources": sources}
