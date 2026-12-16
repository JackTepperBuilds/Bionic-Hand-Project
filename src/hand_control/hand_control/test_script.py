import busio
import board
import time
from adafruit_pca9685 import PCA9685
from adafruit_motor import servo

class TestJoints():
    def __init__(self):
        i2c = busio.I2C(board.SCL, board.SDA)
        pca = PCA9685(i2c)
        pca.frequency = 50

        # 'TP' is 'top pointer', 'MP' is 'middle pointer' etc... 
    self.joints = {
        "TP": ,
        "MP": ,
        "BP": ,
        "TM": ,
        "MM": ,
        "BM": ,
        "TR": ,
        "MR": ,
        "BR": ,
        "TP": ,
        "MP": ,
        "BP": ,
        "TT": ,
        "MT": ,
        "BT": ,
        "Wrist":  
    }

    def test_joints(self):
    