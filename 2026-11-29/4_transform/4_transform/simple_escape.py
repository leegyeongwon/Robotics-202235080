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
        self.scan_sub = self.create_subscription(LaserScan, '/scan', self.scan_callback, 10)
        self.odom_sub = self.create_subscription(Odometry, '/odom', self.odom_callback, 10)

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
        # 왼쪽 30도 거리 장애물까지의 거리값과 그 평균
        left_vals = [d for d in scan.ranges[:31] if math.isfinite(d)]
        left_avg = sum(left_vals) / len(left_vals) if left_vals else 0.0

        # 오른쪽 30도 장애물까지의 거리값과 그 평균
        right_vals = [d for d in scan.ranges[-30:] if math.isfinite(d)]
        right_avg = sum(right_vals) / len(right_vals) if right_vals else 0.0

        # 가장 가까운 거리 추출
        front_vals = left_vals + right_vals
        front_min = min(front_vals) if front_vals else float('inf')

        ts = TwistStamped()

        if self.state == "MOVE":

            # 임계값보다 멀다면 그대로 직진
            if front_min >= self.front_threshold:
                ts.twist.linear.x = self.linear_speed
                ts.twist.angular.z = 0.0

            # 임계값보다 가까우면 돌기 (공간이 많은 방향으로)
            else:
                turn_dir = 1 if left_avg > right_avg else -1

                # 어느 방향으로 돌았는지 히스토리에 기록
                self.turn_history.append(turn_dir)

                # 데이터가 버퍼 크기를 넘어가면 삭제
                if len(self.turn_history) > self.max_turn_history:
                    self.turn_history.pop(0)

                # 인덱스 0과 2번이 같으면 (왼오왼 혹은 오왼오) 탈출, 아니면 단순 회전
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


        # 단순 회전. 방향은 공간이 넓은 쪽으로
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


        # 탈출 상태
        elif self.state == "ESCAPE":
            # 후진
            if self.escape_phase == "BACKUP":

                elapsed = time.monotonic() - self.backup_start_time

                # 1.5초간 후진
                if elapsed < self.backup_duration:
                    ts.twist.linear.x = self.backup_speed

                # 후진 완료 후 방향 설정 및 회전 준비
                else:
                    self.escape_direction = (
                        1 if left_avg > right_avg else -1
                    )

                    self.target_yaw = self.normalize_angle(
                        self.current_yaw
                        + self.escape_direction * self.escape_angle
                    )

                    self.escape_phase = "ESCAPE_TURN"

            # 회전 (TURN과 같은 로직)
            elif self.escape_phase == "ESCAPE_TURN":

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
