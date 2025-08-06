import streamlit as st
from model import rank_resumes
from utils import extract_text

st.title("📄 Resume Ranker Based on Job Description")

st.sidebar.header("Upload Job Description")
job_file = st.sidebar.file_uploader("Upload Job Description File (.pdf, .docx, .txt)", type=["pdf", "docx", "txt"])

st.sidebar.header("Upload Resumes")
resume_files = st.sidebar.file_uploader("Upload Resumes", type=["pdf", "docx", "txt"], accept_multiple_files=True)

if st.sidebar.button("Rank Resumes"):
    if job_file and resume_files:
        job_text = extract_text(job_file)
        resumes_text = [extract_text(resume) for resume in resume_files]
        resume_names = [resume.name for resume in resume_files]

        ranked_indices, scores = rank_resumes(job_text, resumes_text)

        st.subheader("🔽 Ranked Resumes:")
        for idx in ranked_indices:
            st.markdown(f"**{resume_names[idx]}** - Similarity Score: `{scores[idx]:.4f}`")
    else:
        st.warning("Please upload both job description and at least one resume.")