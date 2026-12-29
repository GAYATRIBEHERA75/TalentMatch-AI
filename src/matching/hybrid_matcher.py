
from src.matching.tfidf_matcher import (
    calculate_tfidf_similarity
)

from src.matching.skill_matcher import (
    calculate_skill_match
)


def calculate_hybrid_score(
    resume_text,
    job_description,
    candidate_skills,
    required_skills
):

    # Calculate text similarity
    text_score = calculate_tfidf_similarity(
        resume_text,
        job_description
    )

    # Calculate skill similarity
    skill_result = calculate_skill_match(
        candidate_skills,
        required_skills
    )

    skill_score = skill_result["skill_match_percentage"]

    # Combine both scores
    hybrid_score = (
        0.40 * text_score +
        0.60 * skill_score
    )

    return {
        "text_similarity": text_score,
        "skill_similarity": skill_score,
        "hybrid_score": round(hybrid_score, 2),
        "matched_skills": skill_result["matched_skills"],
        "missing_skills": skill_result["missing_skills"]
    }
