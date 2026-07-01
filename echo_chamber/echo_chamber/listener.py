#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class subscriber(Node):

    def __init__(self):
        super().__init__("listener")
        self.take_num_ = self.create_subscription(Float32,
          "/random_number", self.callback, 10)

    def callback(self, msg:Float32):
        self.get_logger().info("Received :" + 
        str(msg.data)+ " Multiplied value :" + 
        str(msg.data*2))

def main(args=None):
    rclpy.init(args=args)
    node = subscriber()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()