# Use official Python image as base
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory inside container
WORKDIR /app

# Install dependencies
COPY requirements.txt /app/
RUN pip install --upgrade pip && pip install -r requirements.txt

# Copy project files into container
COPY . /app/

# Expose port 8000
EXPOSE 8000

# Run Django development server
CMD ["gunicorn", "core.wsgi:application", "--bind", "0.0.0.0:8000"]
