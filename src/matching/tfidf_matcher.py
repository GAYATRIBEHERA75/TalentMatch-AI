
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_tfidf_similarity(resume_text, job_text):

    if not isinstance(resume_text, str):
        raise TypeError("Resume text must be a string.")

    if not isinstance(job_text, str):
        raise TypeError("Job description must be a string.")

    if not resume_text.strip() or not job_text.strip():
        raise ValueError("Both texts must contain some content.")

    # Create the TF-IDF vectorizer
    vectorizer = TfidfVectorizer()

    # Convert both documents into numerical vectors
    tfidf_matrix = vectorizer.fit_transform([
        resume_text,
        job_text
    ])

    # Calculate cosine similarity
    similarity_matrix = cosine_similarity(tfidf_matrix)

    # Extract similarity between resume and job description
    similarity_score = similarity_matrix[0][1]

    # Convert score into percentage
    similarity_percentage = round(similarity_score * 100, 2)

    return similarity_percentage
