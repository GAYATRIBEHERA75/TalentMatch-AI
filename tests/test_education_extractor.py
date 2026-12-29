
from src.resume_parser.education_extractor import extract_education


def test_education_extraction():

    resume_text = """
    JOHN SMITH

    Education:

    B.Tech in Computer Science and Engineering
    ABC University
    2024 - 2028

    Class 12
    XYZ Higher Secondary School
    2022
    """

    result = extract_education(resume_text)

    print("\nEXTRACTED EDUCATION DETAILS:")
    print("----------------------------")

    print("Degrees:", result["degrees"])
    print("Years found:", result["years_found"])

    assert any(
        "B.Tech" in degree.replace(" ", "")
        for degree in result["degrees"]
    )

    assert "2028" in result["years_found"]

    print("\nAll education extraction checks passed!")


if __name__ == "__main__":
    test_education_extraction()
