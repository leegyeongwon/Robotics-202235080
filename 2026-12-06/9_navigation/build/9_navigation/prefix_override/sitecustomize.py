import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/edu47/robot_navigation/colcon_ws/src/9_navigation/install/9_navigation'
