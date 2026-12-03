# Use an official lightweight Python image
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Install system dependencies required for matplotlib GUI backends if needed
RUN apt-get update && apt-get install -y \
    libfreetype6-dev \
    libpng-dev \
    && rm -rf /var/lib/apt/lists/*

# Upgrade pip and install python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy your fractal scripts into the container
COPY . /app

# Expose the default Jupyter port
EXPOSE 8888

# Run Jupyter Lab, accessible from any IP inside the container without token hassle (or with a token)
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", "--allow-root"]