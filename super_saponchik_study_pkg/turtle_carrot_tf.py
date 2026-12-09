from math import cos, pi, sin

import rclpy
from geometry_msgs.msg import TransformStamped
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from turtlesim.msg import Pose


class TurtleCarrotTF(Node):
    def __init__(self):
        super().__init__('turtle_carrot_tf')
        self.broadcaster = TransformBroadcaster(self)
        self.started_at = self.get_clock().now()
        self.orbit_radius = 1.0
        self.orbit_period = 4.0
        self.subscription = self.create_subscription(
            Pose, '/turtle1/pose', self.publish_transforms, 10
        )

    def publish_transforms(self, pose):
        now = self.get_clock().now()
        elapsed = (now - self.started_at).nanoseconds / 1e9
        angle = 2.0 * pi * elapsed / self.orbit_period

        turtle = TransformStamped()
        turtle.header.stamp = now.to_msg()
        turtle.header.frame_id = 'world'
        turtle.child_frame_id = 'turtle1'
        turtle.transform.translation.x = float(pose.x)
        turtle.transform.translation.y = float(pose.y)
        turtle.transform.rotation.z = sin(pose.theta / 2.0)
        turtle.transform.rotation.w = cos(pose.theta / 2.0)

        carrot = TransformStamped()
        carrot.header.stamp = turtle.header.stamp
        carrot.header.frame_id = 'turtle1'
        carrot.child_frame_id = 'carrot'
        carrot.transform.translation.x = self.orbit_radius * cos(angle)
        carrot.transform.translation.y = self.orbit_radius * sin(angle)
        carrot.transform.rotation.w = 1.0

        self.broadcaster.sendTransform([turtle, carrot])


def main():
    rclpy.init()
    node = TurtleCarrotTF()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
