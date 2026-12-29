import streamlit as st
import pandas as pd
import tempfile
import os

from src.resume_parser.resume_pipeline import process_resume
from src.matching.job_analyzer import analyze_job_description
from src.matching.hybrid_ranker import rank_candidates_hybrid


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="TalentMatch AI",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 TalentMatch AI")
st.subheader("AI-Powered Resume Screening & Job Matching System")

st.write(
    "Upload multiple candidate resumes and compare them "
    "against a job description using AI-based matching."
)

st.divider()


# --------------------------------------------------
# INPUT SECTION
# --------------------------------------------------

st.header("1. Job Description")

job_description = st.text_area(
    "Enter the job description:",
    height=200,
    placeholder="Paste the complete job description here..."
)

st.header("2. Upload Candidate Resumes")

uploaded_files = st.file_uploader(
    "Upload multiple resumes in PDF format",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    st.success(f"{len(uploaded_files)} resume(s) selected.")


# --------------------------------------------------
# ANALYSIS BUTTON
# --------------------------------------------------

if st.button("Rank Candidates", type="primary"):

    if not job_description.strip():
        st.warning("Please enter a job description.")

    elif not uploaded_files:
        st.warning("Please upload at least one PDF resume.")

    else:

        candidates = []
        candidate_details = {}
        processing_errors = []

        try:

            with st.spinner("Analyzing candidate resumes..."):

                # Analyse the job description once
                job_result = analyze_job_description(
                    job_description
                )

                # Process every uploaded resume
                for uploaded_file in uploaded_files:

                    temp_path = None

                    try:

                        with tempfile.NamedTemporaryFile(
                            delete=False,
                            suffix=".pdf"
                        ) as temp_file:

                            temp_file.write(
                                uploaded_file.getbuffer()
                            )

                            temp_path = temp_file.name

                        resume_result = process_resume(temp_path)

                        candidate_info = resume_result[
                            "candidate_information"
                        ]

                        extracted_name = (
                            candidate_info["name"]
                            or os.path.splitext(uploaded_file.name)[0]
                        )

                        # Make each candidate label unique
                        candidate_label = (
                            f"{extracted_name} ({uploaded_file.name})"
                        )

                        candidates.append({
                            "name": candidate_label,
                            "resume_text": resume_result["cleaned_text"],
                            "skills": resume_result["skills"]
                        })

                        candidate_details[candidate_label] = {
                            "information": candidate_info,
                            "education": resume_result["education"],
                            "experience": resume_result["experience"],
                            "skills": resume_result["skills"]
                        }

                    except Exception as error:
                        processing_errors.append(
                            f"{uploaded_file.name}: {error}"
                        )

                    finally:

                        if temp_path and os.path.exists(temp_path):
                            os.remove(temp_path)

                # Rank successfully processed candidates
                if candidates:

                    ranked_results = rank_candidates_hybrid(
                        candidates,
                        job_description,
                        job_result["required_skills"]
                    )

                    # Save results across Streamlit reruns
                    st.session_state["ranked_results"] = ranked_results
                    st.session_state["candidate_details"] = candidate_details
                    st.session_state["required_skills"] = (
                        job_result["required_skills"]
                    )

                else:
                    st.session_state["ranked_results"] = []
                    st.session_state["candidate_details"] = {}

            if processing_errors:
                st.warning("Some resumes could not be processed.")

                for error in processing_errors:
                    st.write("⚠️", error)

        except Exception as error:
            st.error(f"Analysis failed: {error}")


# --------------------------------------------------
# DISPLAY RANKING RESULTS
# --------------------------------------------------

if st.session_state.get("ranked_results"):

    ranked_results = st.session_state["ranked_results"]
    candidate_details = st.session_state["candidate_details"]

    st.divider()
    st.header("3. Candidate Ranking")

    st.success(
        f"Successfully ranked {len(ranked_results)} candidate(s)!"
    )

    # Ranking table
    ranking_table = []

    for position, candidate in enumerate(ranked_results, start=1):

        ranking_table.append({
            "Rank": position,
            "Candidate": candidate["name"],
            "Text Similarity (%)": candidate["text_similarity"],
            "Skill Match (%)": candidate["skill_similarity"],
            "Hybrid Score (%)": candidate["hybrid_score"]
        })

    st.dataframe(
    ranking_table,
    width="stretch",
    hide_index=True
)
    st.subheader("📊 Candidate Score Comparison")

    chart_data = pd.DataFrame(ranking_table)

    st.bar_chart(
        chart_data,
        x="Candidate",
        y="Hybrid Score (%)"
)
    # DOWNLOAD RANKING RESULTS
    

    csv_data = pd.DataFrame(ranking_table).to_csv(index=False)

    st.download_button(
        label="📥 Download Candidate Ranking (CSV)",
        data=csv_data,
        file_name="candidate_ranking.csv",
    mime="text/csv"
)

    # Top candidate
    
    top_candidate = ranked_results[0]

    st.subheader("🏆 Top Matching Candidate")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "🥇 Top Candidate",
            top_candidate["name"]
    )

    with col2:
        st.metric(
        "⭐ Overall Match",
        f'{top_candidate["hybrid_score"]}%'
    )

    with col3:
        st.metric(
        "🎯 Required Skills Matched",
        f'{len(top_candidate["matched_skills"])}/'
        f'{len(st.session_state["required_skills"])}'
    )


    # Individual candidate details
    st.divider()
    st.header("4. Individual Candidate Analysis")

    selected_candidate = st.selectbox(
        "Select a candidate to view detailed results:",
        [candidate["name"] for candidate in ranked_results]
    )

    selected_result = next(
        candidate
        for candidate in ranked_results
        if candidate["name"] == selected_candidate
    )

    details = candidate_details[selected_candidate]

    st.subheader("Candidate Information")

    info = details["information"]

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Name:**", info["name"] or "Not detected")
        st.write("**Email:**", info["email"] or "Not detected")
        st.write("**Phone:**", info["phone"] or "Not detected")

    with col2:
        st.write("**LinkedIn:**", info["linkedin"] or "Not detected")
        st.write("**GitHub:**", info["github"] or "Not detected")

    st.subheader("Matching Scores")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Text Similarity",
        f'{selected_result["text_similarity"]}%'
    )

    col2.metric(
        "Skill Match",
        f'{selected_result["skill_similarity"]}%'
    )

    col3.metric(
        "Hybrid Score",
        f'{selected_result["hybrid_score"]}%'
    )

    st.subheader("Skill Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Matched Skills**")

        for skill in selected_result["matched_skills"]:
            st.write("✅", skill)

    with col2:
        st.write("**Missing Skills**")

        for skill in selected_result["missing_skills"]:
            st.write("❌", skill)

    st.subheader("Education Details")
    st.json(details["education"])

    st.subheader("Experience Details")
    st.json(details["experience"])

    st.subheader("Match Explanation")

    st.write(
        selected_result["explanation"]
    )

    st.info(
        "Matching scores are experimental indicators based on "
        "text similarity and extracted skills. They should support "
        "human review, not replace recruiter judgement or determine "
        "hiring decisions automatically."
    )

