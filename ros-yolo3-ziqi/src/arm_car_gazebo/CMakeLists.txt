cmake_minimum_required(VERSION 3.0.2)
project(arm_car_gazebo)

find_package(catkin REQUIRED COMPONENTS
  rospy
  std_msgs
  geometry_msgs
  sensor_msgs
  darknet_ros_msgs
  control_msgs
  trajectory_msgs
)

catkin_package()

install(DIRECTORY launch config
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}
)

catkin_install_python(PROGRAMS
  scripts/arm_listener_yolo.py
  scripts/car_auto_move.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
