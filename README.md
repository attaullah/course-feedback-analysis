# QEC Course Feedback Intelligence System 📊

> A modern, premium analytics dashboard built with **Streamlit** to analyze course evaluation feedback from CSV or public Google Sheets. It includes advanced features like automated scoring, visual radars, heatmaps, student sentiment analysis (using NLTK), and professional PDF report generation with SMTP email delivery.

---

## ✨ Features

- **📂 Dual-Channel Data Input:** Support for uploading local CSV feedback sheets or directly connecting to public Google Sheets (using either a raw Sheet ID or full spreadsheet URL).
- **📊 Leaderboard & KPI Dashboard:** Instant summary cards of overall course performance, response counts, average scores, and graded classes.
- **🕸️ Performance Radar & Breakdown:** Deep dive into specific courses showing radar profiles across key metric sections (e.g. Objectives, Delivery, Resources) alongside dynamic status ratings.
- **🗣️ Advanced Sentiment Analysis:** Integrates NLP (using NLTK's `SentimentIntensityAnalyzer`) to classify student open-ended feedback as Positive, Neutral, or Negative, generating interactive donut distributions, keyword trend lists, word clouds, and automatic textual summaries.
- **📈 Trends & Cross-Comparison:** Interactive Plotly line charts tracking performance indicators across courses to pinpoint excellence and bottlenecks.
- **📄 PDF Export & Automated Emailing:** Generates professional, publication-quality PDF reports for course coordinators, complete with custom visualization images, score tables, and a certificate of performance. Allows direct SMTP/email mailing.

---

## 🛠️ Installation & Setup

This application has been optimized to be extremely lightweight and requires no Google Service Account credentials.

### 1. Clone or Download the Project
Ensure you have all the source files in a single folder:
```bash
course-feedback-analysis/
├── main.py             # Main entry point & Streamlit layout
├── data_loader.py      # Core file-loading & public sheet utilities
├── scoring.py          # Numeric computations & scoring logic
├── sentiment.py        # Sentiment NLP & automated text generation
├── charts.py           # Plotly-based visual graphics
├── reports_gen.py      # PDF report construction & email engine
├── config.py           # App title, department names, & metric weights
└── requirements.txt    # Cleaned list of app dependencies
```

### 2. Install Dependencies
Install all required libraries using pip:
```bash
pip install -r requirements.txt
```

### 3. Run the Dashboard
Start the local development server:
```bash
streamlit run main.py
```

---

## 🔗 Connecting Google Sheets

Connecting to a Google Sheet is now easier than ever and requires **zero credentials**:

1. Open your target Google Sheet (e.g., a Google Form response sheet).
2. Click **Share** (top right) -> Set General Access to **"Anyone with the link can view"** (this makes the sheet public).
3. Paste **either** the full browser URL of the Google Sheet **or** just the unique Sheet ID into the sidebar inputs of the dashboard.
4. The dashboard will instantly fetch, format, and visualize the data in real-time.

---

## 📁 Repository Structure

- `main.py`: The dashboard script. Contains the layout, custom CSS definitions, theme configurations, and tab structures.
- `data_loader.py`: Handles data ingestion. Automatically parses columns to detect course names, Likert questions, and open-ended text.
- `scoring.py`: Converts Likert-scale words to numeric scores (1-5) and applies weighted averages to output a weighted score (out of 100).
- `sentiment.py`: Contains clean text routines, sentiment labeling, negative keyword analysis, and dynamic recommendations.
- `charts.py`: Generates the Plotly radar charts, leaderboards, sentiment donuts, heatmaps, and trend line charts.
- `reports_gen.py`: Employs ReportLab to assemble professional PDFs on-the-fly and smtplib for secure dispatch.
- `config.py`: Centralized configuration defining section keys, metric weights, score thresholds, and header/footer metadata.

---

## 🎨 Technology & Theme

- **Styling:** Custom premium dark mode injection utilizing Google Fonts (**Inter** & **Material Symbols Rounded**).
- **Core Engine:** Streamlit with Plotly Graph Objects for smooth interactions and responsive graphics.
- **Theme Presets:** Managed smoothly via `facade` theme engine for unified branding.
