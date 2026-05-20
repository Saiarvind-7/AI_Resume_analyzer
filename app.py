# AI_Reimport streamlit as st
import PyPDF2

# Page Title
st.title("📄 AI Resume Analyzer")
st.write("Analyze resumes using Python and AI concepts")

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type="pdf"
)

if uploaded_file is not None:

    # Read PDF
    pdf_reader = PyPDF2.PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:
        extracted = page.extract_text()

        if extracted:
            text += extracted

    # Display Extracted Text
    st.subheader("Resume Extracted")

    st.write(text[:1500])

    # Skill Detection
    skills = []

    skill_keywords = [
        "Python",
        "Java",
        "C",
        "C++",
        "Machine Learning",
        "AI",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "Data Science",
        "React",
        "Node.js",
        "MongoDB",
        "Git",
        "Cloud",
        "Deep Learning"
    ]

    for skill in skill_keywords:
        if skill.lower() in text.lower():
            skills.append(skill)

    # AI Analysis Section
    st.subheader("AI Resume Analysis")

    # Skills Detected
    st.write("## ✅ Skills Detected")

    if skills:
        for skill in skills:
            st.success(skill)
    else:
        st.warning("No matching skills detected")

    # Strengths
    st.write("## 💪 Resume Strengths")

    st.write("""
    - Good technical profile
    - Relevant skills identified
    - Resume contains technical keywords
    - Suitable for software-related roles
    """)

    # Improvements
    st.write("## 📌 Improvements Suggested")

    st.write("""
    - Add more project descriptions
    - Include certifications
    - Improve resume formatting
    - Add internship experience
    - Add achievements and leadership activities
    """)

    # ATS Score
    ats_score = min(len(skills) * 10, 100)

    st.write("## 📊 ATS Score")

    st.progress(ats_score / 100)

    st.write(f"### {ats_score}/100")

    # Final Message
    if ats_score >= 70:
        st.success("Strong Resume")
    elif ats_score >= 40:
        st.warning("Average Resume")
    else:
        st.error("Resume Needs Improvement")sume_analyzer
