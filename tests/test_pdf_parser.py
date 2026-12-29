
import fitz
from pathlib import Path

from src.resume_parser.pdf_parser import extract_text_from_pdf


def create_sample_pdf():
    sample_path = Path("data/sample/sample_resume.pdf")
    sample_path.parent.mkdir(parents=True, exist_ok=True)

    with fitz.open() as document:
        page = document.new_page()

        page.insert_text(
            (50, 50),
            "Gayatri Sharma\n"
            "Email: gayatri@example.com\n"
            "Skills: Python, SQL, Machine Learning\n"
            "Education: B.Tech Computer Science"
        )

        document.save(sample_path)

    return sample_path


if __name__ == "__main__":
    pdf_path = create_sample_pdf()

    extracted_text = extract_text_from_pdf(pdf_path)

    print("EXTRACTED RESUME TEXT:")
    print("---------------------")
    print(extracted_text)

