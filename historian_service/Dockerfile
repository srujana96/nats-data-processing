# sensor_processing_automation/Dockerfile
FROM python:3.12.9

WORKDIR /historian_service
COPY data_retrieval.py .

RUN pip install nats-py influxdb-client graphene

CMD ["python", "data_retrieval.py"]