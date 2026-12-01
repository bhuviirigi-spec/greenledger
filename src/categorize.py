"""Categorize transactions with Claude.

Usage: python src/categorize.py data/sample_transactions.csv
Writes data/categorized.csv with an added `category` column.
"""
import json
import sys

import anthropic
import pandas as pd

CATEGORIES = [
    "dairy", "plant_based_milk", "coffee", "baked_goods", "other_food",
    "paper_packaging", "plastic_packaging", "electricity", "natural_gas",
    "water", "waste", "delivery_shipping", "other",
]

PROMPT = """You categorize small-business transactions for carbon accounting.
Allowed categories: {categories}
For each transaction below, return a JSON list of objects with keys
"index" and "category". Return only JSON.

Transactions:
{rows}"""


def categorize(df: pd.DataFrame, model: str = "claude-sonnet-5-5") -> pd.DataFrame:
    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    rows = "\n".join(f"{i}: {d}" for i, d in df["description"].items())
    msg = client.messages.create(
        model=model,
        max_tokens=2000,
        messages=[{"role": "user", "content": PROMPT.format(
            categories=", ".join(CATEGORIES), rows=rows)}],
    )
    labels = {r["index"]: r["category"] for r in json.loads(msg.content[0].text)}
    out = df.copy()
    out["category"] = [labels.get(i, "other") for i in out.index]
    return out


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_transactions.csv"
    result = categorize(pd.read_csv(path))
    result.to_csv("data/categorized.csv", index=False)
    print(result)
