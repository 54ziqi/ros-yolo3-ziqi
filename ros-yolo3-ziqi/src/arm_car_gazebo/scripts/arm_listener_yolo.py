#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rospy
from darknet_ros_msgs.msg import BoundingBoxes
from geometry_msgs.msg import Twist
from std_msgs.msg import Float64


class ArmListenerYolo:

    def __init__(self):
        rospy.init_node('arm_listener_yolo', anonymous=True)

        self.cmd_vel_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
        self.joint1_pub = rospy.Publisher('/arm/joint1_position_controller/command', Float64, queue_size=10)
        self.joint2_pub = rospy.Publisher('/arm/joint2_position_controller/command', Float64, queue_size=10)
        self.joint3_pub = rospy.Publisher('/arm/joint3_position_controller/command', Float64, queue_size=10)

        self.joint1_default = 0.0
        self.joint2_default = 0.0
        self.joint3_default = 0.0

        self.joint1_grasp = 1.0
        self.joint2_grasp = -0.5
        self.joint3_grasp = 0.8

        rospy.Subscriber('/darknet_ros/bounding_boxes', BoundingBoxes, self.callback)
        rospy.loginfo("ArmListenerYolo node started, waiting for bounding boxes...")

    def callback(self, data):
        twist = Twist()
        person_detected = False
        target_xmin = 0
        target_xmax = 0
        image_center_x = 320

        for box in data.bounding_boxes:
            if box.Class == 'person':
                person_detected = True
                target_xmin = box.xmin
                target_xmax = box.xmax
                rospy.loginfo("Detected person: probability=%.2f, xmin=%d, xmax=%d",
                              box.probability, box.xmin, box.xmax)
                break

        if person_detected:
            target_center_x = (target_xmin + target_xmax) / 2.0
            offset = (target_center_x - image_center_x) / image_center_x

            twist.linear.x = 0.3
            twist.angular.z = -offset * 0.5

            self.joint1_pub.publish(Float64(self.joint1_grasp * (1.0 + offset)))
            self.joint2_pub.publish(Float64(self.joint2_grasp))
            self.joint3_pub.publish(Float64(self.joint3_grasp))

            rospy.loginfo("Moving towards person: linear.x=%.2f, angular.z=%.2f", twist.linear.x, twist.angular.z)
        else:
            twist.linear.x = 0.0
            twist.angular.z = 0.0

            self.joint1_pub.publish(Float64(self.joint1_default))
            self.joint2_pub.publish(Float64(self.joint2_default))
            self.joint3_pub.publish(Float64(self.joint3_default))

            rospy.loginfo("No person detected, stopping and resetting arm")

        self.cmd_vel_pub.publish(twist)


if __name__ == '__main__':
    try:
        node = ArmListenerYolo()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass
