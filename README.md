# VL53L0X Laser Distance Sensor on the Jetson

Read one or more VL53L0X sensors directly from the Jetson's 40-pin header over I2C.

## 1. Wiring

| VL53L0X | Jetson pin          |
|---------|---------------------|
| VIN     | 1 (3.3 V)           |
| GND     | 6                   |
| SDA     | 3                   |
| SCL     | 5                   |
| XSHUT   | 29, 31, ... (one per sensor) |

All sensors share VIN, GND, SDA and SCL. Each sensor gets its own XSHUT pin.
With only one sensor, XSHUT can stay unconnected.

Use 3.3 V, not 5 V.

## 2. Software

```bash
sudo apt install i2c-tools python3-pip
pip3 install adafruit-blinka adafruit-circuitpython-vl53l0x
sudo usermod -aG i2c,gpio $USER    # then log out and back in
```

Check that the sensor is found (`29` should show up):

```bash
sudo i2cdetect -y -r 7    # Orin Nano: bus 7, old Jetson Nano: bus 1
```

With several sensors connected, `i2cdetect` only shows one `29`, since they all
start at the same address. The script gives each one its own address
(0x30, 0x31, ...).

## 3. Run

Set `XSHUT_PINS` in `read_sensors.py` to the pins you used (one per sensor,
or `[]` for a single sensor), then:

```bash
python3 read_sensors.py
```

```
sensor 0:  123 mm   sensor 1:  456 mm
```

If a sensor is not found, check that its XSHUT pin works as a GPIO. Some pins
have to be enabled first with `sudo /opt/nvidia/jetson-io/jetson-io.py`.
