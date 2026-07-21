# Resume-Job Match Analyzer

An AI-powered tool that scores how well a resume matches a job description,
and lists exactly which skills are matched vs missing. Built after
personally struggling to figure out fit across multiple job postings.

**Tech stack:** Python, scikit-learn (NLP/TF-IDF), FastAPI (REST API),
SQLite (database), Streamlit (frontend), deployed on Render + Streamlit Cloud.

---

## How it works

1. `app/matcher.py` — Core logic. Extracts known technical skills from
   text and uses TF-IDF + cosine similarity to score overall relevance.
2. `app/database.py` — Logs every analysis (job title, score, timestamp)
   to a local SQLite file, so you have history.
3. `app/main.py` — FastAPI REST API. Exposes `POST /match` and `GET /history`.
4. `app/streamlit_app.py` — Simple web UI, pure Python, no HTML/CSS/JS.

---

## Run it locally

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Streamlit app (the easy way — start here)
```bash
cd app
streamlit run streamlit_app.py
```
This opens a browser tab where you paste your resume + a job description
and get an instant match score.

### 3. (Optional) Run the FastAPI backend separately
```bash
uvicorn app.main:app --reload
```
Then open **http://127.0.0.1:8000/docs** — FastAPI auto-generates an
interactive page where you can test the `/match` endpoint directly.

---

## Deploy it live (free, so you can put a real link on your resume)

### Streamlit Cloud (for the UI)
1. Push this folder to a public GitHub repo
2. Go to [share.streamlit.io](https://share.streamlit.io), sign in with GitHub
3. Select your repo, set the main file path to `app/streamlit_app.py`
4. Click Deploy — you'll get a live public URL in ~2 minutes

### Render (for the API, optional but recommended)
1. Go to [render.com](https://render.com), sign in with GitHub
2. New → Web Service → select this repo
3. Build command: `pip install -r requirements.txt`
4. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Deploy — you get a live API URL like `https://your-app.onrender.com`

---

## What to put on your resume

> **Resume-Job Match Analyzer** — Built an NLP tool using Python and
> scikit-learn (TF-IDF, cosine similarity) to score resume-job fit and
> identify skill gaps. Exposed the model via a FastAPI REST API with
> SQLite logging, and deployed a Streamlit frontend on the cloud.
> [live link] | [GitHub link]

---

## Ideas to extend it further (optional, for later)
- Accept PDF resume uploads directly (using `PyPDF2` or `pdfplumber`)
- Expand the skills taxonomy in `matcher.py`
- Add a bar chart of matched vs missing skills using `matplotlib`
- Add user login so multiple people can track their own history
