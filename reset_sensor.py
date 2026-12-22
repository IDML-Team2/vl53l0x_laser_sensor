import time

import board
import digitalio

xshut = digitalio.DigitalInOut(board.D5)   # header pin 29

xshut.switch_to_output(value=False)   # sensor off
time.sleep(0.01)
xshut.value = True                    # sensor on, back at 0x29
time.sleep(0.01)
