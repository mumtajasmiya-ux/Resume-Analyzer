import pandas as pd


def skill_match(resume_text, job_role):
    """
    Compare resume skills with job skills from skills.csv
    """

    # Read CSV
    skills_data = pd.read_csv("datasets/skills.csv")

    # Find selected job role
    row = skills_data[skills_data["Job Role"] == job_role]

    if row.empty:
        return [], [], 0

    # Get required skills
    required_skills = row.iloc[0]["Skills"].split(",")

    # Convert resume to lowercase
    resume_text = resume_text.lower()

    matched_skills = []
    missing_skills = []

    # Compare skills
    for skill in required_skills:

        skill = skill.strip()

        if skill.lower() in resume_text:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Calculate skill match percentage
    total = len(required_skills)

    if total == 0:
        score = 0
    else:
        score = round((len(matched_skills) / total) * 100, 2)

    return matched_skills, missing_skills, score