import asyncio
import random
import time
import nats
from nats.errors import TimeoutError

async def publish_sensor_data():
    nc = await nats.connect("nats://localhost:4222")
    print("Connected to NATS Publisher")
    while True:
        print("inside while")
        data = {
            "temperature": random.uniform(18.0, 35.0),
            "humidity": random.uniform(10.0, 60.0),
            "energy_usage": random.uniform(100.0, 500.0)
        }
        await nc.publish("sensor.data", str(data).encode())
        print("data published:", data)
        await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(publish_sensor_data())
