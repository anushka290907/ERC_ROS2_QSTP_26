#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class publisher(Node):

    def __init__(self):
        super().__init__("publisher")
        self.send_num_ = self.create_publisher(Float32, "/random_number", 10)
        self.timer = self.create_timer(1.0, self.callback)
        self.get_logger().info("Talker node has begun")

    def callback(self):
        msg = Float32()
        msg.data = random.uniform(0.0, 100.0)
        self.get_logger().info(str(msg))
        self.send_num_.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = publisher()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()