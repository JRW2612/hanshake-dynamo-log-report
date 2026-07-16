FROM python:3.11-slim

RUN pip install --no-cache-dir pytest==8.4.1

WORKDIR /app

COPY test.sh /tests/test.sh
COPY test_outputs.py /tests/test_outputs.py
