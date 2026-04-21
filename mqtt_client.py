import json
import paho.mqtt.client as mqtt
from database import insert_sensor_data
from config import MQTT_BROKER, MQTT_PORT, MQTT_TOPIC

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print(f"MQTT 連線成功，訂閱 {MQTT_TOPIC}")
        client.subscribe(MQTT_TOPIC)
    else:
        print(f"MQTT 連線失敗，錯誤碼: {rc}")

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        print(f"收到資料: {data}")
        insert_sensor_data(data)
    except json.JSONDecodeError:
        print(f"收到無效資料: {msg.payload}")
    except Exception as e:
        print(f"處理訊息時發生錯誤: {e}")

def create_mqtt_client() -> mqtt.Client:
    client = mqtt.Client()
    client.on_connect = on_connect
    client.on_message = on_message
    return client

def start_subscriber():
    client = create_mqtt_client()
    client.connect(MQTT_BROKER, MQTT_PORT)
    client.loop_forever()