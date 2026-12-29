
def explain_match(match_result):

    if not isinstance(match_result, dict):
        raise TypeError("Match result must be a dictionary.")

    required_keys = [
        "text_similarity",
        "skill_similarity",
        "hybrid_score",
        "matched_skills",
        "missing_skills"
    ]

    for key in required_keys:
        if key not in match_result:
            raise ValueError(f"Missing required field: {key}")

    matched_skills = match_result["matched_skills"]
    missing_skills = match_result["missing_skills"]

    explanation = {
        "overall_score": match_result["hybrid_score"],
        "text_similarity": match_result["text_similarity"],
        "skill_similarity": match_result["skill_similarity"],
        "matched_skill_count": len(matched_skills),
        "missing_skill_count": len(missing_skills),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }

    return explanation
