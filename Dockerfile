FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

COPY requirements.txt ./
RUN python -m pip install --upgrade pip && \
    python -m pip install --no-cache-dir -r requirements.txt

COPY . .
RUN chmod +x setup.sh run_test.sh
RUN ./setup.sh

EXPOSE 8000
CMD ["./run_test.sh"]
