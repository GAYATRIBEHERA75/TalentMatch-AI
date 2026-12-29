
import pymupdf
from pathlib import Path


def extract_text_from_pdf(pdf_path):
    """
    Extract text from a PDF resume.
    """

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"File not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("The supplied file must be a PDF.")

    extracted_text = ""

    with pymupdf.open(pdf_path) as document:
        for page in document:
            extracted_text += page.get_text() + "\n"

    return extracted_text.strip()
