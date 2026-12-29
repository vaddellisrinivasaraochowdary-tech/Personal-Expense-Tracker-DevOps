"""
run_app.py - Container entry point.

Starts the Prometheus metrics server on port 8000 straight away, then runs
Streamlit in the same process. Because it is one process, dashboard.py
updates the very same Gauges this server exposes.

Usage (any extra arguments are passed to `streamlit run`):
    python run_app.py --server.address=0.0.0.0 --server.port=8501
"""

import logging
import os
import sys

APP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, APP_DIR)

from metrics_server import (  # noqa: E402
    APP_HEALTH,
    refresh_metrics_from_csv,
    start_metrics_server,
)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")

    start_metrics_server()
    refresh_metrics_from_csv()
    APP_HEALTH.set(1)

    from streamlit.web import cli as streamlit_cli

    sys.argv = [
        "streamlit",
        "run",
        os.path.join(APP_DIR, "dashboard.py"),
        *sys.argv[1:],
    ]
    sys.exit(streamlit_cli.main())


if __name__ == "__main__":
    main()
