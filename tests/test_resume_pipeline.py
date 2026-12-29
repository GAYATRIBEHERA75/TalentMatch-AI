
from src.resume_parser.resume_pipeline import process_resume


def test_resume_pipeline():

    pdf_path = "data/sample/sample_resume_2_strong_ai_ml.pdf"

    result = process_resume(pdf_path)

    print("\n========== TALENTMATCH AI ==========")

    print("\nCANDIDATE INFORMATION:")
    print(result["candidate_information"])

    print("\nTECHNICAL SKILLS:")
    print(result["skills"])

    print("\nEDUCATION:")
    print(result["education"])

    print("\nEXPERIENCE:")
    print(result["experience"])

    print("\n====================================")

    assert result["candidate_information"] is not None
    assert isinstance(result["skills"], list)
    assert isinstance(result["education"], dict)
    assert isinstance(result["experience"], dict)

    print("\nComplete resume pipeline executed successfully!")


if __name__ == "__main__":
    test_resume_pipeline()
