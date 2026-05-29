cmake_minimum_required(VERSION 3.0.2)
project(mrobot_gazebo)

find_package(catkin REQUIRED COMPONENTS
  rospy
  std_msgs
  geometry_msgs
  sensor_msgs
  darknet_ros_msgs
)

catkin_package()

install(DIRECTORY launch urdf worlds config
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}
)

catkin_install_python(PROGRAMS
  scripts/listener_yolo.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
