
from src.matching.job_analyzer import analyze_job_description


def test_job_analyzer():

    job_description = """
    We are hiring a Python Developer.

    Requirements:
    - Strong knowledge of Python and SQL.
    - Understanding of Machine Learning.
    - Experience with Pandas and NumPy.
    - Knowledge of Git and Scikit-learn.
    """

    result = analyze_job_description(job_description)

    print("\nJOB DESCRIPTION ANALYSIS")
    print("------------------------")

    print("Required Skills:")

    for skill in result["required_skills"]:
        print("-", skill)

    print("\nTotal skills required:", result["total_skills"])

    assert "Python" in result["required_skills"]
    assert "SQL" in result["required_skills"]
    assert "Machine Learning" in result["required_skills"]
    assert "Pandas" in result["required_skills"]
    assert "NumPy" in result["required_skills"]

    assert result["total_skills"] == len(result["required_skills"])

    print("\nAll job analyzer checks passed!")


if __name__ == "__main__":
    test_job_analyzer()
