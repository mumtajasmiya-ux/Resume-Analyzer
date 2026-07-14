from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(resume_text, job_description):
    """
    Calculate similarity between resume and job description
    using TF-IDF and Cosine Similarity.
    """

    # Check if either text is empty
    if not resume_text.strip() or not job_description.strip():
        return 0

    # Create TF-IDF Vectorizer
    vectorizer = TfidfVectorizer()

    # Convert both texts into vectors
    vectors = vectorizer.fit_transform([resume_text, job_description])

    # Calculate cosine similarity
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])

    # Convert to percentage
    score = round(similarity[0][0] * 100, 2)

    return score