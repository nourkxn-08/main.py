from machine import Pin
import time

# Connect the IR sensor OUT pin to GP15
ir_sensor = Pin(15, Pin.IN)

print("IR SENSOR TEST STARTED")
print("----------------------")

while True:
    sensor_value = ir_sensor.value()

    if sensor_value == 0:
        print("Object Detected!")
    else:
        print("No Object Detected")

    print("Sensor Value:", sensor_value)
    print("----------------------")

    time.sleep(0.5)