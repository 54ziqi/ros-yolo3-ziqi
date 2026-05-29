cmake_minimum_required(VERSION 3.0.2)
project(mrobot_teleop)

find_package(catkin REQUIRED COMPONENTS
  rospy
  geometry_msgs
  sensor_msgs
)

catkin_package()

install(DIRECTORY launch/
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}/launch
)

install(DIRECTORY config/
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}/config
)

catkin_install_python(PROGRAMS
  scripts/mrobot_teleop_key.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
