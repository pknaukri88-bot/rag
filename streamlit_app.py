from __future__ import annotations

import os
import subprocess
import sys
import time
from typing import Any

import requests
import streamlit as st


st.set_page_config(page_title="RAG Q&A", page_icon="🔎", layout="wide")

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")
USE_LOCAL_PIPELINE = os.getenv("USE_LOCAL_PIPELINE", "true").lower() == "true"


def start_local_api() -> None:
    """Start FastAPI locally when running on Streamlit Community Cloud.

    Streamlit Cloud runs one Streamlit process, so this starts uvicorn as a
    child process for demo deployments. For production, deploy FastAPI as a
    separate service and set API_URL to that service URL.
    """
    if "api_started" not in st.session_state:
        subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        st.session_state.api_started = True
        time.sleep(2)


def call_api(question: str) -> dict[str, Any]:
    response = requests.post(f"{API_URL}/ask", json={"question": question}, timeout=120)
    response.raise_for_status()
    return response.json()


st.title("🔎 RAG Q&A Assistant")
st.caption("Ask questions over the indexed documents. Answers are grounded with source snippets.")

with st.sidebar:
    st.header("Deployment")
    st.write("FastAPI endpoint:")
    st.code(API_URL)
    st.write("For Streamlit Cloud demos, keep `USE_LOCAL_PIPELINE=true` to start the bundled FastAPI service.")
    st.write("For production, deploy FastAPI separately and set `API_URL` in Streamlit secrets.")

if USE_LOCAL_PIPELINE:
    start_local_api()

question = st.text_input("Question", placeholder="What is the refund policy?")
ask_clicked = st.button("Ask", type="primary")

if ask_clicked and question.strip():
    with st.spinner("Retrieving context and generating answer..."):
        try:
            result = call_api(question.strip())
        except Exception as exc:
            st.error(f"Request failed: {exc}")
        else:
            st.subheader("Answer")
            st.write(result.get("answer", ""))

            sources = result.get("sources", [])
            if sources:
                st.subheader("Sources")
                for idx, source in enumerate(sources, start=1):
                    label = source.get("source", "unknown")
                    page = source.get("page")
                    if page is not None:
                        label = f"{label}, page {page}"
                    with st.expander(f"Source {idx}: {label}"):
                        st.write(source.get("content_preview", ""))
elif ask_clicked:
    st.warning("Enter a question first.")
