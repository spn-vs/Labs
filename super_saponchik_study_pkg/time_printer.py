from time import strftime

import rclpy
from rclpy.node import Node


class TimePrinter(Node):
    def __init__(self):
        super().__init__('time_printer')
        self.timer = self.create_timer(5.0, self.print_time)

    def print_time(self):
        self.get_logger().info(f'Текущее время: {strftime("%H:%M:%S")}')


def main():
    rclpy.init()
    node = TimePrinter()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
