
import time
import json
import random
import os
import paho.mqtt.client as mqtt

BROKER = "mosquitto"
PORT = 1883
USERNAME = "smartuser"
PASSWORD = os.getenv("MQTT_PASSWORD")

if not PASSWORD:
    raise ValueError("MQTT_PASSWORD is not configured")

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(USERNAME, PASSWORD)
client.connect(BROKER, PORT)
client.loop_start()

rooms = {
    "salle1": {"occupation": "occupée", "exposition": "sud"},
    "salle2": {"occupation": "inoccupée", "exposition": "nord"},
    "salle3": {"occupation": "occupée", "exposition": "est"}
}

while True:
    for room, characteristics in rooms.items():
        data = {
            "room_id": room,
            "occupation": characteristics["occupation"],
            "exposition": characteristics["exposition"],
            "temperature": round(random.uniform(20, 35), 2),
            "humidity": round(random.uniform(30, 70), 2),
            "co2": random.randint(400, 1500)
        }

        topic = f"smart_environment/{room}/sensors"
        client.publish(topic, json.dumps(data))
        print(room, data, flush=True)

    time.sleep(5)
