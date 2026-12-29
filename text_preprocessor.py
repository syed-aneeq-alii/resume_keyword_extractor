
import nltk
import spacy
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer


# Load the English language model
nlp = spacy.load("en_core_web_sm")

# Initialize NLP tools
stemmer = PorterStemmer()
stop_words = set(stopwords.words("english"))


# STEP 1: Tokenization
def tokenize_text(text):
    tokens = word_tokenize(text)
    return tokens


# STEP 2: Stopword Removal
def remove_stopwords(tokens):
    filtered_words = [
        word for word in tokens
        if word.lower() not in stop_words and word.isalpha()
    ]
    return filtered_words


# STEP 3: Stemming
def perform_stemming(tokens):
    stemmed_words = [
        stemmer.stem(word) for word in tokens
    ]
    return stemmed_words


# STEP 4: Lemmatization
def perform_lemmatization(text):
    doc = nlp(text)

    lemmatized_words = [
        token.lemma_.lower()
        for token in doc
        if not token.is_stop and token.is_alpha
    ]
    return lemmatized_words


# Complete NLP preprocessing pipeline
def preprocess_text(text):

    tokens = tokenize_text(text)

    filtered_tokens = remove_stopwords(tokens)

    stemmed_tokens = perform_stemming(filtered_tokens)

    lemmatized_tokens = perform_lemmatization(text)

    results = {
        "Tokenization": tokens,
        "Stopword Removal": filtered_tokens,
        "Stemming": stemmed_tokens,
        "Lemmatization": lemmatized_tokens
    }

    return results


# Test the preprocessing module independently
if __name__ == "__main__":

    resume_text = """
    John is a software developer with experience in Python,
    Java, SQL, Machine Learning and Web Development.
    He has worked on developing applications and managing databases.
    """

    results = preprocess_text(resume_text)

    print("\n========== ORIGINAL RESUME TEXT ==========")
    print(resume_text)

    for step, output in results.items():
        print(f"\n========== {step.upper()} ==========")
        print(output)
