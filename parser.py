import pdfplumber
import re

def extract_resume_data(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    email = re.findall(r'[\w\.-]+@[\w\.-]+', text)

    phone = re.findall(r'\d{10}', text)

    skills = []

    skill_keywords = [
        "Python",
        "Java",
        "C",
        "C++",
        "HTML",
        "CSS",
        "JavaScript",
        "SQL",
        "Flask"
    ]

    for skill in skill_keywords:
        if skill.lower() in text.lower():
            skills.append(skill)

    return {
        "email": email,
        "phone": phone,
        "skills": skills
    }