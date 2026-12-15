"""Reproduce the subscription-rate numbers quoted in the README.

Usage: python analysis/segment_analysis.py
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "bank-marketing.csv"


def rate_table(df: pd.DataFrame, col: str) -> pd.DataFrame:
    """Customers and subscription rate (%) for each value of `col`."""
    out = df.groupby(col, observed=True)["subscribed"].agg(customers="count", rate="mean")
    out["rate"] = (out["rate"] * 100).round(1)
    return out.sort_values("rate", ascending=False)


def main() -> None:
    df = pd.read_csv(DATA)
    df["subscribed"] = (df["response"] == "yes").astype(int)

    df["age_band"] = pd.cut(df["age"], [0, 24, 34, 44, 54, 64, 120],
                            labels=["<25", "25-34", "35-44", "45-54", "55-64", "65+"])
    df["balance_band"] = pd.cut(df["balance"], [-1e9, 0, 500, 2000, 5000, 1e9],
                                labels=["<=0", "1-500", "501-2000", "2001-5000", "5000+"])
    df["call_length"] = pd.cut(df["duration"], [-1, 120, 300, 600, 1e9],
                               labels=["<2 min", "2-5 min", "5-10 min", "10+ min"])
    df["contacts_this_campaign"] = pd.cut(df["campaign"], [0, 1, 2, 3, 5, 1000],
                                          labels=["1", "2", "3", "4-5", "6+"])

    print(f"Customers: {len(df):,}")
    print(f"Overall subscription rate: {df['subscribed'].mean() * 100:.1f}%\n")
    for col in ["poutcome", "call_length", "contacts_this_campaign", "age_band", "job",
                "balance_band", "education", "contact", "month", "housing", "loan",
                "marital", "targeted", "default"]:
        print(f"## {col}")
        print(rate_table(df, col).to_string(), "\n")


if __name__ == "__main__":
    main()
