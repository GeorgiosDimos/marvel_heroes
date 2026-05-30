FROM python:3.12-slim

# Set the working directory
WORKDIR /marvel

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the current directory contents into the container at /marvel
COPY . .

# Expose port 8000 for the FastAPI app
EXPOSE 8000

# Run the FastAPI server
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]