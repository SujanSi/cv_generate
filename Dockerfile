# Use official Python image (lightweight version)
FROM python:3.11


ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONBUFFERED=1

# Set working directory inside the container
WORKDIR /app

# Copy requirements first (for caching)
COPY requirements.txt .

# Install dependencies
RUN pip install -r requirements.txt

# Copy the entire project
COPY . .

# Expose port 8000 (Django default)
EXPOSE 8000

# Run migrations and start server
CMD ["python" ,"manage.py" ,"runserver" , "0.0.0.0:8000"]