
from src.resume_parser.pdf_parser import extract_text_from_pdf

from src.resume_parser.information_extractor import (
    extract_candidate_information
)

from src.preprocessing.text_cleaner import clean_text

from src.skills.skill_extractor import extract_skills

from src.resume_parser.education_extractor import (
    extract_education
)

from src.resume_parser.experience_extractor import (
    extract_experience
)


def process_resume(pdf_path):

    # Step 1: Extract original text from PDF
    raw_text = extract_text_from_pdf(pdf_path)

    # Step 2: Clean extracted text
    cleaned_text = clean_text(raw_text)

    # Step 3: Extract candidate information
    candidate_info = extract_candidate_information(raw_text)

    # Step 4: Extract technical skills
    skills = extract_skills(raw_text)

    # Step 5: Extract education
    education = extract_education(raw_text)

    # Step 6: Extract experience
    experience = extract_experience(raw_text)

    # Combine all extracted information
    result = {
        "candidate_information": candidate_info,
        "skills": skills,
        "education": education,
        "experience": experience,
        "cleaned_text": cleaned_text
    }

    return result
