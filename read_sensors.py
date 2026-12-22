import time

import adafruit_vl53l0x
import board
import busio
import digitalio

# One XSHUT pin per sensor. Leave empty if you only have one sensor.
XSHUT_PINS = [board.D5] #[board.D5]   # header pin 29

i2c = busio.I2C(board.SCL, board.SDA)

if not XSHUT_PINS:
    sensors = [adafruit_vl53l0x.VL53L0X(i2c)]
else:
    # All sensors start at address 0x29, so turn them all off
    # and then wake them up one by one to give each a new address.
    xshuts = []
    for pin in XSHUT_PINS:
        x = digitalio.DigitalInOut(pin)
        x.switch_to_output(value=False)
        xshuts.append(x)
    time.sleep(0.01)

    sensors = []
    for i, x in enumerate(xshuts):
        x.value = True
        time.sleep(0.01)
        sensor = adafruit_vl53l0x.VL53L0X(i2c)
        sensor.set_address(0x29 + i) #I just changed it ot 0x29 just for now it shouls be 30
        sensors.append(sensor)

try:
    while True:
        print("   ".join(f"sensor {i}: {s.range:4d} mm" for i, s in enumerate(sensors)))
        time.sleep(0.1)
except KeyboardInterrupt:
    pass
