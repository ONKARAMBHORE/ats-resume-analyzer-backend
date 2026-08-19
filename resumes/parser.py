import re
from .constants import SKILLS




# extract email 
def extract_email(text):
    match = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-Z]{2,}", text)

    return match.group() if match else None

# extract phone number

def extract_phone(text):
    match = re.search(r"(\+91[\-\s]?)[6-9]\d{9}",text)
    return match.group() if match else None

# extract skills from resume

def extract_skills(text):
    text = text.lower()
    found = []
    for skill in SKILLS:
        if skill.lower() in text:
            found.append(skill)

    return list(set(found)) # Return unique skills found in the text


# education extraction
def extract_education(text):
    education = []
    keywords = ["b.tech", "b.e","m.tech","mca","bca","diploma","ssc","hsc"]
    lower = text.lower()
    for keyword in keywords:
        if keyword in lower:
            education.append(keyword)
    return education


# experience extraction
def extract_experience(text):
    match = re.findall(r"\d+\+?\s+years?",text.lower())
    return match


# project extraction
def extract_projects(text):
    projects = []
    keywords = ["project","projects"]
    lines = text.split("\n")
    for line in lines:
        for keyword in keywords:
            if keyword in line.lower():
                projects.append(line.strip())
    return projects


# certification extraction
def extract_certifications(text):
    certifications = []
    keywords = [
        "certification",
        "certificate",
        "certified"
    ]
    lines = text.split("\n")
    for line in lines:
        for keyword in keywords:
            if keyword in line.lower():
                certifications.append(line.strip())
    return certifications