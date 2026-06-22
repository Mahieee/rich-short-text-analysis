"""
text_analysis.py
----------------
NLP analysis of the semantic model dataset using NLTK.
Extracts keyword frequencies, top terms per category,
stopword-filtered tokens, and basic text statistics.
"""

import re
from collections import Counter

import nltk
import pandas as pd
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Download required NLTK assets silently
for resource in ("punkt", "punkt_tab", "stopwords"):
    try:
        nltk.download(resource, quiet=True)
    except Exception:
        pass

STOP_WORDS = set(stopwords.words("english"))
STOP_WORDS.update({"also", "one", "two", "first", "year", "years", "used"})


def clean_tokens(text: str) -> list[str]:
    """Lowercase, tokenise, strip punctuation, remove stopwords."""
    text = re.sub(r"[^a-zA-Z\s]", " ", str(text).lower())
    tokens = word_tokenize(text)
    return [t for t in tokens if t.isalpha() and t not in STOP_WORDS and len(t) > 2]


def keyword_frequency(df: pd.DataFrame, column: str = "keywords", top_n: int = 20) -> pd.DataFrame:
    """Return top N keyword tokens across the whole dataset."""
    all_tokens = []
    for text in df[column].dropna():
        all_tokens.extend(clean_tokens(text))
    freq = Counter(all_tokens)
    return pd.DataFrame(freq.most_common(top_n), columns=["token", "count"])


def top_keywords_by_category(df: pd.DataFrame, top_n: int = 5) -> pd.DataFrame:
    """Return top N keyword tokens per category."""
    records = []
    for category, group in df.groupby("category"):
        tokens = []
        for text in group["keywords"].dropna():
            tokens.extend(clean_tokens(text))
        for token, count in Counter(tokens).most_common(top_n):
            records.append({"category": category, "token": token, "count": count})
    return pd.DataFrame(records)


def description_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Descriptive statistics on description length per category."""
    return (
        df.groupby("category")["description_word_count"]
        .agg(["mean", "median", "min", "max", "count"])
        .rename(columns={"mean": "avg_words", "median": "median_words",
                         "min": "min_words", "max": "max_words",
                         "count": "num_entries"})
        .round(1)
        .reset_index()
        .sort_values("num_entries", ascending=False)
    )


def keyword_word_count_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """Distribution of how many words are in each keyword phrase."""
    return df["keyword_word_count"].value_counts().reset_index().rename(
        columns={"keyword_word_count": "words_in_keyword", "count": "frequency"}
    ).sort_values("words_in_keyword")


def all_description_tokens(df: pd.DataFrame) -> list[str]:
    """Return all cleaned tokens from descriptions (for word cloud)."""
    tokens = []
    for text in df["description"].dropna():
        tokens.extend(clean_tokens(text))
    return tokens


def response_diversity_score(df: pd.DataFrame) -> pd.DataFrame:
    """
    Unique token ratio per category:
    higher = more diverse vocabulary in responses.
    """
    records = []
    for category, group in df.groupby("category"):
        tokens = []
        for text in group["description"].dropna():
            tokens.extend(clean_tokens(text))
        total = len(tokens)
        unique = len(set(tokens))
        records.append({
            "category": category,
            "total_tokens": total,
            "unique_tokens": unique,
            "diversity_ratio": round(unique / total, 3) if total else 0,
        })
    return pd.DataFrame(records).sort_values("diversity_ratio", ascending=False)
