import re

def extract_skills(clean_resume):
    """
    Scan normalized textual arrays for recognized tech/soft skill sets.
    """
    skills_database = [
        # Programming Languages
        "python", "java", "c", "c++", "javascript", "typescript", "r",
        # Web Technologies
        "html", "css", "bootstrap", "react", "angular", "node.js", "express",
        # Databases
        "sql", "mysql", "mongodb", "postgresql", "sqlite",
        # Frameworks
        "flask", "django", "spring", "spring boot",
        # Data Science / AI
        "machine learning", "deep learning", "artificial intelligence", "nlp",
        "pandas", "numpy", "matplotlib", "seaborn", "scikit-learn", "tensorflow", "keras",
        # Cloud & Tools
        "git", "github", "docker", "aws", "azure", "google workspace", "power bi", "tableau", "ms excel", "excel",
        # Soft Skills
        "communication", "leadership", "teamwork", "problem solving"
    ]

    found_skills = []
    resume_lower = clean_resume.lower()

    for skill in skills_database:
        # Enforce strict text boundaries to block false-positives
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, resume_lower):
            found_skills.append(skill)

    final_skills = list(set(found_skills))
    
    # Deduplicate overlapping variations
    if "ms excel" in final_skills and "excel" in final_skills:
        final_skills.remove("excel")

    return sorted(final_skills)