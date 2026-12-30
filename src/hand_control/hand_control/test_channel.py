import busio
import board
import time
from adafruit_pca9685 import PCA9685
from adafruit_motor import servo
from adafruit_extended_bus import ExtendedI2C as I2C

class TestChannel():
    def __init__(self):
        bus7 = I2C(7)
        bus1 = I2C(1)

        # Working with two servo drivers requires setting them to different 
        # addresses
        self.pca1 = PCA9685(bus7, address = 0x40)
        self.pca2 = PCA9685(bus1, address = 0x41)

        self.pca1.frequency = 50
        self.pca2.frequency = 50

    # Loop that moves each joint and checks their respective driver channel
    def joint_channel(self):
        for channel in range(0, 9, 1):
            servo.Servo(self.pca2.channels[channel], min_pulse = 500, max_pulse = 2500).angle = 0
            time.sleep(4)
            print(f"Moved joint using channel #{channel}")
            servo.Servo(self.pca2.channels[channel], min_pulse = 500, max_pulse = 2500).angle = 180
            time.sleep(4)
            servo.Servo(self.pca2.channels[channel], min_pulse = 500, max_pulse = 2500).angle = 90

def main():
    test = TestChannel()
    test.joint_channel()

if __name__ == "__main__":
    main()
