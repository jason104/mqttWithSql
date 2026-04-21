import random

def read_temperature() -> float:
    # simuilated data
    return round(random.uniform(20.0, 35.0), 1)

def read_humidity() -> float:
    # simuilated data
    return round(random.uniform(40.0, 80.0), 1)

def get_sensor_data(device_id: str) -> dict:
    return {
        "device_id": device_id,
        "temperature": read_temperature(),
        "humidity": read_humidity(),
    }