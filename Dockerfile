# -----------------------------
# BASE IMAGE
# -----------------------------
FROM python:3.11-slim

# -----------------------------
# Workdir
# -----------------------------
WORKDIR /app

# -----------------------------
# System deps (compilers etc)
# -----------------------------
RUN apt-get update && apt-get install -y build-essential && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# -----------------------------
# Install dependencies
# -----------------------------
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# -----------------------------
# Copy application
# -----------------------------
COPY ./src ./src

# NÃO copie .env — isso é inseguro
# Variáveis do .env serão carregadas em runtime via docker-compose

# -----------------------------
# Expose FastAPI port
# -----------------------------
EXPOSE 8000

# -----------------------------
# Run API
# -----------------------------
CMD ["uvicorn", "src.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
