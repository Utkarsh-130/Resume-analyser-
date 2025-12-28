import streamlit as st
import matplotlib.pyplot as plt
from utils import extract_text_from_pdf, calculate_similarity
# Page Setup
st.set_page_config(page_title="Resume Job Match Scorer", page_icon="📄", layout="wide")


with open('style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)



with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100)
    st.title("Resume Matcher")
    st.markdown("### 🔍 How it Works")
    st.info("""
    1. **Upload** your resume (PDF).
    2. **Paste** the job description.
    3. **Analyze** to see your match score.
    """)
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.write("""
    This tool uses **TF-IDF Vectorization** and **Cosine Similarity** to compare your resume against a job description, helping you optimize your application.
    """)


st.markdown('<div class="header-style">📄 Resume Job Match Scorer</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 1])

with col1:
    st.markdown('<div class="sub-header">1. Upload Resume</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload PDF", type=['pdf'], label_visibility="collapsed")

with col2:
    st.markdown('<div class="sub-header">2. Job Description</div>', unsafe_allow_html=True)
    job_description = st.text_area("Paste JD here...", height=200, label_visibility="collapsed")

st.markdown("---")

if st.button("🚀 Analyze Match"):
    if not uploaded_file:
        st.warning("⚠️ Please upload your resume.")
    elif not job_description:
        st.warning("⚠️ Please paste the job description.")
    else:
        with st.spinner("🔍 Analyzing match..."):
            resume_text = extract_text_from_pdf(uploaded_file)
            if not resume_text:
                st.error("❌ Could not extract text from PDF.")
            else:
                score, _, _ = calculate_similarity(resume_text, job_description)
                
                # Results Section
                st.markdown("### 📊 Analysis Results")
                
                res_col1, res_col2 = st.columns([1, 2])
                
                with res_col1:
                    st.markdown('<div class="metric-box">', unsafe_allow_html=True)
                    st.metric("Match Score", f"{score}%")
                    st.markdown('</div>', unsafe_allow_html=True)
                
                with res_col2:
                   
                    fig, ax = plt.subplots(figsize=(6, 1))
                    ax.set_xlim(0, 100)
                    ax.set_ylim(0, 1)
                    
                 
                    ax.barh(0, 100, color='#e0e0e0', height=0.5)
                    
                    # Score bar
                    color = '#ff4b4b' if score < 40 else '#ffa726' if score < 70 else '#0f9d58'
                    ax.barh(0, score, color=color, height=0.5)
                    
                    ax.axis('off')
                    st.pyplot(fig)
                    
                    if score < 40:
                        st.warning("⚠️ Low Match: Consider tailoring your resume heavily.")
                    elif score < 70:
                        st.info("✅ Good Match: Your resume aligns well, but could be better.")
                    else:
                        st.success("🎉 Excellent Match: Strong alignment!")