# Tebemo Backend - FastAPI
FROM python:3.14.2-slim

# Set working directory
WORKDIR /app

# Disable Python output buffering so print() appears in docker_compose.yml logs immediately
ENV PYTHONUNBUFFERED=1

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

RUN mkdir -p database

# Copy application code
COPY . .

# Expose FastAPI port
EXPOSE 5000

# Run FastAPI (bind 0.0.0.0 for container access)
CMD ["uvicorn", "telegram_bot.main:app", "--host", "0.0.0.0", "--port", "5000"]