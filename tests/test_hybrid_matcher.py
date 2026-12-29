
from src.matching.hybrid_matcher import calculate_hybrid_score


def test_hybrid_matching():

    resume_text = """
    Python developer with knowledge of SQL,
    Machine Learning, Pandas and NumPy.
    """

    job_description = """
    Looking for a Python developer with knowledge
    of SQL, Machine Learning, Pandas, NumPy
    and TensorFlow.
    """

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

    result = calculate_hybrid_score(
        resume_text,
        job_description,
        candidate_skills,
        required_skills
    )

    print("\nTALENTMATCH AI - HYBRID MATCHING")
    print("--------------------------------")

    print("Text Similarity:", result["text_similarity"], "%")
    print("Skill Similarity:", result["skill_similarity"], "%")

    print("Hybrid Score:", result["hybrid_score"], "%")

    print("\nMatched Skills:", result["matched_skills"])
    print("Missing Skills:", result["missing_skills"])

    assert 0 <= result["hybrid_score"] <= 100

    assert result["skill_similarity"] == 83.33

    assert "tensorflow" in result["missing_skills"]

    print("\nAll hybrid matching checks passed!")


if __name__ == "__main__":
    test_hybrid_matching()
