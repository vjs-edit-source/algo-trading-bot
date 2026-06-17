# Use official Python lightweight image
FROM python:3.11-slim

# Set working directory inside the container
WORKDIR /app

# Copy requirements.txt and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all the bot code into the container
COPY . .

# Start the bot
CMD ["python", "main.py"]
