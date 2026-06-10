FROM python:3.13-alpine

WORKDIR /app

RUN addgroup -S axis && adduser -S axis -G axis

COPY telemetry ./telemetry
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

USER axis

CMD ["python", "telemetry/telemetry_validator.py", "--self-test"]
