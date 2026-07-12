FROM python:3.12-slim

WORKDIR /app

# Copy requirements first (helps Docker cache this layer)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all Python files
COPY . .

# The server runs on port 8080
EXPOSE 8080

# Start the server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
