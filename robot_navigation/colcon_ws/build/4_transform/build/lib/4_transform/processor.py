import math
from sensor_msgs.msg import LaserScan
import rclpy
from rclpy.node import Node
from tf2_geometry_msgs import PointStamped
import tf2_ros


class Processor(Node):
    def __init__(self):
        super().__init__('simple_obstacle_avoider')

        self.scan_sub = self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)

        self.tf_buffer = tf2_ros.Buffer()
        self.tf_listener = tf2_ros.TransformListener(self.tf_buffer, self)

        self.transformed_x = 0
        self.transformed_y = 0
        self.transformed_z = 0



    def scan_callback(self, scan: LaserScan):
        point = PointStamped()
        point.header.frame_id = 'hello_base_link'
        point.header.stamp = rclpy.time.Time()
        point.point.x = 0.0
        point.point.y = 0.0
        point.point.z = 0.0

        try:
            transformed = self.tf_buffer.transform(point, 'hello_laser')

            self.transformed_x = transformed.point.x
            self.transformed_y = transformed.point.y
            self.transformed_z = transformed.point.z

        except Exception as e:
            self.get_logger().warn(f"warn. exception")



        coordinates = []
        angle = scan.angle_min
        for distance in scan.ranges:
            if distance != math.inf:
                coordinates.append((distance * math.cos(angle) - self.transformed_x, distance * math.sin(angle) - self.transformed_y))
            angle += scan.angle_increment



        for i in range(len(coordinates)):
            self.get_logger().info(f"point {i}: {coordinates[i]}")
        # self.get_logger().info(f"{coordinates}")
        self.get_logger().info("-------------------\n")



def main():
    rclpy.init()
    node = Processor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
