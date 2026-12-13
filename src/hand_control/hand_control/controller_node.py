"""controller_node

Owner: Jack Tepper
Publishes:

> Currently just the skeleton <
"""

import rclpy
from rclpy.node import Node

class ControllerNode(Node):

    def __init__(self):
        super().__init__('controller_node')

def main(args=None):
    rclpy.init(args=args)
    node = ControllerNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()

if __name__ == '__main__':
    main()