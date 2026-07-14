from flask import Flask, render_template, request
import os

from utils.extract_text import extract_text
from utils.text_processing import clean_text
from utils.skill_match import skill_match
from utils.ats_score import calculate_ats_score
from utils.resume_sections import analyze_resume_sections
from utils.job_loader import load_job_description


from model.similarity import calculate_similarity

from utils.recommendation import generate_recommendations


app = Flask(__name__)

# ==========================================================
# Configuration
# ==========================================================

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ==========================================================
# Home Page
# ==========================================================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================================================
# Upload Page
# ==========================================================

@app.route("/upload")
def upload():
    return render_template("upload.html")


# ==========================================================
# About Page
# ==========================================================

@app.route("/about")
def about():
    return render_template("about.html")


# ==========================================================
# Resume Analysis
# ==========================================================

@app.route("/analyze", methods=["POST"])
def analyze():

    # -----------------------------
    # Check Resume Upload
    # -----------------------------
    if "resume" not in request.files:
        return "No Resume Uploaded"

    file = request.files["resume"]

    if file.filename == "":
        return "Please Select a Resume"

    # -----------------------------
    # Get Selected Job Role
    # -----------------------------
    job_role = request.form.get("job_role")

    if not job_role:
        return "Please Select a Job Role"

    # -----------------------------
    # Save Uploaded Resume
    # -----------------------------
    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    # =====================================================
    # Step 1 : Extract Resume Text
    # =====================================================

    original_text = extract_text(filepath)

    # =====================================================
    # Step 2 : Clean Resume Text
    # =====================================================

    cleaned_text = clean_text(original_text)

    # =====================================================
    # Step 3 : Load Job Description
    # =====================================================

    job_description = load_job_description(job_role)

    if job_description is None or job_description.strip() == "":
        job_description = "No Job Description Found."

    cleaned_job_description = clean_text(job_description)

    print("===================================")
    print("Selected Job Role :", job_role)
    print("===================================")

    # =====================================================
    # Step 4 : Cosine Similarity
    # =====================================================

    match_score = calculate_similarity(
        cleaned_text,
        cleaned_job_description
    )

    print("Resume Match Score :", match_score)

    # =====================================================
    # Step 5 : Skill Matching
    # =====================================================

    matched_skills, missing_skills, _ = skill_match(
        cleaned_text,
        job_role
    )
    recommendations = generate_recommendations(missing_skills)
    
    # =====================================================
    # Step 6 : ATS Score
    # =====================================================

    ats_score = calculate_ats_score(match_score)

    # =====================================================
    # Step 7 : Resume Sections
    # =====================================================

    sections = analyze_resume_sections(cleaned_text)

    # =====================================================
    # Step 8 : Display Result
    # =====================================================
    
    return render_template(
        "result.html",

        job_role=job_role,

        original_text=original_text,
        cleaned_text=cleaned_text,

        job_description=job_description,

        matched_skills=matched_skills,
        missing_skills=missing_skills,

        match_score=round(match_score, 2),
        ats_score=round(ats_score, 2),
        recommendations=recommendations,

        sections=sections
    )


# ==========================================================
# Run Application
# ==========================================================

if __name__ == "__main__":
    app.run(debug=True)