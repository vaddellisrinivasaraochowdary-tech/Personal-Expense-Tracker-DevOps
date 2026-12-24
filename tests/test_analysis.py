import pandas as pd

from src.analysis import (
    category_summary,
    daily_spending,
    key_metrics,
    load_and_clean,
    monthly_summary,
    payment_method_summary,
    top_expenses,
    weekday_summary,
)


def test_load_and_clean_removes_invalid_and_duplicate_rows(tmp_path):
    expenses = pd.DataFrame(
        [
            ["2024-02-02", "Food", 10, "Cash", "Lunch"],
            ["2024-01-01", "Rent", 100, "Card", "Rent"],
            ["2024-01-01", "Food", 30, "Cash", "Groceries"],
            ["2024-01-01", "Food", 30, "Cash", "Groceries"],
            ["not-a-date", "Other", 12, "Cash", "Invalid date"],
            ["2024-01-03", "Other", "not-an-amount", "Cash", "Invalid amount"],
            ["2024-01-04", "Other", 0, "Cash", "Zero amount"],
        ],
        columns=["date", "category", "amount", "payment_method", "note"],
    )
    csv_path = tmp_path / "expenses.csv"
    expenses.to_csv(csv_path, index=False)

    cleaned = load_and_clean(str(csv_path))

    assert len(cleaned) == 3
    assert cleaned["date"].tolist() == list(
        pd.to_datetime(["2024-01-01", "2024-01-01", "2024-02-02"])
    )
    assert cleaned["amount"].tolist() == [100, 30, 10]
    assert cleaned["month"].tolist() == ["2024-01", "2024-01", "2024-02"]
    assert cleaned["month_name"].tolist() == ["Jan 2024", "Jan 2024", "Feb 2024"]
    assert cleaned["day_of_week"].tolist() == ["Monday", "Monday", "Friday"]


def test_analysis_summaries_and_metrics():
    expenses = pd.DataFrame(
        [
            ["2024-01-01", "Rent", 100, "Card", "Rent", "2024-01", "Jan 2024", "Monday", 1],
            ["2024-01-01", "Food", 30, "Cash", "Groceries", "2024-01", "Jan 2024", "Monday", 1],
            ["2024-02-02", "Food", 10, "Cash", "Lunch", "2024-02", "Feb 2024", "Friday", 5],
        ],
        columns=[
            "date",
            "category",
            "amount",
            "payment_method",
            "note",
            "month",
            "month_name",
            "day_of_week",
            "week",
        ],
    )
    expenses["date"] = pd.to_datetime(expenses["date"])

    categories = category_summary(expenses)
    assert categories["category"].tolist() == ["Rent", "Food"]
    assert categories["total_amount"].tolist() == [100, 40]
    assert categories["percentage"].tolist() == [71.43, 28.57]

    months = monthly_summary(expenses)
    assert months["month"].tolist() == ["2024-01", "2024-02"]
    assert months["total"].tolist() == [130, 10]
    assert months["transactions"].tolist() == [2, 1]

    payments = payment_method_summary(expenses)
    assert payments["payment_method"].tolist() == ["Card", "Cash"]
    assert payments["total_amount"].tolist() == [100, 40]

    daily = daily_spending(expenses)
    assert daily["daily_total"].tolist() == [130, 10]
    assert daily["7d_rolling"].tolist() == [130, 70]

    top = top_expenses(expenses, n=2)
    assert top["amount"].tolist() == [100, 30]

    weekdays = weekday_summary(expenses).set_index("day_of_week")["avg_amount"]
    assert weekdays["Monday"] == 65
    assert weekdays["Friday"] == 10

    metrics = key_metrics(expenses)
    assert metrics == {
        "total_spent": 140,
        "total_transactions": 3,
        "avg_daily_spending": 4.24,
        "avg_transaction": 46.67,
        "highest_category": "Rent",
        "highest_single": 100,
        "most_used_payment": "Cash",
        "date_range_days": 33,
        "months_covered": 2,
    }
