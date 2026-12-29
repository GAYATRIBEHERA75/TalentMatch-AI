
from src.matching.tfidf_matcher import (
    calculate_tfidf_similarity
)


def test_tfidf_matching():

    resume_text = """
    Python developer with knowledge of SQL,
    Machine Learning, Pandas, NumPy,
    Scikit-learn and data analysis.
    """

    job_description = """
    We need a Python developer skilled in SQL,
    Machine Learning, Pandas, NumPy,
    Scikit-learn and data analysis.
    """

    score = calculate_tfidf_similarity(
        resume_text,
        job_description
    )

    print("\nTF-IDF RESUME MATCHING")
    print("----------------------")

    print("Resume and Job Description Similarity:")
    print(f"{score}%")

    assert 0 <= score <= 100

    print("\nTF-IDF matching test passed!")


if __name__ == "__main__":
    test_tfidf_matching()
