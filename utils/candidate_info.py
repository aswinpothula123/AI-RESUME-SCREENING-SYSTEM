import re

def extract_candidate_info(resume_text):
    """
    Scans document strings to reconstruct primary candidate contact profiles.
    """
    candidate = {
        "name": "Not Found",
        "email": "Not Found",
        "phone": "Not Found",
        "linkedin": "Not Found",
        "github": "Not Found"
    }

    # Extract uppercase candidate headers
    lines = resume_text.split("\n")
    for line in lines:
        line = line.strip()
        if len(line) > 3 and line.isupper() and not any(x in line for x in ["RESUME", "CV", "SUMMARY", "OBJECTIVE"]):
            candidate["name"] = line.title()
            break

    email = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", resume_text)
    if email:
        candidate["email"] = email.group().strip()

    phone = re.search(r"(\+91[- ]?)?[6-9]\d{9}", resume_text)
    if phone:
        candidate["phone"] = phone.group().strip()

    linkedin = re.search(r"https?://(www\.)?linkedin\.com/in/[A-Za-z0-9_-]+", resume_text, re.IGNORECASE)
    if linkedin:
        candidate["linkedin"] = linkedin.group().strip()

    github = re.search(r"https?://(www\.)?github\.com/[A-Za-z0-9_-]+", resume_text, re.IGNORECASE)
    if github:
        candidate["github"] = github.group().strip()

    return candidate