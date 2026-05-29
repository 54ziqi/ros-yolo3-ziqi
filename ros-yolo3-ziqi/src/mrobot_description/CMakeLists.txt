cmake_minimum_required(VERSION 3.0.2)
project(mrobot_description)

find_package(catkin REQUIRED COMPONENTS
  urdf
  xacro
)

catkin_package()

install(DIRECTORY urdf launch meshes config
  DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION}
)
