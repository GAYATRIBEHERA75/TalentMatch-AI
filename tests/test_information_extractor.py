
from src.resume_parser.information_extractor import (
    extract_candidate_information
)


def test_candidate_information():

    resume_text = """
    JOHN SMITH
    Email: john@gmail.com
    Phone: +91 9876543210
    LinkedIn: https://www.linkedin.com/in/johnsmith
    GitHub: https://github.com/johnsmith

    Skills: Python, SQL, Machine Learning
    """

    result = extract_candidate_information(resume_text)

    print("\nEXTRACTED CANDIDATE INFORMATION:")
    print("--------------------------------")

    for key, value in result.items():
        print(f"{key}: {value}")

    assert result["name"] == "JOHN SMITH"
    assert result["email"] == "john@gmail.com"
    assert result["phone"] is not None
    assert result["linkedin"] is not None
    assert result["github"] is not None

    print("\nAll information extraction checks passed!")


if __name__ == "__main__":
    test_candidate_information()

