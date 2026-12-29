
def calculate_skill_match(candidate_skills, required_skills):

    if not isinstance(candidate_skills, list):
        raise TypeError("Candidate skills must be a list.")

    if not isinstance(required_skills, list):
        raise TypeError("Required skills must be a list.")

    # Normalize skill names
    candidate_set = {
        skill.strip().lower()
        for skill in candidate_skills
        if isinstance(skill, str) and skill.strip()
    }

    required_set = {
        skill.strip().lower()
        for skill in required_skills
        if isinstance(skill, str) and skill.strip()
    }

    # Identify matching skills
    matched_skills = candidate_set.intersection(required_set)

    # Identify missing skills
    missing_skills = required_set - candidate_set

    # Calculate matching percentage
    if not required_set:
        match_percentage = 0.0
    else:
        match_percentage = round(
            len(matched_skills) / len(required_set) * 100,
            2
        )

    return {
        "matched_skills": sorted(matched_skills),
        "missing_skills": sorted(missing_skills),
        "skill_match_percentage": match_percentage
    }
