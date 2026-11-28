import math
import time

from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import TwistStamped
from nav_msgs.msg import Odometry
import rclpy
from rclpy.node import Node
from tf_transformations import euler_from_quaternion


class SimpleYawObstacleAvoider(Node):
    def __init__(self):
        super().__init__('simple_yaw_obstacle_avoider')

        self.cmd_pub = self.create_publisher(TwistStamped, '/cmd_vel', 10)
        self.scan_sub = self.create_subscription(
            LaserScan, '/scan', self.scan_callback, 10
        )
        self.odom_sub = self.create_subscription(
            Odometry, '/odom', self.odom_callback, 10
        )

        self.state = "MOVE"

        self.front_threshold = 0.25
        self.linear_speed = 0.2
        self.angular_speed = 0.5

        self.current_yaw = 0.0
        self.target_yaw = 0.0
        self.yaw_tolerance = 0.05
        self.rotation_angle = math.pi / 6

        # 회전 방향 기록
        self.turn_history = []
        self.max_turn_history = 3

        # 후진 설정
        self.backup_speed = -0.1
        self.backup_duration = 1.5
        self.backup_start_time = None

        # 탈출 회전 설정
        self.escape_angle = math.pi / 2
        self.escape_direction = 1

    def odom_callback(self, msg: Odometry):
        q = msg.pose.pose.orientation
        quat = [q.x, q.y, q.z, q.w]
        _, _, self.current_yaw = euler_from_quaternion(quat)

    def scan_callback(self, scan: LaserScan):
        left_vals = [
            d for d in scan.ranges[:31] if math.isfinite(d)
        ]
        left_avg = sum(left_vals) / len(left_vals) if left_vals else 0.0

        right_vals = [
            d for d in scan.ranges[-30:] if math.isfinite(d)
        ]
        right_avg = sum(right_vals) / len(right_vals) if right_vals else 0.0

        front_vals = left_vals + right_vals
        front_min = min(front_vals) if front_vals else float('inf')

        ts = TwistStamped()

        if self.state == "MOVE":

            if front_min >= self.front_threshold:
                ts.twist.linear.x = self.linear_speed
                ts.twist.angular.z = 0.0

            else:
                turn_dir = 1 if left_avg > right_avg else -1

                self.turn_history.append(turn_dir)

                if len(self.turn_history) > self.max_turn_history:
                    self.turn_history.pop(0)

                if (len(self.turn_history) == 3 and self.turn_history[0] == self.turn_history[2]):
                    self.state = "ESCAPE"
                    self.escape_phase = "BACKUP"
                    self.backup_start_time = time.monotonic()
                    self.turn_history.clear()

                else:
                    self.state = "TURN"
                    self.target_yaw = self.normalize_angle(self.current_yaw + turn_dir * self.rotation_angle)

                    ts.twist.linear.x = 0.0
                    ts.twist.angular.z = self.angular_speed * turn_dir


        elif self.state == "TURN":

            angle_diff = self.normalize_angle(
                self.target_yaw - self.current_yaw
            )

            if abs(angle_diff) > self.yaw_tolerance:
                ts.twist.angular.z = (
                    self.angular_speed if angle_diff > 0
                    else -self.angular_speed
                )
            else:
                self.state = "MOVE"


        elif self.state == "ESCAPE":
            if self.escape_phase == "BACKUP":

                elapsed = time.monotonic() - self.backup_start_time

                if elapsed < self.backup_duration:
                    ts.twist.linear.x = self.backup_speed

                else:
                    self.escape_direction = (
                        1 if left_avg > right_avg else -1
                    )

                    self.target_yaw = self.normalize_angle(
                        self.current_yaw
                        + self.escape_direction * self.escape_angle
                    )

                    self.escape_phase = "TURN"

            elif self.escape_phase == "TURN":

                angle_diff = self.normalize_angle(
                    self.target_yaw - self.current_yaw
                )

                if abs(angle_diff) > self.yaw_tolerance:
                    ts.twist.angular.z = (
                        self.angular_speed if angle_diff > 0
                        else -self.angular_speed
                    )

                else:
                    self.state = "MOVE"
                    self.turn_history.clear()

        self.cmd_pub.publish(ts)

    def normalize_angle(self, angle):
        return math.atan2(math.sin(angle), math.cos(angle))


def main():
    rclpy.init()

    node = SimpleYawObstacleAvoider()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
