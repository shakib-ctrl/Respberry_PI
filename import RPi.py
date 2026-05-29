import RPi.GPIO as GPIO
import time

sensor = 17

GPIO.setmode(GPIO.BCM)
GPIO.setup(sensor, GPIO.IN)

try:
    while True:
        if GPIO.input(sensor) == 0:
            print("Light Detected")
        else:
            print("Dark")
        time.sleep(1)

except KeyboardInterrupt:
    GPIO.cleanup()
    