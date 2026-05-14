import json
import os
from datetime import datetime

import rclpy
from rclpy.node import Node

from sensor_msgs.msg import JointState
from geometry_msgs.msg import Point
from std_msgs.msg import Bool


class DataCollector(Node):

    def __init__(self):
        super().__init__('data_collector')

        self.recording = False

        self.current_joint_states = None
        self.current_ee_position = None

        self.episode_data = []

        self.create_subscription(
            JointState,
            '/joint_states',
            self.joint_callback,
            10
        )

        self.create_subscription(Point,'/end_effector_position',self.ee_callback,10)

        self.create_subscription(Bool,'/leader/recording',self.recording_callback,10)

        self.get_logger().info('Data Collector Started')

    def joint_callback(self, msg):

        self.current_joint_states = list(msg.position)

        self.try_record()

    def ee_callback(self, msg):

        self.current_ee_position = [msg.x, msg.y, msg.z]

        self.try_record()

    def recording_callback(self, msg):

        previous_state = self.recording
        self.recording = msg.data

        if previous_state and not self.recording:
            self.save_episode()

        if not previous_state and self.recording:
            self.get_logger().info('Started Recording')
            self.episode_data = []

    def try_record(self):

        if not self.recording:
            return

        if self.current_joint_states is None:
            return

        if self.current_ee_position is None:
            return

        sample = {
            "joint_states": self.current_joint_states,
            "ee_position": self.current_ee_position
        }

        self.episode_data.append(sample)

    def save_episode(self):

        os.makedirs('episodes', exist_ok=True)

        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

        filename = f'episodes/episode_{timestamp}.json'

        with open(filename, 'w') as f:
            json.dump(self.episode_data, f, indent=4)

        self.get_logger().info(
            f'Saved episode with {len(self.episode_data)} samples to {filename}'
        )


def main(args=None):

    rclpy.init(args=args)

    node = DataCollector()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
