
import json
import time
import os
import paho.mqtt.client as mqtt

BROKER = "mosquitto"
PORT = 1883
USERNAME = "smartuser"
PASSWORD = os.getenv("MQTT_PASSWORD")

if not PASSWORD:
    raise ValueError("MQTT_PASSWORD is not configured")

CO2_ATTENTION = 800
CO2_CRITICAL = 1000

MANUAL_DURATION = 60
manual_control = {}


def on_connect(client, userdata, flags, reason_code, properties):
    print("Controller connected to MQTT!", flush=True)

    client.subscribe("smart_environment/+/sensors")
    client.subscribe("smart_environment/+/actuators/manual")
    client.subscribe("smart_environment/config/thresholds")


def on_message(client, userdata, msg):
    global CO2_ATTENTION, CO2_CRITICAL

    try:
        data = json.loads(msg.payload.decode())

        if msg.topic == "smart_environment/config/thresholds":
            attention = int(data["attention"])
            critical = int(data["critical"])

            if attention >= critical or attention < 0:
                print("Invalid thresholds", flush=True)
                return

            CO2_ATTENTION = attention
            CO2_CRITICAL = critical

            print(
                f"Thresholds updated: Attention={CO2_ATTENTION}, "
                f"Critique={CO2_CRITICAL}",
                flush=True
            )
            return

        room = msg.topic.split("/")[1]

        if msg.topic.endswith("/actuators/manual"):
            fan = data.get("fan")

            if fan not in ["ON", "OFF"]:
                return

            manual_control[room] = {
                "fan": fan,
                "until": time.time() + MANUAL_DURATION
            }

            topic = f"smart_environment/{room}/actuators/command"
            client.publish(topic, json.dumps({"fan": fan}))

            print(
                f"{room}: MANUAL Fan {fan} for {MANUAL_DURATION}s",
                flush=True
            )
            return

        co2 = data["co2"]

        manual = manual_control.get(room)

        if manual and time.time() < manual["until"]:
            fan = manual["fan"]
            mode = "MANUAL"
        else:
            manual_control.pop(room, None)

            if co2 >= CO2_CRITICAL:
                fan = "ON"
            elif co2 >= CO2_ATTENTION:
                fan = "ON"
            else:
                fan = "OFF"

            mode = "AUTO"

        topic = f"smart_environment/{room}/actuators/command"
        client.publish(topic, json.dumps({"fan": fan}))

        print(
            f"{room}: CO2={co2} -> Fan {fan} ({mode})",
            flush=True
        )

    except (ValueError, KeyError, UnicodeDecodeError, TypeError):
        print("Invalid message", flush=True)


client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.username_pw_set(USERNAME, PASSWORD)
client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, PORT)
client.loop_forever()
