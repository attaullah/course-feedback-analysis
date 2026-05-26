"""Scoring engine: computes section averages, weighted scores, grades."""
import pandas as pd
import numpy as np
from config import LIKERT_MAP, WEIGHTS, SECTION_KEYS
from data_loader import detect_course_columns, detect_likert_columns


def map_likert(df):
    """Convert Likert text responses to numeric scores."""
    likert_cols = detect_likert_columns(df)
    df = df.copy()
    for c in likert_cols:
        df[c] = df[c].map(LIKERT_MAP)
    return df, likert_cols


def compute_scores(df):
    """Compute per-course section averages, weighted scores, grades, RAG."""
    df, likert_cols = map_likert(df)
    course_cols = detect_course_columns(df)

    if not course_cols or not likert_cols:
        return pd.DataFrame()

    records = []
    for ccol in course_cols:
        temp = df[[ccol] + likert_cols].rename(columns={ccol: "Course"})
        temp = temp[temp["Course"].notna() & (temp["Course"].astype(str).str.strip() != "")]
        if not temp.empty:
            records.append(temp)

    if not records:
        return pd.DataFrame()

    flat = pd.concat(records, ignore_index=True)
    results = []

    for course in flat["Course"].unique():
        cdf = flat[flat["Course"] == course]
        rec = {"Course": course, "Responses": len(cdf)}
        weighted, total_w = 0, 0

        for sec, key in SECTION_KEYS.items():
            cols = [c for c in likert_cols if key in c]
            if cols:
                avg = round(cdf[cols].mean().mean(), 2)
                rec[sec] = avg
                weighted += avg * WEIGHTS[sec] * 20
                total_w += WEIGHTS[sec]
            else:
                rec[sec] = None

        final = round(weighted / total_w, 2) if total_w else 0
        grade = "Excellent" if final >= 80 else "Good" if final >= 65 else "Needs Attention"
        rag = "🟢" if final >= 80 else "🟠" if final >= 65 else "🔴"

        rec.update({"Weighted Score": final, "Grade": grade, "RAG": rag})
        results.append(rec)

    return pd.DataFrame(results)


def get_section_scores(row):
    """Extract section name-value pairs from a scores row."""
    sections = list(SECTION_KEYS.keys())
    return {s: row[s] for s in sections if s in row and row[s] is not None and not pd.isna(row[s])}
