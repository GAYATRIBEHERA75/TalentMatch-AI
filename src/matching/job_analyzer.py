
from src.skills.skill_extractor import extract_skills


def analyze_job_description(job_text):

    if not isinstance(job_text, str):
        raise TypeError("Job description must be a string.")

    if not job_text.strip():
        raise ValueError("Job description cannot be empty.")

    # Extract technical skills from the job description
    required_skills = extract_skills(job_text)

    # Calculate total required skills
    total_skills = len(required_skills)

    result = {
        "required_skills": required_skills,
        "total_skills": total_skills,
        "job_description": job_text
    }

    return result
