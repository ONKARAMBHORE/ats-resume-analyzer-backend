# Contains the actual ATS comparison and scoring logic 
# separately from the API views.



import re


def clean_text(text):
   
   # Convert text into normalized words.
    
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_keywords(text):
    """
    Extract unique words from text.
    """
    text = clean_text(text)
    words = text.split()
    return set(words)

def keyword_matching(resume_text, job_text):
    """
    Compare keywords between resume and job description.
    """
    resume_keywords = extract_keywords(resume_text)
    job_keywords = extract_keywords(job_text)
    matched = resume_keywords.intersection(job_keywords)
    missing = job_keywords - resume_keywords
    if len(job_keywords) > 0:
        percentage = (
            len(matched) / len(job_keywords)
        ) * 100
    else:
        percentage = 0
    return {
        "matched": sorted(matched),
        "missing": sorted(missing),
        "percentage": round(percentage, 2)
    }


    
#    Compare extracted resume skills with skills mentioned in job description.
    
def skill_matching(resume_skills, job_skills):

    resume_skills = [
        clean_text(skill)
        for skill in resume_skills
    ]

    job_skills = [
        clean_text(skill)
        for skill in job_skills
    ]

    matched = [
        skill
        for skill in job_skills
        if skill in resume_skills
    ]

    missing = [
        skill
        for skill in job_skills
        if skill not in resume_skills
    ]

    if len(job_skills) > 0:

        percentage = (
            len(matched) / len(job_skills)
        ) * 100

    else:

        percentage = 0

    return {
        "matched": matched,
        "missing": missing,
        "percentage": round(percentage, 2)
    }


def extract_job_skills(skills_text):
    """
    Convert comma-separated job skills into a list.
    """
    skills = skills_text.split(",")
    skills = [
        clean_text(skill)
        for skill in skills
        if skill.strip()
    ]
    return list(set(skills))




# combines keyword and skills matching into the final ATS score
# calculate final ATS match score
def calculate_ats_score(keyword_percentage, skill_percentage):
    keyword_weight = 40
    skill_weight = 60

    score = (keyword_percentage * keyword_weight / 100) +(skill_percentage * skill_weight / 100)

    return round(score, 2)



# convert the numeric ATS score into an easy to understand category

def get_score_category(score):
    if score >= 80:
        return "Excellent"
    elif score >= 65:
        return "Good"
    elif score >= 50:
        return "Average"
    else:
        return "Poor"

    

# Calculate the seperate scores for skills, experience and education 

def calculate_section_score(resume_text, job_text, section_keywords):

    resume_text = clean_text(resume_text)
    job_text = clean_text(job_text)

    matched = []

    for keyword in section_keywords:

        if keyword in resume_text and keyword in job_text:
            matched.append(keyword)

    if not section_keywords:
        return 0

    score = (
        len(matched) / len(section_keywords)
    ) * 100

    return round(score, 2)