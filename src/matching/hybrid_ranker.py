
from src.matching.hybrid_matcher import calculate_hybrid_score

from src.explainability.match_explainer import explain_match


def rank_candidates_hybrid(candidates, job_description, required_skills):

    if not isinstance(candidates, list):
        raise TypeError("Candidates must be a list.")

    if not isinstance(job_description, str) or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    if not isinstance(required_skills, list):
        raise TypeError("Required skills must be a list.")

    ranked_candidates = []

    for candidate in candidates:

        if not isinstance(candidate, dict):
            raise TypeError("Each candidate must be a dictionary.")

        if "name" not in candidate or "resume_text" not in candidate:
            raise ValueError(
                "Candidate must contain name and resume_text."
            )

        candidate_skills = candidate.get("skills", [])

        result = calculate_hybrid_score(
            candidate["resume_text"],
            job_description,
            candidate_skills,
            required_skills
        )

        explanation = explain_match(result)

        ranked_candidates.append({
            "name": candidate["name"],
            "text_similarity": result["text_similarity"],
            "skill_similarity": result["skill_similarity"],
            "hybrid_score": result["hybrid_score"],
            "matched_skills": result["matched_skills"],
            "missing_skills": result["missing_skills"],
            "explanation": explanation
        })

    ranked_candidates.sort(
        key=lambda candidate: candidate["hybrid_score"],
        reverse=True
    )

    return ranked_candidates
