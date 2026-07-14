import os

# Folder containing all job description files
JOB_FOLDER = os.path.join("datasets", "jobs")

# Mapping of job roles to text files
JOB_FILES = {
    "Python Developer": "python_developer.txt",
    "Java Developer": "java_developer.txt",
    "Data Analyst": "data_analyst.txt",
    "AI Engineer": "ai_engineer.txt",
    "Web Developer": "web_developer.txt"
}


def load_job_description(job_role):
    """
    Loads the job description based on the selected job role.
    """

    print("Selected Job Role:", job_role)

    filename = JOB_FILES.get(job_role)

    if filename is None:
        print("Job role not found in JOB_FILES dictionary.")
        return "No Job Description Found."

    filepath = os.path.join(JOB_FOLDER, filename)

    print("Looking for file:", filepath)

    if not os.path.exists(filepath):
        print("File does not exist.")
        return "Job description file not found."

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            description = file.read()

        if description.strip() == "":
            return "Job description file is empty."

        return description

    except Exception as e:
        print("Error:", e)
        return "Unable to load job description."