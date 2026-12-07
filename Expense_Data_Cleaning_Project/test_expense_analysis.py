import pandas as pd
from expense_analysis import clean_data, summarize_expenses

def test_duplicate_removed():
    row = {"date":"2026-01-01","category":"Food","description":"Snack","amount":100,"payment_method":"Cash"}
    result = clean_data(pd.DataFrame([row, row]))
    assert len(result) == 1

def test_missing_category_filled():
    row = {"date":"2026-01-01","category":None,"description":"Item","amount":100,"payment_method":"Cash"}
    result = clean_data(pd.DataFrame([row]))
    assert result.loc[0, "category"] == "Unknown"

def test_missing_zero_and_negative_amounts_removed():
    data = pd.DataFrame([
        {"date":"a","category":"Food","description":"missing","amount":None,"payment_method":"Cash"},
        {"date":"b","category":"Food","description":"zero","amount":0,"payment_method":"Cash"},
        {"date":"c","category":"Food","description":"negative","amount":-1,"payment_method":"Cash"},
    ])
    result = clean_data(data)
    assert len(result) == 0

def test_one_valid_record():
    row = {"date":"2026-01-01","category":"Food","description":"Snack","amount":100,"payment_method":"Cash"}
    result = clean_data(pd.DataFrame([row]))
    totals = summarize_expenses(result)
    assert len(result) == 1
    assert totals.iloc[0]["amount"] == 100

if __name__ == "__main__":
    test_duplicate_removed()
    test_missing_category_filled()
    test_missing_zero_and_negative_amounts_removed()
    test_one_valid_record()
    print("All automated tests passed.")
