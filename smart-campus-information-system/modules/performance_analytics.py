# ============================================================
#   Lab 8 — Student Performance Analytics
#   Concept: NumPy, Pandas, Matplotlib
# ============================================================

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')   # non-interactive backend for Flask
import matplotlib.pyplot as plt
import io, base64, os


def analyze_performance(students):
    """
    Analyze student performance using NumPy and Pandas.
    Returns stats dict.
    """
    if not students:
        return None, "No student data available."

    df = pd.DataFrame(students)[["name", "math", "science", "english"]].copy()
    df[["math","science","english"]] = df[["math","science","english"]].astype(float)

    # Pandas statistical summary
    desc = df[["math","science","english"]].describe().round(2).to_dict()

    # NumPy analysis
    scores = df[["math","science","english"]].to_numpy()
    mean_scores   = np.mean(scores,   axis=0).round(2).tolist()
    median_scores = np.median(scores, axis=0).round(2).tolist()
    std_scores    = np.std(scores,    axis=0).round(2).tolist()

    # Top performers per subject
    top_math    = df.loc[df["math"].idxmax(),    "name"]
    top_science = df.loc[df["science"].idxmax(), "name"]
    top_english = df.loc[df["english"].idxmax(), "name"]

    # Per-student averages
    df["average"] = ((df["math"] + df["science"] + df["english"]) / 3).round(2)

    return {
        "subjects":      ["Math", "Science", "English"],
        "mean":          mean_scores,
        "median":        median_scores,
        "std":           std_scores,
        "top_math":      top_math,
        "top_science":   top_science,
        "top_english":   top_english,
        "students":      df.to_dict(orient="records"),
        "describe":      desc,
    }, "Analysis complete."


def generate_charts(students):
    """Generate Matplotlib charts and return as base64 PNG strings."""
    if not students:
        return None

    df = pd.DataFrame(students)[["name","math","science","english"]].copy()
    df[["math","science","english"]] = df[["math","science","english"]].astype(float)
    names = [n.split()[0] for n in df["name"]]

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    fig.patch.set_facecolor('#0a1628')

    subjects   = ["Math", "Science", "English"]
    means      = [df["math"].mean(), df["science"].mean(), df["english"].mean()]
    colors_avg = ["#00d4ff", "#00ff88", "#ff6b35"]

    # Chart 1 — Average per subject
    axes[0].set_facecolor('#0f1e35')
    bars = axes[0].bar(subjects, means, color=colors_avg, width=0.5, edgecolor='none', linewidth=0)
    axes[0].set_title("Average Score per Subject", color="white", fontsize=13, pad=12)
    axes[0].set_ylim(0, 110)
    axes[0].tick_params(colors='#7a9cc0')
    axes[0].set_ylabel("Score", color="#7a9cc0")
    axes[0].spines[:].set_color('#1a3a5c')
    axes[0].set_facecolor('#0f1e35')
    for bar, val in zip(bars, means):
        axes[0].text(bar.get_x() + bar.get_width()/2, val + 1.5,
                     f'{val:.1f}', ha='center', color='white', fontsize=10, fontweight='bold')

    # Chart 2 — Student-wise
    x = np.arange(len(names))
    w = 0.25
    axes[1].set_facecolor('#0f1e35')
    axes[1].bar(x - w, df["math"],    w, label="Math",    color="#00d4ff", edgecolor='none')
    axes[1].bar(x,     df["science"], w, label="Science", color="#00ff88", edgecolor='none')
    axes[1].bar(x + w, df["english"], w, label="English", color="#ff6b35", edgecolor='none')
    axes[1].set_title("Student-wise Performance", color="white", fontsize=13, pad=12)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(names, color="#7a9cc0", fontsize=9)
    axes[1].set_ylim(0, 120)
    axes[1].tick_params(colors='#7a9cc0')
    axes[1].set_ylabel("Score", color="#7a9cc0")
    axes[1].spines[:].set_color('#1a3a5c')
    axes[1].legend(facecolor='#0a1628', labelcolor='white', fontsize=9)

    plt.tight_layout(pad=2)

    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=130, facecolor='#0a1628')
    buf.seek(0)
    chart_b64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    return chart_b64