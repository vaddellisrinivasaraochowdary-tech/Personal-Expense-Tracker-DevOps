"""
metrics_server.py - Prometheus metrics for the Personal Expense Tracker.

This module is the single owner of the three Prometheus Gauges and of the
metrics HTTP server on port 8000. Both run_app.py (at container start) and
dashboard.py (on every Streamlit rerun) import it, so:

- the Gauges are registered once, even if this module is imported again;
- the HTTP server is started once, however many times start_metrics_server()
  is called.
"""

import logging
import os
import threading

from prometheus_client import REGISTRY, Gauge, start_http_server

log = logging.getLogger(__name__)

METRICS_PORT = int(os.environ.get("METRICS_PORT", "8000"))
DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "expenses.csv"
)


def _gauge(name: str, documentation: str) -> Gauge:
    """Create a Gauge, or return the one already registered under this name."""
    try:
        return Gauge(name, documentation)
    except ValueError:
        # Already registered (for example after the module was reloaded):
        # reuse the existing Gauge instead of raising "Duplicated timeseries".
        return REGISTRY._names_to_collectors[name]


EXPENSE_TOTAL = _gauge(
    "expense_tracker_total_expenses",
    "Total expenses recorded in rupees",
)

TRANSACTION_COUNT = _gauge(
    "expense_tracker_total_transactions",
    "Total number of expense transactions",
)

APP_HEALTH = _gauge(
    "expense_tracker_app_health",
    "Expense Tracker application health",
)


_lock = threading.Lock()
_server_started = False


def start_metrics_server(port: int = METRICS_PORT) -> bool:
    """Start the metrics HTTP server once. Safe to call on every rerun.

    Returns True if the server is running in this process.
    """
    global _server_started

    with _lock:
        if _server_started:
            return True

        try:
            start_http_server(port)
        except OSError as exc:
            # Port already taken, e.g. by a server started before this
            # module was reloaded. The app keeps working either way.
            log.warning("Metrics server not started on port %s: %s", port, exc)
            return False

        _server_started = True
        log.info("Prometheus metrics server listening on port %s", port)
        return True


def update_metrics(total_spent: float, total_transactions: int) -> None:
    """Publish the latest expense figures."""
    EXPENSE_TOTAL.set(float(total_spent))
    TRANSACTION_COUNT.set(int(total_transactions))
    APP_HEALTH.set(1)


def refresh_metrics_from_csv(path: str = DATA_FILE) -> bool:
    """Load the expense data and publish its figures.

    Used at start-up so the metrics are correct before anyone opens the
    dashboard. Returns False (and leaves the values alone) if loading fails.
    """
    from src.analysis import key_metrics, load_and_clean

    try:
        metrics = key_metrics(load_and_clean(path))
    except Exception as exc:  # noqa: BLE001 - never stop the app over metrics
        log.warning("Could not load %s for metrics: %s", path, exc)
        return False

    update_metrics(metrics["total_spent"], metrics["total_transactions"])
    return True
