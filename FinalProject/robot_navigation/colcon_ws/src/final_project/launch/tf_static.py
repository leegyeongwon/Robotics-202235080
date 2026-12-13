import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros.static_transform_broadcaster import StaticTransformBroadcaster


class StaticFramePublisher(Node):
    def __init__(self):
        super().__init__('static_tf_broadcaster')
        self.broadcaster = StaticTransformBroadcaster(self)

        now = self.get_clock().now().to_msg()

        # 1) base_footprint -> base_link (스펙: 0, 0, 3.25 [cm -> m])
        tf_base = TransformStamped()
        tf_base.header.stamp = now
        tf_base.header.frame_id = 'base_footprint'
        tf_base.child_frame_id = 'base_link'

        tf_base.transform.translation.x = 0.0
        tf_base.transform.translation.y = 0.0
        tf_base.transform.translation.z = 0.0325

        tf_base.transform.rotation.x = 0.0
        tf_base.transform.rotation.y = 0.0
        tf_base.transform.rotation.z = 0.0
        tf_base.transform.rotation.w = 1.0

        # 2) base_link -> base_scan (스펙: 6.4, 0, 6.42 [cm -> m])
        tf_scan = TransformStamped()
        tf_scan.header.stamp = now
        tf_scan.header.frame_id = 'base_link'
        tf_scan.child_frame_id = 'base_scan'

        tf_scan.transform.translation.x = 0.064
        tf_scan.transform.translation.y = 0.0
        tf_scan.transform.translation.z = 0.0642
        
        tf_scan.transform.rotation.x = 0.0
        tf_scan.transform.rotation.y = 0.0
        tf_scan.transform.rotation.z = 0.0
        tf_scan.transform.rotation.w = 1.0

        self.broadcaster.sendTransform([tf_base, tf_scan])


def main():
    rclpy.init()
    node = StaticFramePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()