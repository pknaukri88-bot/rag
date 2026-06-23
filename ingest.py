from __future__ import annotations

import os
from pathlib import Path

from langchain_chroma import Chroma
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import settings


def load_documents(docs_dir: str):
    docs = []
    for path in Path(docs_dir).rglob("*"):
        if path.is_dir():
            continue
        suffix = path.suffix.lower()
        if suffix in {".txt", ".md"}:
            docs.extend(TextLoader(str(path), encoding="utf-8").load())
        elif suffix == ".pdf":
            docs.extend(PyPDFLoader(str(path)).load())
    return docs


def main() -> None:
    os.makedirs(settings.chroma_dir, exist_ok=True)
    raw_docs = load_documents(settings.docs_dir)
    if not raw_docs:
        raise RuntimeError(f"No .txt, .md, or .pdf documents found in {settings.docs_dir}")

    splitter = RecursiveCharacterTextSplitter(chunk_size=900, chunk_overlap=150)
    chunks = splitter.split_documents(raw_docs)

    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=settings.chroma_dir,
    )
    print(f"Indexed {len(chunks)} chunks from {len(raw_docs)} documents into {settings.chroma_dir}")


if __name__ == "__main__":
    main()
