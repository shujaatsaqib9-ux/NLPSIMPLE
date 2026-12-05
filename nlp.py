
import re
import unicodedata


# Common English stop words
# "not", "no", "never" jaan boojh kar shamil nahi
STOP_WORDS = {
    "the", "is", "a", "an", "am",
    "are", "of", "in", "at", "to",
    "and", "or", "but", "this", "that",
    "these", "those", "was", "were",
    "be", "been", "being", "it", "its",
    "for", "with", "as", "by", "from"
}


def clean_text(text):
    """Text ko clean aur lowercase karta hai."""

    if not isinstance(text, str):
        raise TypeError("Input text string hona chahiye.")

    text = unicodedata.normalize("NFKC", text)
    text = text.lower()
    text = " ".join(text.split())

    # Punctuation remove, letters/numbers/spaces preserve
    text = re.sub(r"[^\w\s]", " ", text, flags=re.UNICODE)
    text = " ".join(text.split())

    return text


def tokenize(text):
    """Sentence ko words/tokens mein divide karta hai."""

    return clean_text(text).split()


def normalize(text):
    """Text ki standard cleaned form deta hai."""

    return " ".join(tokenize(text))


def remove_stopwords(text):
    """Common English stop words remove karta hai."""

    tokens = tokenize(text)

    useful_words = [
        word for word in tokens
        if word not in STOP_WORDS
    ]

    return useful_words


def split_sentences(text):
    """Text ko sentences mein divide karta hai."""

    if not isinstance(text, str):
        raise TypeError("Input text string hona chahiye.")

    sentences = re.split(r"(?<=[.!?؟])\s+", text.strip())

    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]


def detect_language(text):
    """Urdu script aur English/Latin script ka basic andaza."""

    if not isinstance(text, str):
        raise TypeError("Input text string hona chahiye.")

    for char in text:
        if "\u0600" <= char <= "\u06FF":
            return "urdu_script"

    return "latin_or_other"


def process_text(text):
    """Tamam basic NLP operations ek jagah chalata hai."""

    return {
        "clean_text": clean_text(text),
        "tokens": tokenize(text),
        "normalized": normalize(text),
        "without_stopwords": remove_stopwords(text),
        "sentences": split_sentences(text),
        "language": detect_language(text)
    }


if __name__ == "__main__":

    sentence = input("Enter your sentence: ")

    result = process_text(sentence)

    print("\n--- NLP Results ---")

    for name, value in result.items():
        print(name, ":", value)
