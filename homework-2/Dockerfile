FROM python:3.12-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1

COPY requirements.txt .
RUN python -m venv /opt/venv \
    && /opt/venv/bin/python -m pip install --no-cache-dir -r requirements.txt
ENV PATH="/opt/venv/bin:$PATH"

COPY app.py .
USER 10001:10001
EXPOSE 5555
CMD ["python", "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "5555"]
