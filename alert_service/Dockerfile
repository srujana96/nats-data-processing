# sensor_processing_automation/Dockerfile
FROM python:3.12.9

WORKDIR /alert_service
COPY alerts.py .

RUN pip install nats-py influxdb-client graphene

CMD ["python", "alerts.py"]
