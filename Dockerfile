# Use Python 3.12 as the base image
FROM python:3.12-slim

# Apply the latest OS security patches
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

# Set the working directory inside the container
WORKDIR /app

# Copy dependency files
COPY requirements.txt .

# Install application dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application source code
COPY app/ ./app/

# Create a non-root user (least privilege)
RUN useradd --create-home appuser

# Writable folder for the SQLite file, owned by the non-root user.
# In AWS the rest of the filesystem is read-only; only this folder can be written to.
RUN mkdir -p /app/data && chown appuser:appuser /app/data

# Run as the non-root user
USER appuser

# Expose the API port
EXPOSE 8000

# Start the FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]