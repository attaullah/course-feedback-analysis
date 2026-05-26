"""Sentiment analysis utilities for open-ended feedback."""
import pandas as pd
import re
from collections import Counter

try:
    from nltk.sentiment import SentimentIntensityAnalyzer
    _sia = SentimentIntensityAnalyzer()
except Exception:
    _sia = None


def clean_text(text):
    text = str(text).lower()
    return re.sub(r"[^a-z\s]", "", text)


def sentiment_label(text):
    if pd.isna(text) or str(text).strip() == "":
        return "Neutral"
    if _sia is None:
        return "Neutral"
    score = _sia.polarity_scores(str(text))["compound"]
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    return "Neutral"


def add_sentiment_columns(df, open_cols):
    """Add sentiment label columns for each open-ended question."""
    df = df.copy()
    for q in open_cols:
        if q in df.columns:
            df[q + "_Sentiment"] = df[q].apply(sentiment_label)
    return df


def get_sentiment_summary(course_df, open_cols):
    """Return positive/negative/neutral counts for a filtered course df."""
    pos = neg = neu = 0
    for q in open_cols:
        col = q + "_Sentiment"
        if col in course_df.columns:
            counts = course_df[col].value_counts()
            pos += counts.get("Positive", 0)
            neg += counts.get("Negative", 0)
            neu += counts.get("Neutral", 0)
    return {"Positive": pos, "Negative": neg, "Neutral": neu}


def get_complaints(course_df, open_cols, top_n=10):
    """Extract most common words from negative feedback."""
    STOP_WORDS = {
        "the", "a", "an", "is", "was", "are", "were", "be", "been", "being",
        "have", "has", "had", "do", "does", "did", "will", "would", "could",
        "should", "may", "might", "shall", "can", "need", "dare", "ought",
        "to", "of", "in", "for", "on", "with", "at", "by", "from", "as",
        "into", "through", "during", "before", "after", "above", "below",
        "between", "out", "off", "over", "under", "again", "further", "then",
        "once", "here", "there", "when", "where", "why", "how", "all", "both",
        "each", "few", "more", "most", "other", "some", "such", "no", "nor",
        "not", "only", "own", "same", "so", "than", "too", "very", "just",
        "because", "but", "and", "or", "if", "while", "about", "up", "it",
        "its", "this", "that", "these", "those", "i", "me", "my", "we", "our",
        "you", "your", "he", "him", "his", "she", "her", "they", "them", "their",
        "what", "which", "who", "whom", "even", "also", "dont", "doesnt", "didnt",
    }
    negative_text = []
    for q in open_cols:
        col = q + "_Sentiment"
        if col in course_df.columns:
            neg_rows = course_df[course_df[col] == "Negative"][q].dropna()
            negative_text.extend(neg_rows.tolist())

    words = []
    for t in negative_text:
        for w in clean_text(t).split():
            if w not in STOP_WORDS and len(w) > 2:
                words.append(w)

    return Counter(words).most_common(top_n), words


def sentiment_rag(neg_pct):
    if neg_pct >= 30:
        return "🔴 Red"
    elif neg_pct >= 15:
        return "🟠 Amber"
    return "🟢 Green"
