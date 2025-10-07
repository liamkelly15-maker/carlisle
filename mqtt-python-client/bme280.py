#!/usr/bin/python3
import board
import time
#note this library is for the "adafruit" bme280 - 
from adafruit_bme280 import basic as adafruit_bme280

# Create library object using our Bus I2C port
i2c = board.I2C()
bme280 = adafruit_bme280.Adafruit_BME280_I2C(i2c, 0x77)
# Some BME280 sensors are strapped for 0x76 address.  Change 0x77 to 0x76 above
# If an error occurs saying no device found at 0x77
print("Temperature: %0.1f C" % bme280.temperature)
print("Humidity: %0.1f %%" % bme280.humidity)
print("Pressure: %0.1f hPa" % bme280.pressure)