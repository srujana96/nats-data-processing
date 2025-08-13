import asyncio
import nats
from influxdb_client import InfluxDBClient, Point

MY_INFLUXDB_TOKEN = "GnfK3CtIlnXODzNRThGaSe75aPHORiQaPtBE4i2oGQDFDOp1kVOJd7qbX9XxkW2Ua-3KcWZtkPkDEp30MavGWg=="

async def message_handler(msg):
                try:
                    data = eval(msg.data.decode())  # Convert string back to dictionary
                    print(f"Received message: {data}")
                    point = Point("sensor_data").field("temperature", data["temperature"]).field("humidity", data["humidity"]).field("energy_usage", data["energy_usage"])
                    #print(data["temperature"])
                    write_api.write(bucket="the_bucket", org="acme_corp", record=point)
                except Exception as e:
                    print(f"Error processing message: {e}")

async def process_sensor_data():

    try:
        while True:
            await asyncio.sleep(1)
            
            nc = await nats.connect("nats://localhost:4222")
            print("Connected to NATS Subscriber")
            
            await nc.subscribe("sensor.data", cb=message_handler)
            
    except KeyboardInterrupt:
        pass
    finally:
        await nc.drain()
        print("Disconnected from NATS.")
    
if __name__ == "__main__":
    client = InfluxDBClient(url="http://localhost:8086", token=MY_INFLUXDB_TOKEN, org="acme_corp")
    print("Connected to Influxdb Client")
    write_api = client.write_api()
    asyncio.run(process_sensor_data())
