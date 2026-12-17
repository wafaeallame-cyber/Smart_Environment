
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY sensor.py .
COPY actuator.py .
COPY controller.py .

CMD ["python", "sensor.py"]
