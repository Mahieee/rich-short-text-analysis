"""
data_loader.py
--------------
Parses the MySQL SQL dump directly into pandas DataFrames.
No MySQL installation required — works entirely in-memory.
"""

import re
import pandas as pd


def _parse_row_tuples(block: str) -> list:
    """Parse SQL row tuples, handling '' escaped quotes."""
    rows = []
    i, n = 0, len(block)

    while i < n:
        while i < n and block[i] != '(':
            i += 1
        if i >= n:
            break
        i += 1
        row = []

        while i < n and block[i] != ')':
            while i < n and block[i] in (' ', '\t', '\n', ','):
                i += 1
            if i >= n or block[i] == ')':
                break

            if block[i] == "'":
                i += 1
                val = []
                while i < n:
                    if block[i] == "'" and i + 1 < n and block[i+1] == "'":
                        val.append("'"); i += 2
                    elif block[i] == "'":
                        i += 1; break
                    else:
                        val.append(block[i]); i += 1
                row.append("".join(val))

            elif block[i:i+4].upper() == "NULL":
                row.append(None); i += 4

            else:
                j = i
                while j < n and block[j] not in (',', ')', ' ', '\n', '\t'):
                    j += 1
                raw = block[i:j].strip()
                try:    row.append(int(raw))
                except: 
                    try:    row.append(float(raw))
                    except: row.append(raw)
                i = j
        rows.append(row)
        i += 1
    return rows


def _load_table(sql_text: str, table_name: str) -> list:
    """Load all rows from all INSERT blocks for a given table."""
    all_rows = []
    pattern = re.compile(
        rf"INSERT INTO `{table_name}`[^V]+VALUES\s*([\s\S]+?);",
        re.IGNORECASE,
    )
    for match in pattern.finditer(sql_text):
        all_rows.extend(_parse_row_tuples(match.group(1)))
    return all_rows


def load_semantic_model(sql_path: str) -> pd.DataFrame:
    with open(sql_path, "r", encoding="latin-1") as f:
        sql = f.read()

    rows = _load_table(sql, "admins_semanticmodel")
    df = pd.DataFrame(
        [r for r in rows if len(r) >= 4],
        columns=["id", "category", "keywords", "description"],
    )
    df["keywords"] = df["keywords"].str.strip()
    df["description"] = df["description"].str.strip()
    df["keyword_length"]       = df["keywords"].str.len()
    df["description_length"]   = df["description"].str.len()
    df["keyword_word_count"]   = df["keywords"].str.split().str.len()
    df["description_word_count"] = df["description"].str.split().str.len()
    return df


def load_user_queries(sql_path: str) -> pd.DataFrame:
    with open(sql_path, "r", encoding="latin-1") as f:
        sql = f.read()

    rows = _load_table(sql, "user_sendquery")
    df = pd.DataFrame(
        [r for r in rows if len(r) >= 3],
        columns=["id", "query", "user_id"],
    )
    df["query"] = df["query"].str.strip()
    return df


def load_all(sql_path: str):
    return load_semantic_model(sql_path), load_user_queries(sql_path)
