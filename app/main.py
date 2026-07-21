"""
main.py
FastAPI backend — exposes a REST API so anyone (or your Streamlit
frontend) can POST a resume + job description and get back a match score.

Run locally with:
    uvicorn app.main:app --reload
Then open http://127.0.0.1:8000/docs to test it interactively.
"""

from fastapi import FastAPI
from pydantic import BaseModel

from app.matcher import analyze_match
from app.database import init_db, save_analysis, get_history
from app.ai_feedback import generate_ai_feedback

app = FastAPI(title="Resume-Job Match Analyzer API")

# Create the database table on startup
init_db()


class MatchRequest(BaseModel):
    job_title: str
    resume_text: str
    job_description: str


@app.get("/")
def root():
    return {"message": "Resume-Job Match Analyzer API is running"}


@app.post("/match")
def match(request: MatchRequest):
    """Compare a resume against a job description and return the match score."""
    result = analyze_match(request.resume_text, request.job_description)

    save_analysis(
        job_title=request.job_title,
        match_score=result["match_score"],
        matched=result["matched_skills"],
        missing=result["missing_skills"],
    )

    return result


@app.post("/match-with-ai")
def match_with_ai(request: MatchRequest):
    """Same as /match, but also returns Claude-generated personalized feedback."""
    result = analyze_match(request.resume_text, request.job_description)

    ai_feedback = generate_ai_feedback(
        resume_text=request.resume_text,
        job_description=request.job_description,
        match_score=result["match_score"],
        matched_skills=result["matched_skills"],
        missing_skills=result["missing_skills"],
    )
    result["ai_feedback"] = ai_feedback

    save_analysis(
        job_title=request.job_title,
        match_score=result["match_score"],
        matched=result["matched_skills"],
        missing=result["missing_skills"],
    )

    return result


@app.get("/history")
def history():
    """Return all past analyses (job title, score, timestamp)."""
    rows = get_history()
    return [
        {"job_title": r[0], "match_score": r[1], "created_at": r[2]}
        for r in rows
    ]
