"""Estimate emissions from categorized spending.

Usage: python src/emissions.py data/categorized.csv

EMISSION_FACTORS are PLACEHOLDERS (kg CO2e per USD). Replace them with
values from the EPA USEEIO supply-chain factors before using results.
"""
import sys

import pandas as pd

EMISSION_FACTORS = {  # TODO: replace with EPA USEEIO values
    "dairy": 1.0,
    "plant_based_milk": 0.5,
    "coffee": 0.8,
    "baked_goods": 0.6,
    "other_food": 0.7,
    "paper_packaging": 0.5,
    "plastic_packaging": 0.6,
    "electricity": 1.0,
    "natural_gas": 1.5,
    "water": 0.3,
    "waste": 0.8,
    "delivery_shipping": 0.6,
    "other": 0.3,
}


def estimate(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["kg_co2e"] = out["amount"] * out["category"].map(EMISSION_FACTORS).fillna(0.3)
    return out


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "data/categorized.csv"
    df = estimate(pd.read_csv(path))
    summary = df.groupby("category")["kg_co2e"].sum().sort_values(ascending=False)
    print(summary.round(1))
    print(f"\nTotal: {df['kg_co2e'].sum() / 1000:.2f} t CO2e")
