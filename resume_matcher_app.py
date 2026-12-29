
# Resume Keyword Extractor & Job Matcher
# Streamlit Web Application

import zipfile
import os
import tempfile
from io import BytesIO

import streamlit as st
from docx import Document

from resume_text_extractor import extract_resume_text
from skill_extractor import extract_keywords
from job_skill_matcher import extract_job_skills, compare_skills
from text_preprocessor import preprocess_text


# Page configuration
st.set_page_config(
    page_title="Resume Keyword Extractor",
    page_icon="📄",
    layout="wide"
)


# Application title
st.title("📄 Resume Keyword Extractor & Job Matcher")

st.write(
    "Upload a resume and enter a job description "
    "to identify matching and missing skills."
)


# Resume upload section
st.header("1. Upload Resume")

uploaded_file = st.file_uploader(
    "Choose a PDF or DOCX resume",
    type=["pdf", "docx"]
)


# Job description section
st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description below:",
    height=200,
    placeholder="Enter the required skills and job details..."
)


# Analyze button
if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload a resume first.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        temp_path = None

        try:

            # STEP 1: Extract resume text
            file_extension = uploaded_file.name.lower().split(".")[-1]

            if file_extension == "pdf":

                # Create temporary PDF file
                with tempfile.NamedTemporaryFile(
                    delete=False, suffix=".pdf"
                ) as temp_file:

                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                resume_text = extract_resume_text(temp_path)

            elif file_extension == "docx":

                document = Document(
                    BytesIO(uploaded_file.getvalue())
                )

                resume_text = "\n".join(
                    paragraph.text
                    for paragraph in document.paragraphs
                )

            else:
                st.error("Unsupported file format.")
                st.stop()


            # STEP 2: Validate extracted resume text
            if not resume_text.strip():

                st.error(
                    "No readable text found in this resume. "
                    "Please upload a text-based PDF or DOCX file. "
                    "Scanned PDFs are not currently supported."
                )

                st.stop()


            # STEP 3: Extract skills from job description
            job_skills = extract_job_skills(job_description)

            if not job_skills:

                st.warning(
                    "No recognizable skills found in the job description. "
                    "Please include relevant skills from the supported "
                    "skills dictionary."
                )

                st.stop()


            # STEP 4: Perform NLP preprocessing
            nlp_results = preprocess_text(resume_text)


            # STEP 5: Extract resume keywords
            resume_keywords = extract_keywords(resume_text)

            if not resume_keywords:

                st.warning(
                    "No recognized skills were found in the resume. "
                    "The job requirements will be shown as missing."
                )


            # STEP 6: Compare resume skills with job requirements
            matched, missing, percentage = compare_skills(
                resume_keywords,
                job_skills
            )


            # STEP 7: Display results
            st.success("Resume analysis completed!")

            st.header("3. Matching Results")

            col1, col2, col3, col4 = st.columns(4)

            total_matched = sum(
                len(skills) for skills in matched.values()
            )

            total_missing = sum(
                len(skills) for skills in missing.values())

            total_resume_skills = sum(
                len(skills) for skills in resume_keywords.values()
            )

            col1.metric("Match Percentage", f"{percentage:.2f}%")
            col2.metric("Matched Skills", total_matched)
            col3.metric("Missing Skills", total_missing)
            col4.metric("Total Resume Skills", total_resume_skills)


            # Matching progress bar
            st.progress(percentage / 100)


            # Matched skills
            st.subheader("✅ Matched Skills")

            if matched:

                for category, skills in matched.items():

                    st.write(f"**{category}**")
                    st.write(", ".join(skills))

            else:
                st.write("No matching skills found.")


            # Missing skills
            st.subheader("❌ Missing Skills")

            if missing:

                for category, skills in missing.items():

                    st.write(f"**{category}**")
                    st.write(", ".join(skills))

            else:
                st.write("No missing skills.")


            # NLP preprocessing results
            st.subheader("🧠 NLP Preprocessing Results")

            with st.expander("View NLP Processing Steps"):

                for step, output in nlp_results.items():

                    st.write(f"**{step}**")
                    st.write(output)


            # Extracted resume keywords
            st.subheader("📌 All Extracted Resume Keywords")

            if resume_keywords:

                for category, skills in resume_keywords.items():

                    st.write(f"**{category}**")
                    st.write(", ".join(skills))

            else:
                st.write("No matching keywords found in the resume.")


            # Display extracted resume text
            with st.expander("View Extracted Resume Text"):
                st.write(resume_text)


            st.caption(
                "The matching percentage represents keyword overlap "
                "only and does not determine overall candidate suitability."
            )


        except zipfile.BadZipFile:

            st.error(
                "The uploaded DOCX file appears to be empty, corrupted, "
                "or invalid. Please upload a valid DOCX resume."
    )

        except Exception as error:

            st.error(f"An error occurred: {error}")


        finally:

            # Remove temporary PDF file
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)
