from utils.extract_text import extract_text
from ai.preprocess import clean_text


def analyze_resume(filepath):
    """
    Extract and clean resume text.

    Args:
        filepath (str): Path to the uploaded resume.

    Returns:
        dict: Original and cleaned resume text.
    """

    # Extract text from the resume
    original_text = extract_text(filepath)

    # Clean the extracted text
    cleaned_text = clean_text(original_text)

    return {
        "original_text": original_text,
        "clean_text": cleaned_text
    }