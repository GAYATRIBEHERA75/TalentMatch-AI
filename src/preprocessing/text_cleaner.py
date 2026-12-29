
import re


def clean_text(text):
    """
    Clean and normalize extracted resume text.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Convert text to lowercase
    text = text.lower()

    # Remove URLs
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)

    # Remove email addresses
    text = re.sub(
        r"\b[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}\b",
        " ",
        text
    )

    # Preserve useful technical symbols
    text = re.sub(r"[^a-z0-9+#./\s-]", " ", text)

    # Remove extra spaces and line breaks
    text = re.sub(r"\s+", " ", text)

    return text.strip()
