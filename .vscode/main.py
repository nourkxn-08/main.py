
from machine import Pin
import time

ir_sensor = Pin(15, Pin.IN)

print("IR CAMERA SYSTEM STARTED")

last_status = None

while True:

    value = ir_sensor.value()

    if value == 0:
        status = "DETECTED"
    else:
        status = "CLEAR"

    if status != last_status:
        print(status)
        last_status = status

    time.sleep(0.1)
