import streamlit as st
from transformers import pipeline

# Load models once at startup
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

st.title("AI-Powered Skill Assessment Agent")
st.write("Paste your resume and job description below, and I'll help identify skill gaps and generate a personalized learning plan.")

resume = st.text_area("Paste your Resume")
jd = st.text_area("Paste the Job Description")

# --- Step 1: Job Matching ---
def job_matching(resume, jd):
    result = classifier(resume, candidate_labels=[jd])
    score = result['scores'][0] * 100
    return f"Job match confidence: {score:.2f}%"

# --- Step 2: Assessment ---
def run_assessment(resume, jd):
    combined_text = resume + " " + jd
    summary = summarizer(combined_text, max_length=150, min_length=50, do_sample=False)
    return summary[0]['summary_text']

# --- Step 3: Learning Plan ---
def generate_learning_plan(resume, jd):
    plan = summarizer(jd, max_length=120, min_length=40, do_sample=False)
    return f"Recommended learning focus:\n{plan[0]['summary_text']}"

if st.button("Run Job Matching"):
    st.write(job_matching(resume, jd))

if st.button("Run Assessment"):
    st.write(run_assessment(resume, jd))

if st.button("Generate Learning Plan"):
    st.write(generate_learning_plan(resume, jd))
