import random

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import JointState
from std_msgs.msg import Bool
from std_srvs.srv import SetBool


class MockPublisher(Node):

    def __init__(self):
        super().__init__('mock_publisher')

        self.publisher_ = self.create_publisher(
            JointState,
            '/joint_states',
            10
        )

        self.recording_pub = self.create_publisher(
            Bool,
            '/leader/recording',
            10
        )

        self.srv = self.create_service(
            SetBool,
            '/set_recording',
            self.recording_callback
        )

        self.recording = False
        self.timer = self.create_timer(0.1, self.publish_joint_states)
        self.get_logger().info('Mock Publisher Started')

    def recording_callback(self, request, response):

        self.recording = request.data

        msg = Bool()
        msg.data = self.recording
        self.recording_pub.publish(msg)

        response.success = True
        response.message = f"Recording set to {self.recording}"

        self.get_logger().info(response.message)

        return response

    def publish_joint_states(self):

        msg = JointState()

        msg.name = ['joint1', 'joint2', 'joint3']

        theta1 = random.uniform(-3.14, 3.14)
        theta2 = random.uniform(-1.57, 1.57)
        theta3 = random.uniform(-1.57, 1.57)

        msg.position = [theta1, theta2, theta3]

        self.publisher_.publish(msg)

        rec_msg = Bool()
        rec_msg.data = self.recording
        self.recording_pub.publish(rec_msg)


def main(args=None):

    rclpy.init(args=args)

    node = MockPublisher()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
