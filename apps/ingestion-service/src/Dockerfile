# apps/ingestion-service/src/Dockerfile

FROM python:3.11-slim

WORKDIR /app

# Install system deps
RUN apt-get update && apt-get install -y build-essential && rm -rf /var/lib/apt/lists/*

# Copy project root (needed for shared packages/)
COPY ../../ /app

# Install dependencies
RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir -r apps/ingestion-service/src/requirements.txt

# Run service
CMD ["python", "apps/ingestion-service/src/main.py"]