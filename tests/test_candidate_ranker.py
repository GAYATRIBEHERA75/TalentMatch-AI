
from src.matching.candidate_ranker import rank_candidates


def test_candidate_ranking():

    candidates = [
        {
            "name": "John",
            "resume_text": """
            Python, SQL, Machine Learning,
            Pandas, NumPy, Scikit-learn.
            """
        },
        {
            "name": "David",
            "resume_text": """
            HTML, CSS, JavaScript,
            React, Node.js.
            """
        },
        {
            "name": "Alex",
            "resume_text": """
            Python, SQL, Data Analysis,
            Machine Learning, Pandas.
            """
        }
    ]

    job_description = """
    Looking for a Python developer with knowledge of
    SQL, Machine Learning, Pandas, NumPy,
    Scikit-learn and Data Analysis.
    """

    results = rank_candidates(
        candidates,
        job_description
    )

    print("\nTALENTMATCH AI - CANDIDATE RANKING")
    print("----------------------------------")

    for rank, candidate in enumerate(results, start=1):

        print(
            f"{rank}. {candidate['name']} "
            f"- {candidate['match_score']}%"
        )

    assert len(results) == 3

    scores = [candidate["match_score"] for candidate in results]

    assert scores == sorted(scores, reverse=True)

    print("\nAll candidate ranking checks passed!")


if __name__ == "__main__":
    test_candidate_ranking()
