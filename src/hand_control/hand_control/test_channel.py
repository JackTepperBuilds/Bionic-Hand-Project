import busio
import board
import time
from adafruit_pca9685 import PCA9685
from adafruit_motor import servo

class TestChannel():
    def __init__(self):
        i2c = busio.I2C(board.SCL, board.SDA)

        # Working with two servo drivers requires setting them to different 
        # addresses
        self.pca1 = PCA9685(i2c, address = 0x40)
        self.pca1.frequency = 50

    # Loop that moves each joint and checks their respective driver
    def joint_channel(self):
        for channel in range(0, 16, 1):
            servo.Servo(self.pca1.channels[channel], min_pulse = 500, max_pulse = 2500).angle = 60
            print(f"Moved joint using channel #{channel}")
            time.sleep(0.01)
            servo.Servo(self.pca1.channels[channel], min_pulse = 500, max_pulse = 2500).angle = -60
            time.sleep(0.01)
