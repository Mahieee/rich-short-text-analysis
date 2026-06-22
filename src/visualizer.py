"""
visualizer.py
-------------
Generates and saves all analysis charts.
Output directory: outputs/charts/
"""

import os
import warnings

import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import pandas as pd
import seaborn as sns

warnings.filterwarnings("ignore")

# ── Palette ──────────────────────────────────────────────────────────────────
CATEGORY_COLORS = [
    "#2E5E8E", "#5B8DB8", "#8FBBD9", "#C75B5B",
    "#E08A5C", "#6BAF6B", "#9B7EBD",
]
sns.set_theme(style="whitegrid", font_scale=1.05)
CHART_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs", "charts")


def _save(fig: plt.Figure, filename: str):
    os.makedirs(CHART_DIR, exist_ok=True)
    path = os.path.join(CHART_DIR, filename)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"  Saved → {path}")


# ── Chart 1: Entries per category (bar) ──────────────────────────────────────
def plot_category_distribution(df: pd.DataFrame):
    counts = df["category"].value_counts().reset_index()
    counts.columns = ["category", "count"]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(counts["category"], counts["count"],
                   color=CATEGORY_COLORS[:len(counts)])
    ax.bar_label(bars, padding=4, fontsize=10)
    ax.set_xlabel("Number of Semantic Entries")
    ax.set_title("Semantic Model Entries by Category", fontweight="bold", pad=12)
    ax.invert_yaxis()
    ax.xaxis.set_major_locator(ticker.MaxNLocator(integer=True))
    sns.despine(left=True, bottom=True)
    _save(fig, "01_category_distribution.png")


# ── Chart 2: Category pie chart ───────────────────────────────────────────────
def plot_category_pie(df: pd.DataFrame):
    counts = df["category"].value_counts()

    fig, ax = plt.subplots(figsize=(7, 7))
    wedges, texts, autotexts = ax.pie(
        counts.values,
        labels=counts.index,
        autopct="%1.1f%%",
        colors=CATEGORY_COLORS[:len(counts)],
        startangle=140,
        pctdistance=0.82,
    )
    for at in autotexts:
        at.set_fontsize(9)
    ax.set_title("Category Share of Semantic Knowledge Base",
                 fontweight="bold", pad=16)
    _save(fig, "02_category_pie.png")


# ── Chart 3: Avg description length by category ───────────────────────────────
def plot_avg_description_length(stats_df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(
        stats_df["category"], stats_df["avg_words"],
        color=CATEGORY_COLORS[:len(stats_df)],
    )
    ax.bar_label(bars, fmt="%.0f words", padding=4, fontsize=9)
    ax.set_xlabel("Average Words in Response")
    ax.set_title("Average Response Length per Category", fontweight="bold", pad=12)
    ax.invert_yaxis()
    sns.despine(left=True, bottom=True)
    _save(fig, "03_avg_description_length.png")


# ── Chart 4: Top 20 keywords across all categories ───────────────────────────
def plot_top_keywords(freq_df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=freq_df, x="count", y="token",
                palette="Blues_r", ax=ax)
    ax.set_xlabel("Frequency")
    ax.set_ylabel("Keyword Token")
    ax.set_title("Top 20 Most Frequent Keyword Tokens (All Categories)",
                 fontweight="bold", pad=12)
    sns.despine(left=True, bottom=True)
    _save(fig, "04_top_keywords.png")


# ── Chart 5: Top keywords per category (heatmap) ─────────────────────────────
def plot_keyword_heatmap(top_kw_df: pd.DataFrame):
    pivot = top_kw_df.pivot_table(index="token", columns="category",
                                   values="count", fill_value=0)
    # Keep tokens that appear in at least 2 categories or have count > 2
    pivot = pivot[(pivot > 0).sum(axis=1) >= 1]
    pivot = pivot.loc[pivot.sum(axis=1).nlargest(25).index]

    fig, ax = plt.subplots(figsize=(12, 8))
    sns.heatmap(pivot, cmap="YlOrRd", linewidths=0.4, ax=ax,
                cbar_kws={"label": "Frequency"})
    ax.set_title("Keyword Token Frequency Heatmap by Category",
                 fontweight="bold", pad=12)
    ax.set_xlabel("")
    ax.set_ylabel("")
    plt.xticks(rotation=30, ha="right")
    plt.yticks(rotation=0)
    _save(fig, "05_keyword_heatmap.png")


# ── Chart 6: Response diversity score ────────────────────────────────────────
def plot_diversity_score(diversity_df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(
        diversity_df["category"], diversity_df["diversity_ratio"],
        color=CATEGORY_COLORS[:len(diversity_df)],
    )
    ax.bar_label(bars, fmt="%.3f", padding=4, fontsize=9)
    ax.set_xlabel("Unique Token Ratio  (higher = more diverse vocabulary)")
    ax.set_title("Response Vocabulary Diversity by Category",
                 fontweight="bold", pad=12)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    sns.despine(left=True, bottom=True)
    _save(fig, "06_diversity_score.png")


# ── Chart 7: Keyword phrase length distribution ───────────────────────────────
def plot_keyword_length_dist(dist_df: pd.DataFrame):
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(dist_df["words_in_keyword"].astype(str),
           dist_df["frequency"],
           color="#2E5E8E")
    ax.set_xlabel("Words in Keyword Phrase")
    ax.set_ylabel("Number of Entries")
    ax.set_title("Distribution of Keyword Phrase Length",
                 fontweight="bold", pad=12)
    sns.despine()
    _save(fig, "07_keyword_length_distribution.png")


# ── Chart 8: Word cloud from all descriptions ─────────────────────────────────
def plot_wordcloud(tokens: list[str]):
    try:
        from wordcloud import WordCloud
        text = " ".join(tokens)
        wc = WordCloud(
            width=900, height=500,
            background_color="white",
            colormap="Blues",
            max_words=100,
        ).generate(text)

        fig, ax = plt.subplots(figsize=(12, 6))
        ax.imshow(wc, interpolation="bilinear")
        ax.axis("off")
        ax.set_title("Word Cloud — Most Common Terms Across All Responses",
                     fontweight="bold", pad=12)
        _save(fig, "08_wordcloud.png")
    except ImportError:
        print("  Skipping word cloud (wordcloud not installed)")


def generate_all(df: pd.DataFrame, stats_df, freq_df, top_kw_df,
                 diversity_df, dist_df, desc_tokens):
    print("\n📊 Generating charts...")
    plot_category_distribution(df)
    plot_category_pie(df)
    plot_avg_description_length(stats_df)
    plot_top_keywords(freq_df)
    plot_keyword_heatmap(top_kw_df)
    plot_diversity_score(diversity_df)
    plot_keyword_length_dist(dist_df)
    plot_wordcloud(desc_tokens)
    print("  All charts saved to outputs/charts/\n")
