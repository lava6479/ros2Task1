import math

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import JointState
from geometry_msgs.msg import Point


class FKNode(Node):

    def __init__(self):
        super().__init__('fk_node')

        self.subscription = self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_callback,
            10
        )

        self.publisher_ = self.create_publisher(
            Point,
            '/end_effector_position',
            10
        )

        self.d1 = 1.0
        self.a2 = 1.0
        self.a3 = 0.5

        self.get_logger().info('FK Node Started')

    def joint_callback(self, msg):

        theta1, theta2, theta3 = msg.position

        x = (
            self.a2 * math.cos(theta1 + theta2) +
            self.a3 * math.cos(theta1 + theta2 + theta3)
        )

        y = (
            self.a2 * math.sin(theta1 + theta2) +
            self.a3 * math.sin(theta1 + theta2 + theta3)
        )

        z = self.d1

        point = Point()
        point.x = x
        point.y = y
        point.z = z

        self.publisher_.publish(point)


def main(args=None):

    rclpy.init(args=args)

    node = FKNode()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
