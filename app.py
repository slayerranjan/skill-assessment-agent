import streamlit as st
import requests
import os

# ---------- Page config ----------
st.set_page_config(page_title="Skill Assessment Agent", layout="wide")

# ---------- Greeting ----------
st.markdown("<h1>AI-Powered Skill Assessment Agent</h1>", unsafe_allow_html=True)
st.markdown("Hi! Paste your resume and job description below, and I'll help identify skill gaps and generate a personalized learning plan.")

# ---------- Input ----------
resume_text = st.text_area("Paste your Resume", height=200)
jd_text = st.text_area("Paste the Job Description", height=200)

# ---------- Buttons ----------
if st.button("Run Assessment"):
    if not resume_text.strip() or not jd_text.strip():
        st.warning("Please paste both Resume and Job Description.")
    else:
        # Example Hugging Face API call
        api_url = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
        headers = {"Authorization": f"Bearer {os.getenv('HF_API_KEY')}"}
        payload = {"inputs": f"Compare Resume: {resume_text} with JD: {jd_text}. Identify missing and weak skills."}

        response = requests.post(api_url, headers=headers, json=payload)
        result = response.json()

        st.markdown("### Skill Gap Analysis")
        st.write(result)

if st.button("Generate Learning Plan"):
    if not resume_text.strip() or not jd_text.strip():
        st.warning("Please paste both Resume and Job Description.")
    else:
        api_url = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
        headers = {"Authorization": f"Bearer {os.getenv('HF_API_KEY')}"}
        payload = {"inputs": f"Based on Resume: {resume_text} and JD: {jd_text}, generate a personalized learning plan with resources and time estimates."}

        response = requests.post(api_url, headers=headers, json=payload)
        result = response.json()

        st.markdown("### Personalized Learning Plan")
        st.write(result)
