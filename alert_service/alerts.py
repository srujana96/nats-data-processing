import asyncio
import nats
    
# Define thresholds
THRESHOLDS = {
    "temperature": 30.0,
    "humidity": 20.0,
    "energy_usage": 450.0
}

async def alert_on_threshold():
    try:
        while True:
            await asyncio.sleep(1)
            nc = await nats.connect("nats://localhost:4222")
            async def message_handler(msg):
                data = eval(msg.data.decode())
                if data["temperature"] > THRESHOLDS["temperature"]:
                    await nc.publish("alert.temperature", b"High temperature alert!")
                if data["humidity"] < THRESHOLDS["humidity"]:
                    await nc.publish("alert.humidity", b"Low humidity alert!")
                if data["energy_usage"] > THRESHOLDS["energy_usage"] :
                    await nc.publish("alert.energy_usage", b"High enery usage alert!")
            
            #print("Connected to NATS Subscriber")
            await nc.subscribe("sensor.data", cb=message_handler)
    except KeyboardInterrupt:
            pass
    finally:
        await nc.drain()
        print("Disconnected from NATS.")

async def alert_handler(msg):
                try:
                    subject = msg.subject
                    data = eval(msg.data.decode())  # Convert string back to dictionary
                    print(f"Received Alert on {subject}: {data}")
                    
                except Exception as e:
                    print(f"Error processing message: {e}")

async def process_alerts():

    try:
        while True:
            await asyncio.sleep(1)
            
            nc = await nats.connect("nats://localhost:4222")
            print("Connected to NATS Subscriber")
            
            await nc.subscribe("alert.temperature", cb=alert_handler)
            await nc.subscribe("alert.humidity", cb=alert_handler)
            await nc.subscribe("alert.energy_usage", cb=alert_handler)
            
    except KeyboardInterrupt:
        pass
    finally:
        await nc.drain()
        print("Disconnected from NATS.")

async def main():
    await asyncio.gather(alert_on_threshold(), process_alerts())

if __name__ == "__main__":
    asyncio.run(main())