
import re


def extract_email(text):
    pattern = r'\b[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}\b'
    match = re.search(pattern, text)
    return match.group(0) if match else None


def extract_phone(text):
    pattern = r'(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)'
    match = re.search(pattern, text)
    return match.group(0).strip() if match else None


def extract_linkedin(text):
    pattern = r'(?:https?://)?(?:www\.)?linkedin\.com/in/[a-zA-Z0-9_-]+/?'
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(0) if match else None


def extract_github(text):
    pattern = r'(?:https?://)?(?:www\.)?github\.com/[a-zA-Z0-9_-]+/?'
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(0) if match else None


def extract_name(text):
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    for line in lines[:5]:
        if (
            not re.search(r'@|https?://|www\.|linkedin|github', line, re.I)
            and not re.search(r'\d', line)
            and len(line.split()) in (2, 3, 4)
            and re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", line)
        ):
            return line

    return None


def extract_candidate_information(text):
    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "linkedin": extract_linkedin(text),
        "github": extract_github(text)
    }
