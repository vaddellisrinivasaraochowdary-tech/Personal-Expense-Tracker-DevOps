
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY dashboard.py metrics_server.py run_app.py ./
COPY src/ ./src/
COPY data/ ./data/

EXPOSE 8501
EXPOSE 8000

# run_app.py starts the Prometheus metrics server (port 8000) first,
# then Streamlit (port 8501), in one process.
CMD ["python", "run_app.py", "--server.address=0.0.0.0", "--server.port=8501", "--server.headless=true"]
