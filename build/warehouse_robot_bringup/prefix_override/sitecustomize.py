import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/manigandan/ros2_ws/install/warehouse_robot_bringup'
