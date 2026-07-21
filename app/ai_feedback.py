"""
ai_feedback.py
Adds a real Gen AI / LLM component to the project: sends the resume +
job description to Google Gemini and gets back personalized,
natural-language feedback — not just a skill list, but actual advice.

Requires a free Gemini API key, set as an environment variable:
    export GEMINI_API_KEY="your-key-here"      (Mac/Linux)
    set GEMINI_API_KEY=your-key-here           (Windows cmd)

Get a free API key at: https://aistudio.google.com/
"""

import os
from google import genai


def generate_ai_feedback(resume_text: str, job_description: str, match_score: float,
                          matched_skills: list, missing_skills: list) -> str:
    """
    Calls Gemini to generate personalized feedback on the resume-job fit.
    Returns a natural-language string with suggestions.
    """
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return (
            "⚠️ No GEMINI_API_KEY found. Set it as an environment variable "
            "to enable AI-generated feedback. (Skill-based matching above still works "
            "without this.)"
        )

    client = genai.Client(api_key=api_key)

    prompt = f"""You are a helpful career advisor reviewing a resume against a job description.

Match score: {match_score}%
Matched skills: {', '.join(matched_skills) if matched_skills else 'none'}
Missing skills: {', '.join(missing_skills) if missing_skills else 'none'}

Resume:
{resume_text}

Job Description:
{job_description}

In under 150 words, give the candidate:
1. One honest sentence on how strong this match is
2. Two concrete, specific suggestions to improve their resume for this exact role
3. One quick tip on what to emphasize if they get an interview

Be direct and practical, not generic."""

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
    )
    return response.text


if __name__ == "__main__":
    # Quick manual test (requires GEMINI_API_KEY to be set)
    feedback = generate_ai_feedback(
        resume_text="Python, Machine Learning, PyTorch, OpenCV, SQL, Git",
        job_description="Looking for someone with Python, Java, REST APIs, AWS, SQL",
        match_score=55.0,
        matched_skills=["python", "sql"],
        missing_skills=["java", "rest api", "aws"],
    )
    print(feedback)
