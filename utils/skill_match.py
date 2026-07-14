job_skills = {

    "Python Developer": [
        "python",
        "flask",
        "django",
        "mysql",
        "sql",
        "git",
        "html",
        "css",
        "javascript",
        "numpy",
        "pandas"
    ],

    "Java Developer": [
        "java",
        "spring",
        "hibernate",
        "mysql",
        "sql",
        "git",
        "html",
        "css",
        "javascript"
    ],

    "Web Developer": [
        "html",
        "css",
        "javascript",
        "bootstrap",
        "react",
        "node",
        "php",
        "mysql",
        "git"
    ],

    "Data Analyst": [
        "python",
        "sql",
        "excel",
        "power bi",
        "tableau",
        "numpy",
        "pandas",
        "statistics"
    ]

}


def skill_match(resume_text, job_role):

    resume_text = resume_text.lower()

    required_skills = job_skills.get(job_role, [])

    matched_skills = []

    missing_skills = []

    for skill in required_skills:

        if skill.lower() in resume_text:

            matched_skills.append(skill)

        else:

            missing_skills.append(skill)

    if len(required_skills) == 0:

        match_score = 0

    else:

        match_score = int((len(matched_skills) / len(required_skills)) * 100)

    return matched_skills, missing_skills, match_score