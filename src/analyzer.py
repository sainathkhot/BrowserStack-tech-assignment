import re
from collections import Counter


def analyze_repeated_words(headers):
    words = []

    for header in headers:
        extracted = re.findall(r"\b[a-zA-Z]+\b", header.lower())
        words.extend(extracted)

    counts = Counter(words)

    repeated = {
        word: count
        for word, count in counts.items()
        if count > 2
    }

    return repeated
