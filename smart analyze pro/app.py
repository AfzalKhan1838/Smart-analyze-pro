import streamlit as st
import PyPDF2
import docx
import re

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="AI Resume Analyzer Pro",
    page_icon="🚀",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #
st.markdown("""
<style>

html, body, [class*="css"]  {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    color: white;
}

.main-title {
    font-size: 48px;
    font-weight: 700;
    text-align: center;
    background: -webkit-linear-gradient(#00f5ff, #ff00c8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    margin-bottom: 30px;
    color: #d1d5db;
}

.card {
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(12px);
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
    margin-bottom: 25px;
}

.score-circle {
    font-size: 40px;
    font-weight: bold;
    text-align: center;
    padding: 20px;
    border-radius: 50%;
    width: 120px;
    height: 120px;
    margin: auto;
    background: linear-gradient(135deg, #00f5ff, #ff00c8);
    display: flex;
    align-items: center;
    justify-content: center;
    color: white;
}

.section-title {
    font-size: 26px;
    font-weight: bold;
    margin-bottom: 15px;
    color: #00f5ff;
}

.success-box {
    padding: 15px;
    border-radius: 12px;
    background: linear-gradient(90deg, #00c853, #64dd17);
    font-weight: bold;
    text-align: center;
}

.warning-box {
    padding: 15px;
    border-radius: 12px;
    background: linear-gradient(90deg, #ff9100, #ff3d00);
    font-weight: bold;
    text-align: center;
}

.error-box {
    padding: 15px;
    border-radius: 12px;
    background: linear-gradient(90deg, #ff1744, #d50000);
    font-weight: bold;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ---------------- #
st.markdown("<div class='main-title'>🚀 AI Resume Analyzer Pro</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Upload your resume and get smart HR-style analysis 💼✨</div>", unsafe_allow_html=True)

uploaded_file = st.file_uploader("📂 Upload Resume (PDF or DOCX)", type=["pdf", "docx"])


# ---------------- Extract Functions ---------------- #

def extract_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text()
    return text


def extract_docx(file):
    doc = docx.Document(file)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text


# ---------------- Resume Analysis Logic ---------------- #

def analyze_resume(text):
    score = 0
    feedback = []
    word_count = len(text.split())

    if 300 <= word_count <= 700:
        score += 2
    else:
        feedback.append("Improve resume length (Ideal: 300–700 words).")

    skills = ["python", "java", "c++", "machine learning", "data science",
              "sql", "html", "css", "javascript", "react"]

    skill_found = [skill for skill in skills if skill in text.lower()]

    if len(skill_found) >= 3:
        score += 3
    else:
        feedback.append("Add more technical skills.")

    if "project" in text.lower():
        score += 2
    else:
        feedback.append("Add project section.")

    if "experience" in text.lower() or "intern" in text.lower():
        score += 2
    else:
        feedback.append("Add internship or work experience.")

    if re.search(r"\S+@\S+", text):
        score += 1
    else:
        feedback.append("Add professional email address.")

    return score, feedback


# ---------------- MAIN ---------------- #

if uploaded_file is not None:

    if uploaded_file.type == "application/pdf":
        resume_text = extract_pdf(uploaded_file)
    else:
        resume_text = extract_docx(uploaded_file)

    score, feedback = analyze_resume(resume_text)

    # SCORE CARD
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>📊 Resume Score</div>", unsafe_allow_html=True)

    st.markdown(f"<div class='score-circle'>{score}/10</div>", unsafe_allow_html=True)
    st.progress(score / 10)

    if score >= 8:
        st.markdown("<div class='success-box'>🔥 Excellent Resume! HR Friendly & Placement Ready!</div>", unsafe_allow_html=True)
    elif score >= 5:
        st.markdown("<div class='warning-box'>👍 Good Resume. Some improvements needed.</div>", unsafe_allow_html=True)
    else:
        st.markdown("<div class='error-box'>❌ Resume needs major improvement.</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # SUGGESTIONS
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>📌 Suggestions</div>", unsafe_allow_html=True)

    if feedback:
        for point in feedback:
            st.write("🔹", point)
    else:
        st.success("No major issues found. Well Done! 👏")

    st.markdown("</div>", unsafe_allow_html=True)

    # PREVIEW
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>📄 Resume Preview</div>", unsafe_allow_html=True)
    st.text_area("", resume_text, height=300)
    st.markdown("</div>", unsafe_allow_html=True)