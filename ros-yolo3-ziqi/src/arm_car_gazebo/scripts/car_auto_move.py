#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rospy
from darknet_ros_msgs.msg import BoundingBoxes
from geometry_msgs.msg import Twist


class CarAutoMove:

    def __init__(self):
        rospy.init_node('car_auto_move', anonymous=True)

        self.cmd_vel_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)

        self.image_width = 640
        self.image_center_x = self.image_width / 2.0
        self.linear_speed = 0.3
        self.angular_speed = 0.5

        rospy.Subscriber('/darknet_ros/bounding_boxes', BoundingBoxes, self.callback)
        rospy.loginfo("CarAutoMove node started, waiting for bounding boxes...")

    def callback(self, data):
        twist = Twist()
        person_detected = False
        target_xmin = 0
        target_xmax = 0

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

            twist.linear.x = self.linear_speed

            if target_center_x < self.image_center_x - 50:
                twist.angular.z = self.angular_speed
                rospy.loginfo("Person on the left, turning left")
            elif target_center_x > self.image_center_x + 50:
                twist.angular.z = -self.angular_speed
                rospy.loginfo("Person on the right, turning right")
            else:
                twist.angular.z = 0.0
                rospy.loginfo("Person centered, moving forward")
        else:
            twist.linear.x = 0.0
            twist.angular.z = 0.0
            rospy.loginfo("No person detected, stopping")

        self.cmd_vel_pub.publish(twist)


if __name__ == '__main__':
    try:
        node = CarAutoMove()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass
