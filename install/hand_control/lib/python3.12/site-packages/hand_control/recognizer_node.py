"""recognizer_node

Owner: Jack Tepper
Publishes:

> Currently just the skeleton <
"""

import rclpy
from rclpy.node import Node

class RecognizerNode(Node):

    def __init__(self):
        super().__init__('recognizer_node')

def main(args=None):
    rclpy.init(args=args)
    node = RecognizerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()

if __name__ == '__main__':
    main()