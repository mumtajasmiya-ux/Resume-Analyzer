def analyze_sections(text):

    text = text.lower()

    sections = {

        "Contact Information": False,
        "Education": False,
        "Skills": False,
        "Experience": False,
        "Projects": False,
        "Certifications": False

    }

    # Contact

    if (
        "@" in text
        or "gmail" in text
        or "phone" in text
        or "mobile" in text
    ):
        sections["Contact Information"] = True

    # Education

    education_keywords = [
        "education",
        "b.e",
        "b.tech",
        "bsc",
        "msc",
        "college",
        "university",
        "cgpa",
        "degree"
    ]

    if any(word in text for word in education_keywords):
        sections["Education"] = True

    # Skills

    skill_keywords = [
        "skills",
        "python",
        "java",
        "sql",
        "html",
        "css",
        "javascript",
        "flask"
    ]

    if any(word in text for word in skill_keywords):
        sections["Skills"] = True

    # Experience

    experience_keywords = [
        "experience",
        "internship",
        "worked",
        "company",
        "employee"
    ]

    if any(word in text for word in experience_keywords):
        sections["Experience"] = True

    # Projects

    project_keywords = [
        "project",
        "projects",
        "developed",
        "implemented",
        "created"
    ]

    if any(word in text for word in project_keywords):
        sections["Projects"] = True

    # Certifications

    certificate_keywords = [
        "certificate",
        "certification",
        "coursera",
        "udemy",
        "nptel"
    ]

    if any(word in text for word in certificate_keywords):
        sections["Certifications"] = True

    return sections