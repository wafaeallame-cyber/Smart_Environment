
import json
import os
import paho.mqtt.client as mqtt

BROKER = "mosquitto"
PORT = 1883
USERNAME = "smartuser"
PASSWORD = os.getenv("MQTT_PASSWORD")

if not PASSWORD:
    raise ValueError("MQTT_PASSWORD is not configured")

def on_connect(client, userdata, flags, reason_code, properties):
    print("Connected to MQTT Broker!", flush=True)
    client.subscribe("smart_environment/+/actuators/command")

def on_message(client, userdata, msg):
    room = msg.topic.split("/")[1]

    try:
        command = json.loads(msg.payload.decode())
        fan_state = command["fan"]

        status = {"room": room, "fan": fan_state}
        topic = f"smart_environment/{room}/actuators/status"

        client.publish(topic, json.dumps(status), retain=True)
        print(f"{room} actuator: Fan {fan_state}", flush=True)

    except (json.JSONDecodeError, UnicodeDecodeError, KeyError):
        print(f"Invalid command: {msg.payload}", flush=True)

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(USERNAME, PASSWORD)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)
client.loop_forever()
