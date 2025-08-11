import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/mr_dynamo/myROS2_ws/install/my_robot_controller'
