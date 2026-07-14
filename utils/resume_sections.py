def analyze_resume_sections(resume_text):

    text = resume_text.lower()

    sections = {

        "Career Objective":
            "objective" in text or "career objective" in text,

        "Education":
            "education" in text,

        "Skills":
            "skills" in text,

        "Projects":
            "project" in text or "projects" in text,

        "Internship":
            "internship" in text,

        "Experience":
            "experience" in text or "work experience" in text,

        "Certifications":
            "certification" in text or "certifications" in text,

        "Achievements":
            "achievement" in text or "achievements" in text,

        "Languages":
            "language" in text or "languages" in text,

        "Hobbies":
            "hobbies" in text or "interests" in text,

        "Contact":
            "@" in text or "phone" in text or "mobile" in text

    }

    return sections