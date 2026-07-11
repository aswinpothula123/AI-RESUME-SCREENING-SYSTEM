from utils.experience import extract_experience

def calculate_similarity(resume_text, resume_skills, job_role, required_skills, required_experience):
    """
    Calculate resume match score based on 5 parameters.
    """
    # 1. Convert required skills to clean list
    job_skills = [
        skill.strip().lower()
        for skill in required_skills.split(",")
        if skill.strip()
    ]

    resume_skills_lower = [skill.lower() for skill in resume_skills]

    # 2. Skills Score (70%)
    matched_skills = [skill for skill in job_skills if skill in resume_skills_lower]
    if job_skills:
        skills_score = (len(matched_skills) / len(job_skills)) * 70
    else:
        skills_score = 0

    # 3. Role Score (20%)
    role_score = 20 if job_role.lower() in resume_text.lower() else 0

    # 4. Experience Score (10%)
    resume_experience = extract_experience(resume_text)
    experience_score = 0
    try:
        req_exp = int(''.join(filter(str.isdigit, str(required_experience))))
        if resume_experience >= req_exp:
            experience_score = 10
    except:
        experience_score = 0

    # 5. Final Combined Marks Score
    final_score = round(skills_score + role_score + experience_score, 2)

    return final_score, matched_skills, job_skills, resume_experience