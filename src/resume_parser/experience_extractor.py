
import re


EXPERIENCE_KEYWORDS = [
    "intern",
    "internship",
    "software developer",
    "software engineer",
    "data analyst",
    "data scientist",
    "machine learning engineer",
    "python developer",
    "web developer",
    "project engineer",
    "work experience"
]


def extract_experience(text):

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text_lower = text.lower()

    # Identify experience-related keywords
    matched_roles = []

    for keyword in EXPERIENCE_KEYWORDS:

        if keyword in text_lower:
            matched_roles.append(keyword.title())

    # Identify date ranges such as 2023 - 2024
    date_pattern = (
        r"\b(?:19|20)\d{2}\s*[-–to]+\s*(?:19|20)\d{2}\b"
    )

    durations = re.findall(date_pattern, text, re.IGNORECASE)

    return {
        "experience_keywords": matched_roles,
        "date_ranges": durations
    }
