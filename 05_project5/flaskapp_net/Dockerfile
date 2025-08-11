# Base Image
FROM python:3.8-slim

# Set working directory
WORKDIR /app

# Copy current directory contents to the container
COPY . /app

# Install packages
RUN pip install flask requests

# Set environment variable HOST_CONTAINER_NAME
ENV HOST_CONTAINER_NAME=flaskapp_main

# Make port 6000 available to the world outside this container
EXPOSE 6000

# Run app.py when the container launches
CMD ["python", "app.py"]