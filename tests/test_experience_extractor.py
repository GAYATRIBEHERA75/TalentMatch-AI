
from src.resume_parser.experience_extractor import extract_experience


def test_experience_extraction():

    resume_text = """
    JOHN SMITH

    Work Experience:

    Python Developer
    ABC Technologies
    Internship
    June 2023 - August 2024

    Software Engineer
    XYZ Solutions
    2024 - 2025
    """

    result = extract_experience(resume_text)

    print("\nEXTRACTED EXPERIENCE DETAILS:")
    print("-----------------------------")

    print("Experience keywords:", result["experience_keywords"])
    print("Date ranges:", result["date_ranges"])

    assert "Python Developer" in result["experience_keywords"]
    assert "Internship" in result["experience_keywords"]
    assert len(result["date_ranges"]) >= 1

    print("\nAll experience extraction checks passed!")


if __name__ == "__main__":
    test_experience_extraction()
