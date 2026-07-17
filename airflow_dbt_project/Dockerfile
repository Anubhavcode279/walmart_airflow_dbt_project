FROM apache/airflow:3.2.0

# 1. Switch to root to install OS-level dependencies
USER root 
RUN apt-get update \
  && apt-get install -y --no-install-recommends \
         gcc \
         build-essential \
  && apt-get autoremove -yqq --purge \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*

# 2. Switch BACK to the airflow user
USER airflow

# 3. Copy requirements and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt