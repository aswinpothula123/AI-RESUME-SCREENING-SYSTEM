def find_missing_skills(resume_skills, job_skills):
    """
    Returns required items missing from detected arrays.
    """
    resume_set = {s.lower() for s in resume_skills}
    job_set = {s.lower() for s in job_skills}
    
    return sorted(list(job_set - resume_set))