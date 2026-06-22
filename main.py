"""
main.py  —  Rich Short Text Conversation: Data Analysis Pipeline
----------------------------------------------------------------
Run:  python main.py

Outputs:
  • Console summary report
  • 8 charts in outputs/charts/
  • outputs/summary_stats.csv
"""

import os, sys
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from data_loader   import load_all
from sample_data   import get_sample_df
from text_analysis import (
    keyword_frequency, top_keywords_by_category,
    description_stats, keyword_word_count_distribution,
    all_description_tokens, response_diversity_score,
)
from visualizer import generate_all

SQL_PATH   = os.path.join(os.path.dirname(__file__), "data",
                          "rich_short_text_conversation.sql")
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")


def section(title):
    print(f"\n{'='*58}\n  {title}\n{'='*58}")


def main():
    print("\n🔍  Rich Short Text Conversation — Data Analysis")
    print("="*58)

    # ── 1. Load & Merge Data ─────────────────────────────────
    section("1. Loading Data")
    real_df, queries_df = load_all(SQL_PATH)
    sample_df = get_sample_df()
    df = pd.concat([real_df, sample_df], ignore_index=True)

    real_n   = len(real_df)
    sample_n = len(sample_df)
    print(f"  SQL export entries  : {real_n}  (Sports, Education, Job Search)")
    print(f"  Sample entries      : {sample_n}  (Cinemas, Fashion, Political, Health Care)")
    print(f"  Total dataset size  : {len(df)}")
    print(f"  Categories          : {df['category'].nunique()}")
    print(f"  User queries loaded : {len(queries_df)}")

    # ── 2. Category Summary ──────────────────────────────────
    section("2. Category Distribution")
    cat_counts = df["category"].value_counts()
    for cat, count in cat_counts.items():
        src = "[SQL]" if cat in real_df["category"].unique() else "[sample]"
        print(f"  {cat:<20} {count:>4} entries  ({count/len(df)*100:.1f}%)  {src}")

    # ── 3. Text Statistics ───────────────────────────────────
    section("3. Response Length Stats (words per response)")
    stats_df = description_stats(df)
    print(stats_df.to_string(index=False))

    # ── 4. Top Keywords ──────────────────────────────────────
    section("4. Top 20 Keyword Tokens (All Categories)")
    freq_df = keyword_frequency(df, top_n=20)
    print(freq_df.to_string(index=False))

    # ── 5. Keywords per Category ─────────────────────────────
    section("5. Top 5 Keywords per Category")
    top_kw_df = top_keywords_by_category(df, top_n=5)
    for cat in top_kw_df["category"].unique():
        tokens = ", ".join(top_kw_df[top_kw_df["category"] == cat]["token"].tolist())
        print(f"  {cat:<20} → {tokens}")

    # ── 6. Vocabulary Diversity ──────────────────────────────
    section("6. Response Vocabulary Diversity Score")
    diversity_df = response_diversity_score(df)
    print(diversity_df.to_string(index=False))

    # ── 7. Keyword Phrase Length ─────────────────────────────
    section("7. Keyword Phrase Length Distribution")
    dist_df = keyword_word_count_distribution(df)
    print(dist_df.to_string(index=False))

    # ── 8. Key Insights ──────────────────────────────────────
    section("8. Key Analytical Insights")
    top_cat     = cat_counts.idxmax()
    longest_cat = stats_df.loc[stats_df["avg_words"].idxmax(), "category"]
    most_diverse= diversity_df.iloc[0]["category"]
    print(f"  • Largest category        : {top_cat} ({cat_counts[top_cat]} entries)")
    print(f"  • Most verbose responses  : {longest_cat} "
          f"({stats_df.loc[stats_df['category']==longest_cat,'avg_words'].values[0]:.0f} avg words)")
    print(f"  • Richest vocabulary      : {most_diverse} "
          f"(diversity ratio: {diversity_df.iloc[0]['diversity_ratio']:.3f})")
    print(f"  • Avg keyword length      : {df['keyword_word_count'].mean():.1f} words/phrase")
    print(f"  • Avg response length     : {df['description_word_count'].mean():.0f} words")
    print(f"  • Single-word keywords    : "
          f"{(df['keyword_word_count']==1).sum()} entries "
          f"({(df['keyword_word_count']==1).mean()*100:.0f}%)")

    # ── 9. Save CSV ──────────────────────────────────────────
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    stats_df.to_csv(os.path.join(OUTPUT_DIR, "summary_stats.csv"), index=False)
    df.to_csv(os.path.join(OUTPUT_DIR, "full_dataset.csv"), index=False)
    print(f"\n  CSVs saved to outputs/")

    # ── 10. Charts ───────────────────────────────────────────
    desc_tokens = all_description_tokens(df)
    generate_all(
        df=df, stats_df=stats_df, freq_df=freq_df,
        top_kw_df=top_kw_df, diversity_df=diversity_df,
        dist_df=dist_df, desc_tokens=desc_tokens,
    )
    print("✅  Analysis complete!\n")


if __name__ == "__main__":
    main()
