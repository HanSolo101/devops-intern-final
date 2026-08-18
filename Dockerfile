# Use official lightweight Python base image
FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /app

# Copy application files
COPY hello.py /app/hello.py

# Specify non-root container security standard (optional best practice)
# Set default environment variable
ENV PYTHONUNBUFFERED=1

# Command to execute when container starts
CMD ["python", "hello.py"]
