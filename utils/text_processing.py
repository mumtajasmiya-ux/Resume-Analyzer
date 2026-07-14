import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Initialize Lemmatizer
lemmatizer = WordNetLemmatizer()

# English Stopwords
STOP_WORDS = set(stopwords.words("english"))


def clean_text(text):

    if not text:
        return ""

    # Lowercase
    text = text.lower()

    # Remove Numbers
    text = re.sub(r"\d+", " ", text)

    # Remove Punctuation
    text = re.sub(r"[^\w\s]", " ", text)

    # Split Words
    words = text.split()

    # Remove Stopwords
    words = [
        word for word in words
        if word not in STOP_WORDS
    ]

    # Lemmatization
    words = [
        lemmatizer.lemmatize(word)
        for word in words
    ]

    # Join Again
    text = " ".join(words)

    # Remove Extra Spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()