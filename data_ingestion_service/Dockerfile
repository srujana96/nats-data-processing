# sensor_processing_automation/Dockerfile
FROM python:3.12.9

WORKDIR /data_ingestion_service
COPY publisher.py .

RUN pip install nats-py influxdb-client graphene

CMD ["python", "publisher.py"]