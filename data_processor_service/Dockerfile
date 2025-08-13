# sensor_processing_automation/Dockerfile
FROM python:3.12.9

WORKDIR /data_processor_service
COPY subscriber.py .

RUN pip install nats-py influxdb-client graphene

CMD ["python", "subscriber.py"]