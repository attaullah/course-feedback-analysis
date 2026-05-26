"""Chart generation utilities for the dashboard."""
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from config import WEIGHTS


def radar_chart(row):
    """Create a radar/spider chart for section scores."""
    labels, values = [], []
    for s in WEIGHTS:
        if row.get(s) is not None and not pd.isna(row.get(s, None)):
            labels.append(s)
            values.append(row[s])

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values + values[:1],
        theta=labels + labels[:1],
        fill="toself",
        fillcolor="rgba(99, 102, 241, 0.2)",
        line=dict(color="#6366f1", width=2),
        marker=dict(size=6, color="#6366f1"),
    ))
    fig.update_layout(
        polar=dict(
            radialaxis=dict(range=[0, 5], showticklabels=True, ticks="outside",
                            gridcolor="rgba(255,255,255,0.1)"),
            angularaxis=dict(gridcolor="rgba(255,255,255,0.1)"),
            bgcolor="rgba(0,0,0,0)",
        ),
        showlegend=False,
        margin=dict(l=60, r=60, t=40, b=40),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=400,
    )
    return fig


def score_bar_chart(scores_df):
    """Horizontal bar chart comparing weighted scores across courses."""
    df = scores_df.sort_values("Weighted Score", ascending=True).copy()
    colors = df["Weighted Score"].apply(
        lambda x: "#10b981" if x >= 80 else "#f59e0b" if x >= 65 else "#ef4444"
    ).tolist()
    fig = go.Figure(go.Bar(
        x=df["Weighted Score"], y=df["Course"],
        orientation="h", marker_color=colors,
        text=df["Weighted Score"].round(1), textposition="outside",
    ))
    fig.update_layout(
        xaxis=dict(range=[0, 105], title="Weighted Score"),
        yaxis=dict(title=""),
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=max(250, len(df) * 45),
    )
    return fig


def sentiment_donut(summary):
    """Donut chart for sentiment distribution."""
    labels = list(summary.keys())
    values = list(summary.values())
    colors = ["#10b981", "#ef4444", "#6b7280"]
    fig = go.Figure(go.Pie(
        labels=labels, values=values,
        hole=0.55, marker=dict(colors=colors),
        textinfo="label+percent", textfont=dict(size=13),
    ))
    fig.update_layout(
        showlegend=False,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=300,
    )
    return fig


def section_heatmap(scores_df):
    """Heatmap of section scores across all courses."""
    sections = [s for s in WEIGHTS if s in scores_df.columns]
    if not sections:
        return None
    data = scores_df[sections].values
    fig = go.Figure(go.Heatmap(
        z=data, x=sections, y=scores_df["Course"],
        colorscale="RdYlGn", zmin=1, zmax=5,
        text=data.round(2), texttemplate="%{text}",
        textfont=dict(size=11),
    ))
    fig.update_layout(
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=max(250, len(scores_df) * 40),
    )
    return fig


def trend_line_chart(scores_df):
    """Line chart showing scores across courses for trend view."""
    sections = [s for s in WEIGHTS if s in scores_df.columns]
    fig = go.Figure()
    colors = px.colors.qualitative.Set2
    for i, sec in enumerate(sections):
        fig.add_trace(go.Scatter(
            x=scores_df["Course"], y=scores_df[sec],
            mode="lines+markers", name=sec,
            line=dict(color=colors[i % len(colors)], width=2),
            marker=dict(size=7),
        ))
    fig.update_layout(
        yaxis=dict(range=[0, 5.5], title="Score (1-5)"),
        xaxis=dict(title="Course"),
        legend=dict(orientation="h", y=-0.2),
        margin=dict(l=10, r=10, t=10, b=60),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=400,
    )
    return fig
