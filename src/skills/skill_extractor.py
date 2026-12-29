
import re


# Our initial technical skill dictionary
SKILL_DATABASE = {
    "Python": ["python"],
    "Java": ["java"],
    "C": ["c programming"],
    "C++": ["c++"],
    "C#": ["c#"],
    "SQL": ["sql", "mysql", "postgresql"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning", "dl"],
    "Artificial Intelligence": ["artificial intelligence", "ai"],
    "Natural Language Processing": [
        "natural language processing", "nlp"
    ],
    "Computer Vision": ["computer vision", "opencv"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Matplotlib": ["matplotlib"],
    "HTML": ["html"],
    "CSS": ["css"],
    "JavaScript": ["javascript", "js"],
    "React": ["react", "react.js"],
    "Node.js": ["node.js", "nodejs"],
    "Django": ["django"],
    "Flask": ["flask"],
    "FastAPI": ["fastapi"],
    "Git": ["git", "github"],
    "Excel": ["excel", "microsoft excel"],
    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Data Science": ["data science"],
    "Statistics": ["statistics", "statistical analysis"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["microsoft azure", "azure"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes"]
}


def extract_skills(text):

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    text = text.lower()

    extracted_skills = []

    for skill, variations in SKILL_DATABASE.items():

        for variation in variations:

            pattern = (
                r"(?<![a-z0-9_])"
                + re.escape(variation)
                + r"(?![a-z0-9_])"
            )

            if re.search(pattern, text):
                extracted_skills.append(skill)
                break

    return extracted_skills
