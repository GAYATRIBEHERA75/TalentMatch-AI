# TalentMatch AI - AI-Powered Resume Screening & Job Matching System

TalentMatch AI is a Python-based AI/ML application that analyzes resumes against a given job description, evaluates candidate suitability, and ranks candidates based on their matching scores.

The project combines text similarity and skill matching to assist recruiters in screening resumes more efficiently.

## Features

- Upload multiple PDF resumes.
- Extract resume text using PyMuPDF.
- Extract candidate information, including name and contact details.
- Identify technical skills, education, and experience.
- Analyze job descriptions and required skills.
- Calculate TF-IDF-based text similarity.
- Calculate skill-matching scores.
- Generate hybrid matching scores.
- Rank candidates based on matching scores.
- Display candidate comparisons through an interactive dashboard.
- View matched and missing skills.
- Download candidate ranking reports as CSV files.

## Technologies Used

- Python 3.10
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- PyMuPDF
- Pytest
- Git and GitHub

## Project Architecture

```text
TalentMatch-AI/
│
├── app/
│   └── main.py
│
├── data/
│   └── sample/
│
├── docs/
├── models/
├── notebooks/
├── reports/
│
├── src/
│   ├── explainability/
│   ├── matching/
│   ├── preprocessing/
│   ├── resume_parser/
│   └── skills/
│
├── tests/
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/GAYATRIBEHERA75/TalentMatch-AI.git
cd TalentMatch-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app/main.py
```

The application will open in your browser.

## How It Works

1. The recruiter enters a job description.
2. Multiple PDF resumes are uploaded.
3. The system extracts and preprocesses resume text.
4. Candidate information, skills, education, and experience are identified.
5. The job description is analyzed to identify relevant requirements.
6. TF-IDF calculates text similarity between the resume and job description.
7. Skill matching evaluates the candidate's relevant skills.
8. A hybrid score combines both matching results.
9. Candidates are ranked and displayed in the dashboard.

## Hybrid Matching Approach

The project uses a weighted scoring approach:

- Text similarity: 40%
- Skill matching: 60%

**Hybrid Score = (Text Similarity × 0.40) + (Skill Match × 0.60)**

These weights are experimental design choices and can be adjusted.

## Run Automated Tests

```bash
python -m pytest -v
```

## Limitations

- The current system primarily supports PDF resumes.
- Matching scores are based on the implemented text and skill-matching methods.
- The system may not understand every context or variation in a resume.
- Matching scores are experimental and should not be treated as validated hiring predictions.

## Future Improvements

- Add support for DOCX resumes.
- Improve semantic matching using transformer-based models.
- Improve extraction of complex resume layouts.
- Add more explainability features.
- Develop a recruiter authentication system.
- Evaluate matching performance using a larger, labelled dataset.

## Disclaimer

TalentMatch AI is an experimental resume screening and job-matching tool intended to assist human review. It should not be used as the sole basis for hiring decisions.

## Author

**Gayatri Behera**

GitHub: [GAYATRIBEHERA75](https://github.com/GAYATRIBEHERA75)

## Application Screenshots

### Job Description Input
![Job Description](screenshots/description.png)

### Candidate Ranking Dashboard
![Candidate Ranking](screenshots/rank_dashboard.png)

### Skill Explanation
![Skill Explanation](screenshots/skill_explain.png)

### Skill Matching
![Skill Matching](screenshots/skill.png)

### Top Candidate
![Top Candidate](screenshots/top_match.png)