
import serial
import cv2
import time

# Connect to Raspberry Pi Pico
pico = serial.Serial(
    "COM4",
    115200,
    timeout=0.1
)

time.sleep(2)

print("Pico Connected Successfully!")

# Open USB Webcam
camera = cv2.VideoCapture(1)

if not camera.isOpened():
    print("USB Webcam Not Found!")
    pico.close()
    exit()

print("USB Webcam Started!")
print("IR CAMERA SYSTEM RUNNING")

status = "WAITING..."

try:
    while True:

        # Read IR sensor data
        message = pico.readline().decode(
            "utf-8",
            errors="ignore"
        ).strip()

        if message == "DETECTED":
            status = "OBJECT DETECTED!"

        elif message == "CLEAR":
            status = "NO OBJECT DETECTED"

        # Read camera frame
        ret, frame = camera.read()

        if not ret:
            print("Camera Error!")
            break

        # Display detection status
        color = (0, 255, 0)

        if status == "OBJECT DETECTED!":
            color = (0, 0, 255)

        cv2.putText(
            frame,
            status,
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            color,
            2
        )

        # Show live video
        cv2.imshow("IR CAMERA SYSTEM", frame)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

except KeyboardInterrupt:
    print("System Stopped")

finally:
    camera.release()
    pico.close()
    cv2.destroyAllWindows()
    print("All Devices Closed")