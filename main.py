"""
QEC Course Feedback Intelligence System
========================================
Streamlit dashboard for analysing course feedback from CSV or Google Sheets.
Features: scoring, radar charts, heatmaps, trends, sentiment analysis,
           PDF report generation, and email delivery.
"""
import streamlit as st
import pandas as pd
import os, base64
from pathlib import Path
import streamlit as st
import facade

facade.theme.apply(
    preset="carbon-sage",
    font_sans="DM Sans",
    font_link="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap",
    radius="md",
)

# ── Logo setup ──────────────────────────────────────────────────────────
LOGO_PATH = os.path.join(os.path.dirname(__file__), "images", "cs_logo.png")

def get_logo_base64():
    """Return base64-encoded logo for embedding in HTML."""
    if os.path.exists(LOGO_PATH):
        with open(LOGO_PATH, "rb") as f:
            return base64.b64encode(f.read()).decode()
    return None

LOGO_B64 = get_logo_base64()

# ── Page config (must be first Streamlit call) ──────────────────────────
st.set_page_config(
    page_title="QEC Feedback Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS for premium dark theme ───────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200');

/* Fix Streamlit Material icon rendering */
.material-symbols-rounded,
[class*="material-symbols"] {
    font-family: 'Material Symbols Rounded' !important;
    font-style: normal;
    font-weight: normal;
    font-size: 24px;
    line-height: 1;
    letter-spacing: normal;
    text-transform: none;
    display: inline-block;
    white-space: nowrap;
    word-wrap: normal;
    direction: ltr;
    -webkit-font-smoothing: antialiased;
    -moz-osx-font-smoothing: grayscale;
    text-rendering: optimizeLegibility;
    font-feature-settings: 'liga';
}

html, body, .stApp { font-family: 'Inter', sans-serif; }

.main .block-container { padding-top: 1rem; max-width: 1200px; }

/* ── Animated gradient header banner ── */
.app-header {
    background: linear-gradient(135deg, #3f020a 0%, #500713 25%, #6a0412 50%, #880d1e 75%, #a82033 100%);
    background-size: 300% 300%;
    animation: gradientShift 8s ease infinite;
    border-radius: 16px;
    padding: 24px 32px;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 24px;
    box-shadow: 0 8px 32px rgba(136, 13, 30, 0.3);
    border: 1px solid rgba(255,255,255,0.1);
}
@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
.app-header img {
    width: 80px;
    height: 80px;
    border-radius: 50%;
    border: 3px solid rgba(255,255,255,0.3);
    box-shadow: 0 0 20px rgba(136, 13, 30, 0.5);
    object-fit: contain;
    background: white;
}
.app-header .header-text h1 {
    margin: 0;
    font-size: 1.6rem;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: -0.5px;
}
.app-header .header-text p {
    margin: 4px 0 0 0;
    font-size: 0.85rem;
    color: rgba(255,255,255,0.75);
    font-weight: 400;
}

/* ── Metric cards with glow ── */
div[data-testid="stMetric"] {
    background: linear-gradient(135deg, rgba(136, 13, 30, 0.12), rgba(217, 70, 239, 0.08));
    backdrop-filter: blur(10px);
    border: 1px solid rgba(136, 13, 30, 0.25);
    border-radius: 14px;
    padding: 18px 22px;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 4px 16px rgba(0,0,0,0.1);
}
div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 30px rgba(136, 13, 30, 0.3);
    border-color: rgba(136, 13, 30, 0.45);
}
div[data-testid="stMetric"] label {
    font-size: 0.78rem;
    opacity: 0.7;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}
div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    font-size: 1.8rem;
    font-weight: 700;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #180206 0%, #28050c 50%, #380a13 100%);
}
.sidebar-logo-container {
    text-align: center;
    padding: 16px 0 8px 0;
}
.sidebar-logo-container img {
    width: 100px;
    height: 100px;
    border-radius: 50%;
    border: 3px solid rgba(136, 13, 30, 0.45);
    box-shadow: 0 0 24px rgba(136, 13, 30, 0.35);
    object-fit: contain;
    background: white;
    transition: transform 0.3s;
}
.sidebar-logo-container img:hover { transform: scale(1.05); }
.sidebar-logo-container .uni-name {
    font-size: 0.8rem;
    color: rgba(255,255,255,0.6);
    margin-top: 8px;
    font-weight: 500;
}
.sidebar-logo-container .dept-name {
    font-size: 0.7rem;
    color: rgba(244, 63, 94, 0.7);
    margin-top: 2px;
}

/* ── Tabs ── */
button[data-baseweb="tab"] {
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    border-radius: 8px 8px 0 0 !important;
    transition: all 0.2s !important;
}
button[data-baseweb="tab"]:hover {
    background: rgba(136, 13, 30, 0.1) !important;
}

/* ── Expanders ── */
details {
    border: 1px solid rgba(136, 13, 30, 0.18) !important;
    border-radius: 12px !important;
    background: rgba(136, 13, 30, 0.04) !important;
    transition: all 0.2s !important;
}
details:hover {
    border-color: rgba(136, 13, 30, 0.35) !important;
}

/* ── Section headers ── */
.section-header {
    background: linear-gradient(90deg, rgba(136, 13, 30, 0.18), rgba(136, 13, 30, 0.02), transparent);
    padding: 10px 18px;
    border-left: 4px solid #880d1e;
    border-radius: 0 10px 10px 0;
    margin: 24px 0 12px 0;
    font-size: 1.05rem;
    font-weight: 600;
    letter-spacing: -0.2px;
}

/* ── Landing page hero ── */
.landing-hero {
    text-align: center;
    padding: 40px 20px 20px 20px;
}
.landing-hero img {
    width: 120px;
    height: 120px;
    border-radius: 50%;
    border: 4px solid rgba(136, 13, 30, 0.35);
    box-shadow: 0 0 40px rgba(136, 13, 30, 0.3);
    object-fit: contain;
    background: white;
    margin-bottom: 16px;
}
.landing-hero h1 {
    font-size: 2rem;
    font-weight: 800;
    background: linear-gradient(135deg, #f43f5e, #fda4af);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 4px;
}
.landing-hero p {
    color: rgba(255,255,255,0.55);
    font-size: 0.95rem;
}

/* ── Feature cards on landing ── */
.feature-card {
    background: linear-gradient(135deg, rgba(136, 13, 30, 0.08), rgba(217, 70, 239, 0.05));
    border: 1px solid rgba(136, 13, 30, 0.18);
    border-radius: 14px;
    padding: 24px;
    text-align: center;
    transition: all 0.3s;
    min-height: 160px;
}
.feature-card:hover {
    transform: translateY(-4px);
    border-color: rgba(136, 13, 30, 0.35);
    box-shadow: 0 8px 24px rgba(136, 13, 30, 0.2);
}
.feature-card .icon { font-size: 2.2rem; margin-bottom: 10px; }
.feature-card h3 { font-size: 1rem; font-weight: 700; margin: 0 0 6px 0; }
.feature-card p { font-size: 0.82rem; color: rgba(255,255,255,0.55); margin: 0; line-height: 1.4; }

/* ── Footer ── */
.app-footer {
    text-align: center;
    padding: 16px;
    opacity: 0.6;
    font-size: 0.78rem;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10px;
}
.app-footer img {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    object-fit: contain;
    background: white;
}

/* ── Download buttons ── */
.dl-btn {
    display: inline-block;
    padding: 10px 20px;
    background: linear-gradient(135deg, #6a0412, #880d1e);
    color: white !important;
    border-radius: 10px;
    text-decoration: none;
    margin: 4px 2px;
    font-size: 0.85rem;
    font-weight: 500;
    transition: all 0.2s;
    border: 1px solid rgba(255,255,255,0.1);
}
.dl-btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(136, 13, 30, 0.35);
}
</style>
""", unsafe_allow_html=True)


# ── Imports from project modules ────────────────────────────────────────
from config import APP_TITLE, UNIVERSITY, DEPARTMENT
from data_loader import load_csv, load_google_sheet, detect_course_columns, detect_open_ended_columns
from scoring import compute_scores, get_section_scores
from sentiment import add_sentiment_columns, get_sentiment_summary, get_complaints, sentiment_rag
from charts import radar_chart, score_bar_chart, sentiment_donut, section_heatmap, trend_line_chart
from reports_gen import generate_course_pdf, send_email_report


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# SIDEBAR – Logo + Data Source
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
if LOGO_B64:
    st.sidebar.markdown(f'''
    <div class="sidebar-logo-container">
        <img src="data:image/png;base64,{LOGO_B64}" alt="CS Logo">
        <div class="uni-name">{UNIVERSITY}</div>
        <div class="dept-name">{DEPARTMENT}</div>
    </div>
    ''', unsafe_allow_html=True)
else:
    st.sidebar.markdown(f"## 📊 Feedback Intelligence")
    st.sidebar.markdown(f"*{UNIVERSITY}*")
st.sidebar.divider()

source = st.sidebar.radio("📂 Data Source", ["📁 Upload CSV", "🔗 Google Sheet"], horizontal=True)

df = None
if source == "📁 Upload CSV":
    uploaded = st.sidebar.file_uploader("Upload feedback CSV", type=["csv"], label_visibility="collapsed")
    if uploaded:
        df = load_csv(uploaded)
    else:
        # Try default file
        default_csv = "feedback_sp26f16.csv"
        if os.path.exists(default_csv):
            st.sidebar.info(f"Using default: `{default_csv}`")
            df = pd.read_csv(default_csv)
else:
    sheet_id = st.sidebar.text_input("Google Sheet ID", placeholder="Paste Sheet ID here")
    if sheet_id:
        df = load_google_sheet(sheet_id)

# ── Guard: no data → show branded landing page ────────────────────────
if df is None:
    logo_html = f'<img src="data:image/png;base64,{LOGO_B64}" alt="Logo">' if LOGO_B64 else ''
    st.markdown(f'''
    <div class="landing-hero">
        {logo_html}
        <h1>QEC Feedback Intelligence</h1>
        <p>{UNIVERSITY} · {DEPARTMENT}</p>
    </div>
    ''', unsafe_allow_html=True)

    col_a, col_b, col_c, col_d = st.columns(4)
    with col_a:
        st.markdown('''
        <div class="feature-card">
            <div class="icon">📁</div>
            <h3>Upload CSV</h3>
            <p>Upload course feedback CSV files for instant analysis</p>
        </div>
        ''', unsafe_allow_html=True)
    with col_b:
        st.markdown('''
        <div class="feature-card">
            <div class="icon">🔗</div>
            <h3>Google Sheets</h3>
            <p>Connect directly to Google Form response sheets</p>
        </div>
        ''', unsafe_allow_html=True)
    with col_c:
        st.markdown('''
        <div class="feature-card">
            <div class="icon">📊</div>
            <h3>Analytics</h3>
            <p>Radar charts, heatmaps, trends & sentiment analysis</p>
        </div>
        ''', unsafe_allow_html=True)
    with col_d:
        st.markdown('''
        <div class="feature-card">
            <div class="icon">📧</div>
            <h3>Email Reports</h3>
            <p>Generate PDF reports and email to stakeholders</p>
        </div>
        ''', unsafe_allow_html=True)

    st.markdown("")
    st.info("👈 Upload a CSV or connect a Google Sheet from the sidebar to get started.")
    st.stop()

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# DATA PROCESSING
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
open_cols = detect_open_ended_columns(df)
df = add_sentiment_columns(df, open_cols)
scores = compute_scores(df)

if scores.empty:
    st.error("❌ Could not compute scores. Check that the CSV has course columns (course1, course3, …) and Likert questions.")
    st.stop()

# Sidebar course filter
st.sidebar.divider()
all_courses = scores["Course"].tolist()
selected_courses = st.sidebar.multiselect("🎓 Filter Courses", all_courses, default=all_courses)
scores_filtered = scores[scores["Course"].isin(selected_courses)]

if scores_filtered.empty:
    st.warning("No courses match the current filter.")
    st.stop()


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# HEADER with logo
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
logo_img = f'<img src="data:image/png;base64,{LOGO_B64}" alt="Logo">' if LOGO_B64 else ''
st.markdown(f'''
<div class="app-header">
    {logo_img}
    <div class="header-text">
        <h1>{APP_TITLE}</h1>
        <p>{UNIVERSITY} · {DEPARTMENT} · {len(scores)} courses · {int(scores["Responses"].sum())} total responses</p>
    </div>
</div>
''', unsafe_allow_html=True)

# ── KPI Row ─────────────────────────────────────────────────────────────
k1, k2, k3, k4 = st.columns(4)
k1.metric("📚 Courses", len(scores_filtered))
k2.metric("📝 Responses", int(scores_filtered["Responses"].sum()))
k3.metric("⭐ Avg Score", round(scores_filtered["Weighted Score"].mean(), 1))
excellent_count = (scores_filtered["Grade"] == "Excellent").sum()
k4.metric("🟢 Excellent", f"{excellent_count}/{len(scores_filtered)}")


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# TABS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
tab_overview, tab_course, tab_trends, tab_sentiment, tab_reports = st.tabs([
    "🏠 Overview", "🔍 Course Detail", "📈 Trends & Comparison",
    "🗣️ Sentiment Analysis", "📄 Reports & Email"
])


# ──────────────────────────────────────────────────────────────────────────
# TAB 1: OVERVIEW
# ──────────────────────────────────────────────────────────────────────────
with tab_overview:
    st.markdown('<div class="section-header">📊 Score Leaderboard</div>', unsafe_allow_html=True)
    st.plotly_chart(score_bar_chart(scores_filtered), use_container_width=True)

    st.markdown('<div class="section-header">🗺️ Section Heatmap</div>', unsafe_allow_html=True)
    hm = section_heatmap(scores_filtered)
    if hm:
        st.plotly_chart(hm, use_container_width=True)

    st.markdown('<div class="section-header">📋 Full Score Table</div>', unsafe_allow_html=True)
    display_cols = ["Course", "Responses", "Weighted Score", "Grade", "RAG"]
    st.dataframe(
        scores_filtered[display_cols].style.map(
            lambda v: "background-color: #065f46; color: #6ee7b7" if v == "Excellent"
            else "background-color: #78350f; color: #fbbf24" if v == "Good"
            else "background-color: #7f1d1d; color: #fca5a5" if v == "Needs Attention"
            else "",
            subset=["Grade"]
        ),
        use_container_width=True, hide_index=True,
    )


# ──────────────────────────────────────────────────────────────────────────
# TAB 2: COURSE DETAIL
# ──────────────────────────────────────────────────────────────────────────
with tab_course:
    course_name = st.selectbox("Select a course", scores_filtered["Course"], key="course_select")
    row = scores_filtered[scores_filtered["Course"] == course_name].iloc[0]

    # Metrics
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Weighted Score", row["Weighted Score"])
    m2.metric("Grade", row["Grade"])
    m3.metric("RAG Status", row["RAG"])
    m4.metric("Responses", row.get("Responses", "N/A"))

    # Radar
    st.markdown('<div class="section-header">🕸️ Performance Radar</div>', unsafe_allow_html=True)
    st.plotly_chart(radar_chart(row), use_container_width=True)

    # Section breakdown
    st.markdown('<div class="section-header">📊 Section Breakdown</div>', unsafe_allow_html=True)
    sec_scores = get_section_scores(row)
    if sec_scores:
        sec_df = pd.DataFrame({"Section": sec_scores.keys(), "Score": sec_scores.values()})
        sec_df["Bar"] = sec_df["Score"].apply(lambda x: "█" * int(x * 4))
        sec_df["Rating"] = sec_df["Score"].apply(
            lambda x: "🟢 Strong" if x >= 4 else "🟠 Moderate" if x >= 3 else "🔴 Weak"
        )
        st.dataframe(sec_df, use_container_width=True, hide_index=True)

    # Open-ended responses
    if open_cols:
        st.markdown('<div class="section-header">💬 Student Comments</div>', unsafe_allow_html=True)
        course_col_list = detect_course_columns(df)
        mask = df[course_col_list].isin([course_name]).any(axis=1)
        cdf = df[mask]
        for q in open_cols:
            if q in cdf.columns:
                responses = cdf[q].dropna()
                responses = responses[responses.astype(str).str.strip() != ""]
                if not responses.empty:
                    with st.expander(f"📝 {q[:80]}… ({len(responses)} responses)", expanded=False):
                        for i, r in enumerate(responses, 1):
                            st.markdown(f"**{i}.** {r}")


# ──────────────────────────────────────────────────────────────────────────
# TAB 3: TRENDS & COMPARISON
# ──────────────────────────────────────────────────────────────────────────
with tab_trends:
    st.markdown('<div class="section-header">📈 Section Score Trends Across Courses</div>', unsafe_allow_html=True)
    st.plotly_chart(trend_line_chart(scores_filtered), use_container_width=True)

    st.markdown('<div class="section-header">🏆 Course Rankings</div>', unsafe_allow_html=True)
    ranked = scores_filtered.sort_values("Weighted Score", ascending=False).reset_index(drop=True)
    ranked.index = ranked.index + 1
    ranked.index.name = "Rank"
    st.dataframe(ranked[["Course", "Weighted Score", "Grade", "RAG", "Responses"]], use_container_width=True)

    # Top / Bottom
    c_left, c_right = st.columns(2)
    with c_left:
        st.markdown("#### 🥇 Top Performer")
        top = scores_filtered.loc[scores_filtered["Weighted Score"].idxmax()]
        st.success(f"**{top['Course']}** — Score: {top['Weighted Score']} ({top['Grade']})")
    with c_right:
        st.markdown("#### ⚠️ Needs Attention")
        bot = scores_filtered.loc[scores_filtered["Weighted Score"].idxmin()]
        color_fn = st.error if bot["Grade"] == "Needs Attention" else st.warning
        color_fn(f"**{bot['Course']}** — Score: {bot['Weighted Score']} ({bot['Grade']})")


# ──────────────────────────────────────────────────────────────────────────
# TAB 4: SENTIMENT ANALYSIS
# ──────────────────────────────────────────────────────────────────────────
with tab_sentiment:
    sent_course = st.selectbox("Select course for sentiment", scores_filtered["Course"], key="sent_course")
    course_col_list = detect_course_columns(df)
    mask = df[course_col_list].isin([sent_course]).any(axis=1)
    cdf = df[mask]

    if cdf.empty or not open_cols:
        st.info("No open-ended responses for this course.")
    else:
        summary = get_sentiment_summary(cdf, open_cols)
        total_s = sum(summary.values())

        s1, s2, s3 = st.columns(3)
        s1.metric("😊 Positive", summary["Positive"])
        s2.metric("😐 Neutral", summary["Neutral"])
        s3.metric("😠 Negative", summary["Negative"])

        ch1, ch2 = st.columns(2)
        with ch1:
            st.markdown('<div class="section-header">🍩 Sentiment Distribution</div>', unsafe_allow_html=True)
            st.plotly_chart(sentiment_donut(summary), use_container_width=True)
        with ch2:
            st.markdown('<div class="section-header">📊 Per-Question Breakdown</div>', unsafe_allow_html=True)
            for q in open_cols:
                col = q + "_Sentiment"
                if col in cdf.columns:
                    counts = cdf[col].value_counts()
                    if not counts.empty:
                        st.caption(q[:60] + "…")
                        chart_df = pd.DataFrame({"Sentiment": counts.index, "Count": counts.values})
                        chart_df = chart_df.set_index("Sentiment")
                        st.bar_chart(chart_df, height=120)

        # Complaints
        st.markdown('<div class="section-header">🚨 Key Complaint Keywords</div>', unsafe_allow_html=True)
        complaints, words = get_complaints(cdf, open_cols)
        if complaints:
            st.dataframe(
                pd.DataFrame(complaints, columns=["Keyword", "Frequency"]),
                use_container_width=True, hide_index=True,
            )
        else:
            st.success("✅ No dominant complaints detected.")

        # Word cloud
        if words:
            try:
                from wordcloud import WordCloud
                wc = WordCloud(width=800, height=300, background_color="black",
                               colormap="Reds", max_words=60).generate(" ".join(words))
                st.image(wc.to_array(), caption="Negative Feedback Word Cloud", use_container_width=True)
            except ImportError:
                st.info("Install `wordcloud` for word cloud visualization.")

        # Auto narrative
        st.markdown('<div class="section-header">📜 Auto-Generated Narrative</div>', unsafe_allow_html=True)
        neg_pct = round(summary["Negative"] / total_s * 100, 1) if total_s else 0
        verdict = "predominantly positive" if summary["Positive"] > summary["Negative"] else \
                  "predominantly negative" if summary["Negative"] > summary["Positive"] else "mixed"
        top_issues = ", ".join([w for w, _ in complaints[:5]]) or "no recurring issues"
        rag = sentiment_rag(neg_pct)

        st.info(f"""
**Course:** {sent_course} · **Sentiment RAG:** {rag}

Student feedback is **{verdict}** overall ({neg_pct}% negative).
Key concern areas: **{top_issues}**.

*Recommendation:* Review highlighted areas and adopt corrective measures
to enhance the learning experience.
""")


# ──────────────────────────────────────────────────────────────────────────
# TAB 5: REPORTS & EMAIL
# ──────────────────────────────────────────────────────────────────────────
with tab_reports:
    st.markdown('<div class="section-header">📄 Generate & Download PDF Reports</div>', unsafe_allow_html=True)

    gen_col1, gen_col2 = st.columns([2, 1])
    with gen_col1:
        report_course = st.selectbox("Select course for report", scores_filtered["Course"], key="rpt_course")
    with gen_col2:
        gen_all = st.checkbox("Generate for all courses")

    if st.button("🔨 Generate Report(s)", type="primary", use_container_width=True):
        with st.spinner("Generating PDF(s)…"):
            if gen_all:
                for _, r in scores_filtered.iterrows():
                    generate_course_pdf(r)
                st.success(f"✅ Generated {len(scores_filtered)} reports in `reports/` folder.")
            else:
                r = scores_filtered[scores_filtered["Course"] == report_course].iloc[0]
                path = generate_course_pdf(r)
                st.success(f"✅ Report generated: `{path}`")

    # Download section
    st.divider()
    st.markdown("#### ⬇️ Download Reports")
    if os.path.exists("reports"):
        pdfs = [f for f in os.listdir("reports") if f.endswith(".pdf")]
        if pdfs:
            for pdf_file in sorted(pdfs):
                pdf_path = os.path.join("reports", pdf_file)
                with open(pdf_path, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode()
                st.markdown(
                    f'<a href="data:application/pdf;base64,{b64}" download="{pdf_file}" '
                    f'class="dl-btn">📥 {pdf_file}</a>',
                    unsafe_allow_html=True,
                )
        else:
            st.info("No PDFs generated yet. Click the button above.")
    else:
        st.info("No reports directory found. Generate a report first.")

    # Email section
    st.divider()
    st.markdown('<div class="section-header">📧 Email Report</div>', unsafe_allow_html=True)

    with st.expander("⚙️ SMTP Settings", expanded=False):
        smtp_server = st.text_input("SMTP Server", value="smtp.gmail.com", key="smtp_srv")
        smtp_port = st.number_input("SMTP Port", value=587, key="smtp_port")
        sender_email = st.text_input("Sender Email", key="sender_email")
        sender_password = st.text_input("App Password", type="password", key="sender_pwd")

    email_course = st.selectbox("Course to email", scores_filtered["Course"], key="email_course")
    recipient = st.text_input("📧 Recipient email address", key="recipient_email")

    if st.button("📨 Send Email Report", use_container_width=True):
        if not recipient:
            st.warning("Please enter a recipient email address.")
        elif not sender_email or not sender_password:
            st.warning("Please configure SMTP settings above.")
        else:
            safe_name = str(email_course).replace("/", "_").replace("\\", "_").replace(" ", "_")
            pdf_path = f"reports/{safe_name}_Report.pdf"
            if not os.path.exists(pdf_path):
                # Generate it first
                r = scores_filtered[scores_filtered["Course"] == email_course].iloc[0]
                pdf_path = generate_course_pdf(r)

            try:
                with st.spinner("Sending email…"):
                    send_email_report(
                        recipient, email_course, pdf_path,
                        smtp_server, smtp_port, sender_email, sender_password
                    )
                st.success(f"✅ Email sent to {recipient}!")
            except Exception as e:
                st.error(f"❌ Failed: {e}")


# ── Footer ──────────────────────────────────────────────────────────────
st.divider()
footer_logo = f'<img src="data:image/png;base64,{LOGO_B64}" alt="">' if LOGO_B64 else ''
st.markdown(f'''
<div class="app-footer">
    {footer_logo}
    <span>© 2026 {UNIVERSITY} · QEC Feedback Intelligence System · Built with Streamlit</span>
</div>
''', unsafe_allow_html=True)
