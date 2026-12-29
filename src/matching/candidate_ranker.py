
from src.matching.tfidf_matcher import (
    calculate_tfidf_similarity
)


def rank_candidates(candidates, job_description):

    if not isinstance(candidates, list):
        raise TypeError("Candidates must be provided as a list.")

    if not isinstance(job_description, str) or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    ranked_candidates = []

    for candidate in candidates:

        if not isinstance(candidate, dict):
            raise TypeError("Each candidate must be a dictionary.")

        if "name" not in candidate or "resume_text" not in candidate:
            raise ValueError(
                "Each candidate must have name and resume_text."
            )

        score = calculate_tfidf_similarity(
            candidate["resume_text"],
            job_description
        )

        ranked_candidates.append({
            "name": candidate["name"],
            "match_score": score
        })

    # Sort candidates from highest to lowest score
    ranked_candidates.sort(
        key=lambda candidate: candidate["match_score"],
        reverse=True
    )

    return ranked_candidates
