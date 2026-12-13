import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class OverflowListener(Node):
    def __init__(self):
        super().__init__('overflow_listener')
        self.subscription = self.create_subscription(
            Int32, 'overflow', self.on_overflow, 10
        )

    def on_overflow(self, message):
        self.get_logger().warning(f'Переполнение: получено {message.data}')


def main():
    rclpy.init()
    node = OverflowListener()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
