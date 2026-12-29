
from src.matching.skill_matcher import calculate_skill_match


def test_skill_matching():

    candidate_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Pandas",
        "NumPy"
    ]

    required_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Pandas",
        "NumPy",
        "TensorFlow"
    ]

    result = calculate_skill_match(
        candidate_skills,
        required_skills
    )

    print("\nTALENTMATCH AI - SKILL MATCHING")
    print("--------------------------------")

    print("Matched Skills:")
    for skill in result["matched_skills"]:
        print("-", skill)

    print("\nMissing Skills:")
    for skill in result["missing_skills"]:
        print("-", skill)

    print(
        "\nSkill Match Percentage:",
        result["skill_match_percentage"],
        "%"
    )

    assert result["skill_match_percentage"] == 83.33
    assert "tensorflow" in result["missing_skills"]

    print("\nAll skill matching checks passed!")


if __name__ == "__main__":
    test_skill_matching()
