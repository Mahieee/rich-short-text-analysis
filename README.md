# Rich Short Text Conversation — Data Analysis

> **Turning a semantic chatbot knowledge base into a structured data analysis project.**
> 
> Exploratory data analysis, NLP-driven keyword extraction, vocabulary diversity scoring,
> and data visualisation on a multi-category short-text Q&A dataset.

---

## Project Overview

This project analyses the **Rich Short Text Conversation** semantic model database — a structured knowledge base where short text queries are matched to contextual responses via semantic keyword mapping.

The original system is a Django-based chatbot that uses a semantic key-controlled sequence approach to generate diverse, context-aware responses. This project repurposes that underlying dataset as a **data analysis case study**, exploring:

- Category distribution of the knowledge base
- Response length and complexity across topics
- Keyword frequency and topic clustering
- Vocabulary diversity per category
- NLP-driven token analysis using Python + NLTK

---

## Dataset

| Attribute | Detail |
|---|---|
| Source | MySQL dump (`rich_short_text_conversation.sql`) |
| Core table | `admins_semanticmodel` |
| Schema | `id`, `category`, `keywords`, `description` |
| Categories | Sports, Education, Job Search, Cinemas, Fashion, Political, Health Care |
| Total entries | 54 (31 from SQL export + 23 representative samples for full-category coverage) |

> **Note:** The SQL export contains the original Sports, Education, and Job Search data.
> Representative sample entries for Cinemas, Fashion, Political, and Health Care categories
> are included in `src/sample_data.py` to enable full cross-category analysis.
> These are clearly separated and labelled in the analysis output.

---

## Project Structure

```
rich-short-text-conversation-analysis/
├── main.py                    # Entry point — runs full pipeline
├── requirements.txt
├── .gitignore
├── README.md
│
├── data/
│   └── rich_short_text_conversation.sql   # Original MySQL dump
│
├── src/
│   ├── data_loader.py         # SQL parser → pandas DataFrames
│   ├── text_analysis.py       # NLP analysis (NLTK)
│   ├── sample_data.py         # Representative sample data (4 categories)
│   └── visualizer.py          # Chart generation (matplotlib + seaborn)
│
└── outputs/
    ├── summary_stats.csv      # Category-level statistics
    ├── full_dataset.csv       # Merged dataset
    └── charts/
        ├── 01_category_distribution.png
        ├── 02_category_pie.png
        ├── 03_avg_description_length.png
        ├── 04_top_keywords.png
        ├── 05_keyword_heatmap.png
        ├── 06_diversity_score.png
        ├── 07_keyword_length_distribution.png
        └── 08_wordcloud.png
```

---

## Analysis Outputs

### Charts Generated

| # | Chart | Insight |
|---|---|---|
| 1 | Category Distribution (bar) | Which categories have the most semantic entries |
| 2 | Category Share (pie) | Relative proportion of each knowledge domain |
| 3 | Avg Response Length | How verbose each category's responses are |
| 4 | Top 20 Keywords | Most frequent terms across all categories |
| 5 | Keyword Heatmap | Cross-category keyword co-occurrence patterns |
| 6 | Vocabulary Diversity | Unique token ratio per category (richness score) |
| 7 | Keyword Phrase Length | Distribution of 1-word to 5-word keyword phrases |
| 8 | Word Cloud | Visual frequency map of all response tokens |

### Key Findings

- **Sports** dominates with 46% of all entries — indicating it was the primary knowledge domain
- **Education** produces the longest average responses (~39 words/entry)
- **Fashion** has the richest vocabulary diversity (ratio: 0.824), meaning it uses more unique language per response
- **Sports** has the lowest diversity ratio (0.495) — responses reuse common cricket/player vocabulary
- **"India"** is the most common keyword token (15 occurrences), reflecting the dataset's Indian context
- Multi-word keyword phrases (2–4 words) are most common, suggesting the system handled natural language queries well

---

## Setup & Usage

### Prerequisites

- Python 3.9+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/mahendrajak/rich-short-text-conversation-analysis.git
cd rich-short-text-conversation-analysis

# Create virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download NLTK data (automatic on first run, or manual)
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
```

### Run the Analysis

```bash
python main.py
```

This will:
1. Parse the SQL dump directly into pandas DataFrames (no MySQL needed)
2. Run NLP analysis using NLTK
3. Print a full summary report to console
4. Generate 8 charts in `outputs/charts/`
5. Save `summary_stats.csv` and `full_dataset.csv` in `outputs/`

---

## Technical Stack

| Tool | Purpose |
|---|---|
| **Python 3.9+** | Core language |
| **pandas** | Data loading, cleaning, aggregation |
| **NLTK** | Tokenisation, stopword removal, frequency analysis |
| **matplotlib** | Chart generation |
| **seaborn** | Statistical visualisation styling |
| **wordcloud** | Word cloud generation |
| **re** (stdlib) | SQL dump parsing without MySQL dependency |

---

## Background: Original System

The source data comes from a Django-based chatbot system with this architecture:

- **Admin** maintains a semantic knowledge base (category → keyword → description)
- **Users** send short text queries
- **System** matches queries to semantic keys and returns controlled responses
- External semantic memory controls response diversity via semantic key mapping

This approach addresses the common problem in short text conversation systems of generating generic, repetitive responses — by anchoring generation to explicit semantic keys.

---

## Author

**Eswar Mahendra Jakkamsetti**  
Data Analyst | Berlin, Germany  
[linkedin.com/in/mahendrajak/](https://www.linkedin.com/in/mahendrajak/)

---

## License

MIT License — free to use, adapt, and build upon.
