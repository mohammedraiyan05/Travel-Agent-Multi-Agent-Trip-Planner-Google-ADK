FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 10000

CMD ["sh", "-c", "adk web --host 0.0.0.0 --port ${PORT:-10000} --session_service_uri=memory:// --artifact_service_uri=memory:// ."]
