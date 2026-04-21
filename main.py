import time
import json
import threading
import paho.mqtt.client as mqtt
from config import MQTT_BROKER, MQTT_PORT, READ_INTERVAL
from sensor import get_sensor_data
from mqtt_client import start_subscriber
from database import init_table

DEVICE_ID = "rpi_sensor_01"

def publish_loop():
    # read sensor in certain interval and publish
    pub_client = mqtt.Client()
    pub_client.connect(MQTT_BROKER, MQTT_PORT)
    pub_client.loop_start()

    print(f"開始每 {READ_INTERVAL} 秒讀取感測器...")
    while True:
        data = get_sensor_data(DEVICE_ID)
        topic = f"sensors/{DEVICE_ID}"
        pub_client.publish(topic, json.dumps(data))
        print(f"已發布: {data}")
        time.sleep(READ_INTERVAL)

if __name__ == "__main__":
   
    init_table()

    # subscribers run on threads, in order not to block publish
    sub_thread = threading.Thread(target=start_subscriber, daemon=True)
    sub_thread.start()

    # main thread for publish
    publish_loop()