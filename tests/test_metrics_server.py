import importlib
import socket
import urllib.request

import pandas as pd
from prometheus_client import REGISTRY

import metrics_server


def _free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def test_reimport_does_not_register_duplicate_gauges():
    first = metrics_server.EXPENSE_TOTAL

    reloaded = importlib.reload(metrics_server)

    assert reloaded.EXPENSE_TOTAL is first


def test_metrics_server_starts_once_and_serves_all_metrics(monkeypatch):
    monkeypatch.setattr(metrics_server, "_server_started", False)
    port = _free_port()

    assert metrics_server.start_metrics_server(port) is True
    # A second call (like a Streamlit rerun) must not start another server.
    assert metrics_server.start_metrics_server(port) is True

    metrics_server.update_metrics(1234.5, 7)

    body = urllib.request.urlopen(f"http://127.0.0.1:{port}/metrics").read().decode()
    assert "expense_tracker_total_expenses 1234.5" in body
    assert "expense_tracker_total_transactions 7.0" in body
    assert "expense_tracker_app_health 1.0" in body


def test_refresh_metrics_from_csv(tmp_path):
    csv_path = tmp_path / "expenses.csv"
    pd.DataFrame(
        [
            ["2024-01-01", "Rent", 100, "Card", "Rent"],
            ["2024-01-02", "Food", 25.5, "Cash", "Lunch"],
        ],
        columns=["date", "category", "amount", "payment_method", "note"],
    ).to_csv(csv_path, index=False)

    assert metrics_server.refresh_metrics_from_csv(str(csv_path)) is True

    assert REGISTRY.get_sample_value("expense_tracker_total_expenses") == 125.5
    assert REGISTRY.get_sample_value("expense_tracker_total_transactions") == 2


def test_refresh_metrics_from_missing_csv_does_not_crash(tmp_path):
    assert metrics_server.refresh_metrics_from_csv(str(tmp_path / "nope.csv")) is False
