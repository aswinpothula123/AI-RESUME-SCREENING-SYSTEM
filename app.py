import os
from flask import Flask, render_template, request

from utils.parser import extract_text
from utils.preprocess import clean_text
from utils.extractor import extract_skills
from utils.similarity import calculate_similarity
from utils.missing_skills import find_missing_skills
from utils.candidate_info import extract_candidate_info

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "resumes")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    if "resume" not in request.files:
        return "No file uploaded", 400
        
    resume = request.files["resume"]
    if resume.filename == "":
        return "Please select a valid PDF document.", 400

    file_path = os.path.join(app.config["UPLOAD_FOLDER"], resume.filename)
    resume.save(file_path)

    # Collect form constraints
    job_role = request.form["job_role"]
    required_skills = request.form["skills"]
    required_experience = request.form["experience"]

    # Execute text extraction pipeline
    resume_text = extract_text(file_path) or ""
    clean_resume = clean_text(resume_text)
    
    # Process information extraction layers
    candidate = extract_candidate_info(resume_text)
    resume_skills = extract_skills(clean_resume)

    # Process scoring framework matrix
    score, matched_skills, job_skills, resume_experience = calculate_similarity(
        resume_text,
        resume_skills,
        job_role,
        required_skills,
        required_experience
    )

    missing_skills = find_missing_skills(resume_skills, job_skills)

    return render_template(
        "result.html",
        filename=resume.filename,
        candidate=candidate,
        score=score,
        job_role=job_role,
        experience=required_experience,
        resume_experience=resume_experience,
        resume_skills=matched_skills,
        missing_skills=missing_skills,
        resume_text=resume_text
    )

if __name__ == "__main__":
    app.run(debug=True)