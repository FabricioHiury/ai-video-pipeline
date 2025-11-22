FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy project files
COPY apps/ai-engine/pyproject.toml .
COPY apps/ai-engine/src ./src

# Install Python dependencies
RUN pip install .

CMD ["python", "src/worker.py"]
