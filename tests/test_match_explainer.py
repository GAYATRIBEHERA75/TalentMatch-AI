
from src.explainability.match_explainer import explain_match


def test_match_explanation():

    match_result = {
        "text_similarity": 75.50,
        "skill_similarity": 83.33,
        "hybrid_score": 80.20,
        "matched_skills": [
            "python",
            "sql",
            "machine learning",
            "pandas",
            "numpy"
        ],
        "missing_skills": [
            "tensorflow"
        ]
    }

    explanation = explain_match(match_result)

    print("\nTALENTMATCH AI - MATCH EXPLANATION")
    print("----------------------------------")

    print("Overall Score:", explanation["overall_score"], "%")
    print("Text Similarity:", explanation["text_similarity"], "%")
    print("Skill Similarity:", explanation["skill_similarity"], "%")

    print("\nMatched Skill Count:", explanation["matched_skill_count"])
    print("Missing Skill Count:", explanation["missing_skill_count"])

    print("\nMatched Skills:", explanation["matched_skills"])
    print("Missing Skills:", explanation["missing_skills"])

    assert explanation["matched_skill_count"] == 5
    assert explanation["missing_skill_count"] == 1

    print("\nAll explanation checks passed!")


if __name__ == "__main__":
    test_match_explanation()
