
FROM python:3.12-slim

WORKDIR /app

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source
COPY . .

# Create directory for generated documents
RUN mkdir -p output

# Run the application
CMD ["python", "-m", "app.main"]
