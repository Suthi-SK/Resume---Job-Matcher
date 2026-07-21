"""
matcher.py
Core logic: compares a resume against a job description and returns
a match score + list of matched/missing skills.

Uses only Python + scikit-learn (TF-IDF + cosine similarity) — no
deep NLP libraries needed, so it's lightweight and easy to understand.
"""

import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# A starter skills taxonomy. Expand this list anytime — it's just Python lists.
SKILL_TAXONOMY = [
    "python", "java", "javascript", "typescript", "c++", "c",
    "sql", "nosql", "mongodb", "postgresql", "mysql", "sqlite",
    "machine learning", "deep learning", "computer vision", "nlp",
    "pytorch", "tensorflow", "scikit-learn", "keras", "opencv",
    "pandas", "numpy", "matplotlib",
    "rest api", "fastapi", "flask", "django", "node.js", "react",
    "git", "github", "docker", "kubernetes", "aws", "gcp", "azure",
    "linux", "agile", "oop", "data structures", "algorithms", "dbms",
    "html", "css", "streamlit", "cloud deployment", "ci/cd",
]


def extract_skills(text: str) -> set:
    """Find which known skills appear in a block of text (case-insensitive)."""
    text_lower = text.lower()
    found = set()
    for skill in SKILL_TAXONOMY:
        # word-boundary-ish match so "c" doesn't match inside "vector"
        pattern = r"(?<![a-zA-Z])" + re.escape(skill) + r"(?![a-zA-Z])"
        if re.search(pattern, text_lower):
            found.add(skill)
    return found


def compute_similarity(resume_text: str, job_text: str) -> float:
    """TF-IDF + cosine similarity between resume and job description."""
    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform([resume_text, job_text])
    score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return round(float(score) * 100, 2)


def analyze_match(resume_text: str, job_text: str) -> dict:
    """Main function: returns match %, matched skills, missing skills."""
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)

    similarity_score = compute_similarity(resume_text, job_text)

    # Blend TF-IDF similarity with skill overlap for a more meaningful score
    skill_overlap_pct = (
        round(len(matched) / len(job_skills) * 100, 2) if job_skills else 0
    )
    final_score = round((similarity_score * 0.4) + (skill_overlap_pct * 0.6), 2)

    return {
        "match_score": final_score,
        "text_similarity": similarity_score,
        "skill_overlap": skill_overlap_pct,
        "matched_skills": matched,
        "missing_skills": missing,
    }


if __name__ == "__main__":
    # Quick manual test
    sample_resume = """
    Python, C (Basics). Machine Learning, Deep Learning, Computer Vision, GANs.
    PyTorch, OpenCV, Pandas, Numpy, Scikit-learn, Matplotlib. OOP, Data Structures,
    SQL, DBMS. Git, GitHub.
    """
    sample_job = """
    Requirements: Proficiency in Python, Java, or JavaScript. Understanding of
    OOP, data structures, algorithms. Familiarity with SQL/NoSQL databases and
    REST APIs. Basic knowledge of Git.
    """
    result = analyze_match(sample_resume, sample_job)
    print(result)
