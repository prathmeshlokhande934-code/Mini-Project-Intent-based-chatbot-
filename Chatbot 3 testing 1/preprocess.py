import nltk
from nltk.corpus import stopwords

nltk.download('stopwords')

# Load stopwords
stop_words = set(stopwords.words('english'))

# ✅ Keep important conversational words
important_words = {"how", "are", "you", "what", "is"}

# Remove these from stopwords
stop_words = stop_words - important_words


def preprocess(text):
    text = text.lower()
    words = text.split()

    # Remove stopwords except important ones
    filtered = [word for word in words if word not in stop_words]

    return " ".join(filtered)