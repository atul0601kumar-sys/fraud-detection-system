FROM python:3.10-slim

WORKDIR /app

# Upgrade pip and set reliable index
RUN pip install --upgrade pip \
    && pip config set global.index-url https://pypi.org/simple \
    && pip config set global.trusted-host pypi.org

# Copy only requirements first (better caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

EXPOSE 8000

CMD ["uvicorn", "api.app:app", "--host", "0.0.0.0", "--port", "8000"]
