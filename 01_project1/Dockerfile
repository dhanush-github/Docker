# Base image
FROM python:3.8-slim

# Copy "hello_world.py" file from local to the "/app/" directory in the container
COPY hello_world.py /app/

# Set working directory inside the container to "/app/"
WORKDIR /app

# Run the "hello_world.py" script with Python
ENTRYPOINT ["python", "hello_world.py"]