
import re


DEGREE_PATTERNS = [
    r"\bB\.?\s?Tech\b",
    r"\bB\.?\s?E\.?\b",
    r"\bB\.?\s?Sc\.?\b",
    r"\bM\.?\s?Tech\b",
    r"\bM\.?\s?E\.?\b",
    r"\bM\.?\s?Sc\.?\b",
    r"\bMBA\b",
    r"\bMCA\b",
    r"\bPh\.?D\.?\b"
]


def extract_education(text):

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    education = []

    for pattern in DEGREE_PATTERNS:

        matches = re.findall(pattern, text, re.IGNORECASE)

        for match in matches:
            degree = match.strip()

            if degree not in education:
                education.append(degree)

    # Find graduation years between 1950 and 2099
    years = re.findall(r"\b(?:19|20)\d{2}\b", text)

    graduation_years = sorted(set(years))

    return {
        "degrees": education,
        "years_found": graduation_years
    }
