import random
import time
from datetime import datetime


class Sensor:
    """Base class for a simulated IoT sensor."""

    def __init__(self, sensor_id, sensor_type, unit, min_value, max_value):
        self.sensor_id = sensor_id
        self.sensor_type = sensor_type
        self.unit = unit
        self.min_value = min_value
        self.max_value = max_value

    def read(self):
        """Generate a random reading within the sensor's range."""
        value = round(random.uniform(self.min_value, self.max_value), 2)
        return {
            "sensor_id": self.sensor_id,
            "type": self.sensor_type,
            "value": value,
            "unit": self.unit,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }


class TemperatureSensor(Sensor):
    def __init__(self, sensor_id="TEMP-01"):
        super().__init__(sensor_id, "Temperature", "°C", 15.0, 35.0)


class HumiditySensor(Sensor):
    def __init__(self, sensor_id="HUM-01"):
        super().__init__(sensor_id, "Humidity", "%", 30.0, 90.0)


def main(num_readings=10, interval=1):
    temp_sensor = TemperatureSensor()
    hum_sensor = HumiditySensor()

    print("=== IoT Sensor Simulation ===")
    print(f"Collecting {num_readings} readings every {interval}s\n")

    for i in range(1, num_readings + 1):
        temp = temp_sensor.read()
        hum = hum_sensor.read()

        print(f"[{temp['timestamp']}] Reading #{i}")
        print(f"  {temp['sensor_id']}: {temp['value']} {temp['unit']}")
        print(f"  {hum['sensor_id']}: {hum['value']} {hum['unit']}")

        time.sleep(interval)

    print("\nSimulation finished.")


if __name__ == "__main__":
    main()