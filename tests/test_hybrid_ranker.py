
from src.matching.hybrid_ranker import rank_candidates_hybrid


def test_hybrid_ranking():

    candidates = [
        {
            "name": "John",
            "resume_text": """
            Python developer with SQL, Machine Learning,
            Pandas, NumPy and TensorFlow.
            """,
            "skills": [
                "Python", "SQL", "Machine Learning",
                "Pandas", "NumPy", "TensorFlow"
            ]
        },
        {
            "name": "David",
            "resume_text": """
            HTML, CSS, JavaScript, React and Node.js.
            """,
            "skills": [
                "HTML", "CSS", "JavaScript",
                "React", "Node.js"
            ]
        },
        {
            "name": "Alex",
            "resume_text": """
            Python developer with SQL, Machine Learning,
            Pandas and NumPy.
            """,
            "skills": [
                "Python", "SQL", "Machine Learning",
                "Pandas", "NumPy"
            ]
        }
    ]

    job_description = """
    We need a Python developer with knowledge of
    SQL, Machine Learning, Pandas, NumPy and TensorFlow.
    """

    required_skills = [
        "Python", "SQL", "Machine Learning",
        "Pandas", "NumPy", "TensorFlow"
    ]

    results = rank_candidates_hybrid(
        candidates,
        job_description,
        required_skills
    )

    print("\nTALENTMATCH AI - HYBRID CANDIDATE RANKING")
    print("-----------------------------------------")

    for rank, candidate in enumerate(results, start=1):

        print(f"\nRank: {rank}")
        print("Name:", candidate["name"])
        print("Text Similarity:", candidate["text_similarity"], "%")
        print("Skill Similarity:", candidate["skill_similarity"], "%")
        print("Hybrid Score:", candidate["hybrid_score"], "%")
        print("Missing Skills:", candidate["missing_skills"])
        print("Explanation:")
        print(candidate["explanation"])
    assert len(results) == 3

    scores = [candidate["hybrid_score"] for candidate in results]

    assert scores == sorted(scores, reverse=True)
    
    print("\nAll hybrid ranking checks passed!")

    assert "explanation" in results[0]
    assert results[0]["explanation"]["overall_score"] == results[0]["hybrid_score"]
if __name__ == "__main__":
    test_hybrid_ranking()
