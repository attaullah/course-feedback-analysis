"""Data loading utilities for CSV and Google Sheets."""
import pandas as pd
import streamlit as st

def load_csv(uploaded_file):
    """Load a CSV file into a DataFrame."""
    return pd.read_csv(uploaded_file)

def load_google_sheet(sheet_id):
    """Load data from a public Google Sheet by its ID or full URL."""
    try:
        # If the user pasted the entire Google Sheet URL, extract the ID
        if "docs.google.com/spreadsheets" in str(sheet_id):
            parts = str(sheet_id).split("/d/")
            if len(parts) > 1:
                sheet_id = parts[1].split("/")[0]
        
        # Clean up any whitespace/newlines from input
        sheet_id = str(sheet_id).strip()
        
        url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv"
        return pd.read_csv(url)
    except Exception as e:
        st.error(f"⚠️ Google Sheets error: {e}")
        return None

def detect_course_columns(df):
    """Auto-detect columns that contain course names."""
    from config import COURSE_COLUMNS
    found = [c for c in COURSE_COLUMNS if c in df.columns]
    if not found:
        # fallback: any column with 'course' in name
        found = [c for c in df.columns if 'course' in c.lower()]
    return found

def detect_likert_columns(df):
    """Detect Likert-scale question columns (contain '[' bracket)."""
    return [c for c in df.columns if '[' in c]

def detect_open_ended_columns(df):
    """Detect open-ended / text feedback columns."""
    from config import OPEN_ENDED_KEYWORDS
    cols = []
    for c in df.columns:
        cl = c.lower()
        if any(k.lower() in cl for k in OPEN_ENDED_KEYWORDS):
            cols.append(c)
    # Also grab "General comment/feedback" exactly
    if "General comment/feedback" in df.columns and "General comment/feedback" not in cols:
        cols.append("General comment/feedback")
    return cols
