import streamlit as st
from pdf_reader import extract_text_from_pdf
from analyzer import analyze_resume
from prompts import get_resume_analysis_prompt

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📃",
    layout="wide"
)
st.title("AI Resume Analyzer")
st.write("Upload your resume and get AI-powered insights.")

uploaded_file = st.file_uploader(
    "upload your resume(pdf)", 
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("Resume uploaded successfully!")
    st.write("Filename:", uploaded_file.name)

    resume_text = extract_text_from_pdf(uploaded_file)
    if st.button("Analyze Resume"):
        with st.spinner("Analyzing....."):
            prompt = get_resume_analysis_prompt(resume_text)

            result = analyze_resume(prompt)
            st.subheader("Analysis")
            st.subheader("ATS Score")
            st.progress(result["ats_score"]/100)

            st.metric(
                "ATS Score",
                f'{result["ats_score"]}%'
            )

            st.subheader("Professional Summary")
            st.write(result["summary"])

            st.subheader("Strengths")
            for skill in result["strengths"]:
                st.success(skill)

            st.subheader("Missing Skills")
            for skill in result["missing_skills"]:
                st.error(skill)

            st.subheader("Suggestions")
            for tip in result["suggestions"]:
                st.info(tip)

            st.subheader("Interview Questions")
            for i, question in enumerate(result["interview_questions"], start=1):
                with st.expander(f"Questions{i}"):
                    st.write(question)

    st.write("Total Characters:", len(resume_text))

    st.subheader("Extracted Resume Text")

    st.text_area(
        "Resume Content",
        resume_text,
        height=350
    )