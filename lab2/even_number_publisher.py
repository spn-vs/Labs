import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32


class EvenNumberPublisher(Node):
    def __init__(self):
        super().__init__('even_pub')
        self.number = 0
        self.numbers = self.create_publisher(Int32, 'even_numbers', 10)
        self.overflow = self.create_publisher(Int32, 'overflow', 10)
        self.timer = self.create_timer(0.1, self.publish_number)

    def publish_number(self):
        self.numbers.publish(Int32(data=self.number))
        self.number += 2
        if self.number == 100:
            self.overflow.publish(Int32(data=self.number))
            self.number = 0


def main():
    rclpy.init()
    node = EvenNumberPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
