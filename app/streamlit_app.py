"""
streamlit_app.py
Pure-Python web UI. No HTML/CSS/JS needed — Streamlit builds the
webpage for you from these Python function calls.

Run locally with:
    streamlit run app/streamlit_app.py
"""

import streamlit as st
from matcher import analyze_match  # when run via `streamlit run`, this file's folder is on the path
from ai_feedback import generate_ai_feedback

st.set_page_config(page_title="Resume-Job Match Analyzer", page_icon="🎯")

st.title("🎯 Resume-Job Match Analyzer")
st.write(
    "Paste your resume text and a job description below. "
    "This tool scores how well they match and shows which skills you're missing."
)

job_title = st.text_input("Job Title (e.g. Associate Software Engineer)")

col1, col2 = st.columns(2)
with col1:
    resume_text = st.text_area("Your Resume (paste text)", height=300)
with col2:
    job_text = st.text_area("Job Description (paste text)", height=300)

use_ai = st.checkbox("Also generate AI feedback (uses Gemini API, needs GEMINI_API_KEY set)")

if st.button("Analyze Match", type="primary"):
    if not resume_text or not job_text:
        st.warning("Please paste both your resume and the job description.")
    else:
        result = analyze_match(resume_text, job_text)

        st.subheader(f"Match Score: {result['match_score']}%")
        st.progress(min(int(result["match_score"]), 100))

        c1, c2 = st.columns(2)
        with c1:
            st.success("✅ Matched Skills")
            st.write(", ".join(result["matched_skills"]) or "None found")
        with c2:
            st.error("❌ Missing Skills")
            st.write(", ".join(result["missing_skills"]) or "None — great fit!")

        st.caption(
            f"Text similarity: {result['text_similarity']}% | "
            f"Skill overlap: {result['skill_overlap']}%"
        )

        if use_ai:
            with st.spinner("Asking AI for personalized feedback..."):
                feedback = generate_ai_feedback(
                    resume_text=resume_text,
                    job_description=job_text,
                    match_score=result["match_score"],
                    matched_skills=result["matched_skills"],
                    missing_skills=result["missing_skills"],
                )
            st.subheader("🤖AI Feedback")
            st.write(feedback)
