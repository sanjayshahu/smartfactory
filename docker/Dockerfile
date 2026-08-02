FROM python:3.13-slim

WORKDIR /app

# Copy only requirements first for caching
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the backend code
COPY backend/ .

EXPOSE 5000
CMD ["python", "app.py"]