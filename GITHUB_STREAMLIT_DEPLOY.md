# GitHub + Streamlit Cloud Deployment

## 1. Push this project to GitHub

```bash
git init
git add .
git commit -m "Add RAG FastAPI and Streamlit app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

## 2. Deploy on Streamlit Community Cloud

1. Open Streamlit Community Cloud.
2. Sign in with GitHub.
3. Click **Create app** / **New app**.
4. Select your GitHub repository and `main` branch.
5. Set the main file path to:

```text
streamlit_app.py
```

6. Add secrets if needed:

```toml
OPENAI_API_KEY = "your_key_here"
OPENAI_MODEL = "gpt-4o-mini"
USE_LOCAL_PIPELINE = "true"
API_URL = "http://127.0.0.1:8000"
```

7. Click **Deploy**.

## Notes

- This repository keeps the required REST API in `app/main.py`.
- `streamlit_app.py` starts the FastAPI service locally for demo deployment on Streamlit Cloud.
- For production, deploy FastAPI separately on Render, Railway, Fly.io, AWS, or Azure, then set `API_URL` in Streamlit secrets to the deployed API URL.
- Before deployment, run `python ingest.py` locally and commit the generated `chroma_db/` if you want the cloud app to use a prebuilt index. Alternatively, remove `chroma_db/` from `.gitignore`, ingest locally, then commit it.
