# Use the official lightweight Python image.
# https://hub.docker.com/_/python
FROM python:3.11-slim

# Allow statements and log messages to immediately appear in the Knative logs
ENV PYTHONUNBUFFERED TRUE
ENV PORT 8080

# Copy in the requirements file
COPY requirements.txt /requirements.txt

# Install production dependencies.
RUN pip install --no-cache-dir -r /requirements.txt

# Copy the rest of the application's code
COPY . /app

# Set the working directory
WORKDIR /app

# Run database migrations
RUN python corp_site/manage.py migrate

# Set the command to run the application
CMD exec gunicorn --bind :$PORT --workers 1 --threads 8 --timeout 0 corp_site.wsgi:application
