"""camera_node

Owner: Jack Tepper
Publishes:

> Currently just the skeleton <
"""

# ROS imports
import rclpy
from rclpy.node import Node
from sensor_msg.msg import Image

# Packages frame as a ROS 'Image'
from cv_bridge import CvBridge

# Camera imports
import cv2 as cv 
from picamera2 import Picamera2
from libcamera import Transform
from decimal import Decimal

WIDTH = 640
HEIGHT = 480

class CameraNode(Node):

    def __init__(self):
        super().__init__('camera_node')

        # For the raspberry pi cam RGB888 is actually BGR...
        self.picam = Picamera2()
        config = self.picam.create_preview_configuration({
            'size': (WIDTH, HEIGHT), 'format': 'RGB888'}, 
            transform = Transform(hflip = True))
        self.picam.configure(config)
        self.picam.start()

def main(args=None):
    rclpy.init(args=args)
    node = CameraNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()

if __name__ == '__main__':
    main()
