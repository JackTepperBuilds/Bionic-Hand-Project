"""camera_node

Owner: Jack Tepper
Publishes:

> Currently just the skeleton <
"""

# ROS imports
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image

# Packages frame as a ROS 'Image'
from cv_bridge import CvBridge

# Camera imports
import cv2 as cv

class CameraNode(Node):

    def __init__(self):
        super().__init__('camera_node')

        # The Jetson sets the format to something other than RGB or BGR so the
        # only way to fix it is to use the GStream pipeline
        pipeline = (
            "nvarguscamerasrc ! video/x-raw(memory:NVMM), width=640,"
            "height=480, format=(string)NV12, framerate=(fraction)20/1 !"
            "nvvidconv ! video/x-raw, format=(string)BGRx ! videoconvert !" 
            "video/x-raw, format=(string)BGR ! appsink"
        )

        # Setup camera with OpenCV since Jetson doesnt recognize raspberry pi 
        # camera library
        self.cap = cv.VideoCapture(pipeline, cv.CAP_GSTREAMER)
        self.bridge = CvBridge()

        self.image_publish = self.create_publisher(Image, '/image_frame', 10) 

        # Callback that captures frames at 30 FPS
        self.timer = self.create_timer(1.0/30.0, self.image_callback)

    # Package the frame to a ros message
    def image_callback(self):
        ret, frame = self.cap.read()

        if not ret or frame is None:
            self.get_logger().warning("Frame not captured", once = True)
            return 

        frame = cv.flip(frame, 0)
        cv.imshow('Live Feed', frame)

        # Cannot break because of spin() so ROS shutdown
        if cv.waitKey(1) & 0xFF == ord('q'):
            rclpy.shutdown()

        # Automatically fills 'Image' message except timestamp
        image = self.bridge.cv2_to_imgmsg(frame, encoding = 'bgr8')
        image.header.stamp = self.get_clock().now().to_msg()
        self.image_publish.publish(image)
        self.get_logger().info("Frame published", once = True)

def main(args=None):
    rclpy.init(args=args)
    node = CameraNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.cap.release()
        cv.destroyAllWindows()
        node.destroy_node()
        rclpy.try_shutdown()

if __name__ == '__main__':
    main()
