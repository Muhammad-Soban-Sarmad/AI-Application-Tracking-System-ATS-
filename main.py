import streamlit as st
import pdfplumber
from docx import Document
import os
import google.generativeai as genai
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# =========================
# CONFIG
# =========================
st.set_page_config(page_title="AI ATS System", layout="wide")
st.title("🤖 AI-Powered ATS + Resume Optimizer")
st.markdown("---")

# =========================
# GEMINI SETUP
# =========================
api_key = "YOUR_API_KEY_HERE"  # os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("❌ GEMINI_API_KEY not found in environment variables")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-3-flash-preview")  # ✅ use stable model

# =========================
# FILE EXTRACTION
# =========================
def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


def extract_text_from_docx(file):
    doc = Document(file)
    return "\n".join([p.text for p in doc.paragraphs])


def extract_resume_text(file):
    if file.name.endswith(".pdf"):
        return extract_text_from_pdf(file)
    elif file.name.endswith(".docx"):
        return extract_text_from_docx(file)
    return ""

# =========================
# ATS SCORE
# =========================
def calculate_ats_score(resume_text, job_description):
    docs = [resume_text, job_description]
    tfidf = TfidfVectorizer(stop_words="english")
    matrix = tfidf.fit_transform(docs)
    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
    return round(score * 100, 2)

# =========================
# AI ANALYSIS
# =========================
def analyze_resume(resume_text, job_description):
    prompt = f"""
You are an ATS and HR expert.

Analyze this resume against the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Provide:
1. Missing Skills
2. Weak Areas
3. Suggestions
4. Overall Feedback
"""
    response = model.generate_content(prompt)
    return response.text

# =========================
# AI RESUME GENERATOR
# =========================
def generate_resume(resume_text, job_description):
    prompt = f"""
You are a professional resume writer and ATS optimizer.

Rewrite the resume for maximum ATS compatibility.

RULES:
- Do NOT invent fake experience
- Improve wording and structure
- Add missing keywords naturally
- Make it professional and clean

Resume:
{resume_text}

Job Description:
{job_description}

Return full optimized resume.
"""
    response = model.generate_content(prompt)
    return response.text

# =========================
# UI
# =========================
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Upload Resume")
    uploaded_file = st.file_uploader("Upload PDF or DOCX", type=["pdf", "docx"])

with col2:
    st.subheader("🧠 Job Description")
    job_description = st.text_area("Paste job description", height=250)

st.markdown("---")

# =========================
# MAIN BUTTON
# =========================
if st.button("🚀 Analyze & Optimize Resume"):

    if uploaded_file is None or job_description.strip() == "":
        st.warning("⚠️ Please upload resume and enter job description")

    else:
        resume_text = extract_resume_text(uploaded_file)

        if not resume_text.strip():
            st.error("❌ Could not extract text from resume")

        else:
            # =========================
            # ATS SCORE
            # =========================
            score = calculate_ats_score(resume_text, job_description)

            st.subheader("📊 ATS Score")
            st.progress(int(score))
            st.metric("Match Percentage", f"{score}%")

            if score >= 80:
                st.success("🔥 Excellent Match")
            elif score >= 60:
                st.info("👍 Good Match")
            else:
                st.warning("⚠️ Needs Improvement")

            # =========================
            # AI ANALYSIS
            # =========================
            with st.spinner("🤖 AI analyzing resume..."):
                feedback = analyze_resume(resume_text, job_description)

            st.subheader("🧠 AI Feedback")
            st.write(feedback)

            # =========================
            # AI RESUME GENERATION
            # =========================
            with st.spinner("🚀 Generating optimized resume..."):
                optimized_resume = generate_resume(resume_text, job_description)

            st.subheader("📄 Optimized Resume")
            st.text_area("Your Improved Resume", optimized_resume, height=500)

            # =========================
            # DOWNLOAD
            # =========================
            st.download_button(
                label="📥 Download Optimized Resume",
                data=optimized_resume,
                file_name="optimized_resume.txt",
                mime="text/plain"
            )