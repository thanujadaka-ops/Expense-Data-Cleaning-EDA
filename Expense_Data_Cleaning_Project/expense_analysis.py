"""
Expense Data Cleaning & Exploratory Analysis
Run: python expense_analysis.py
Dependencies: pandas, numpy, matplotlib
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = Path("expenses.csv")
CLEAN_FILE = Path("clean.csv")
CHART_FILE = Path("category_expense_totals.png")


def load_data(file_path=DATA_FILE):
    """Load the raw expense CSV file."""
    if not Path(file_path).exists():
        raise FileNotFoundError(f"Could not find input file: {file_path}")
    return pd.read_csv(file_path)


def clean_data(data):
    """
    Clean expense records using transparent, reproducible rules:
    1. Remove exact duplicate rows.
    2. Convert amount to numeric; invalid values become missing.
    3. Remove rows with missing amount or non-positive amount.
    4. Fill missing category/payment method with 'Unknown'.
    5. Standardize category and payment-method text.
    """
    cleaned = data.copy()

    # Remove exact duplicate records.
    cleaned = cleaned.drop_duplicates()

    # Ensure amount is numeric.
    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")

    # Remove records where amount is missing, zero, or negative.
    cleaned = cleaned.dropna(subset=["amount"])
    cleaned = cleaned[cleaned["amount"] > 0].copy()

    # Fill missing text values.
    for column in ["category", "payment_method", "description", "date"]:
        cleaned[column] = cleaned[column].fillna("Unknown")

    # Normalize text fields (trim extra spaces and use title case).
    for column in ["category", "payment_method"]:
        cleaned[column] = cleaned[column].astype(str).str.strip().str.title()

    cleaned["description"] = cleaned["description"].astype(str).str.strip()
    cleaned["date"] = cleaned["date"].astype(str).str.strip()

    # Keep a consistent, readable column order.
    return cleaned[["date", "category", "description", "amount", "payment_method"]]


def summarize_expenses(cleaned_data):
    """Return category-wise totals sorted from highest to lowest."""
    return (
        cleaned_data.groupby("category", as_index=False)["amount"]
        .sum()
        .sort_values("amount", ascending=False)
    )


def create_chart(summary, output_file=CHART_FILE):
    """Create and save a labelled bar chart of category totals."""
    plt.figure(figsize=(9, 5))
    bars = plt.bar(summary["category"], summary["amount"])
    plt.title("Total Expenses by Category")
    plt.xlabel("Expense Category")
    plt.ylabel("Total Amount")
    plt.xticks(rotation=30, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.35)

    # Add value labels above each bar.
    for bar in bars:
        height = bar.get_height()
        plt.annotate(
            f"{height:,.0f}",
            (bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
        )

    plt.tight_layout()
    plt.savefig(output_file, dpi=150)
    plt.close()


def main():
    raw = load_data()
    cleaned = clean_data(raw)
    summary = summarize_expenses(cleaned)

    cleaned.to_csv(CLEAN_FILE, index=False)
    summary.to_csv("category_totals.csv", index=False)
    create_chart(summary)

    print("Expense analysis completed successfully.")
    print(f"Original rows: {len(raw)}")
    print(f"Cleaned rows:  {len(cleaned)}")
    print("\nCategory-wise expense totals:")
    print(summary.to_string(index=False))
    print("\nFiles created: clean.csv, category_totals.csv, category_expense_totals.png")


if __name__ == "__main__":
    main()
