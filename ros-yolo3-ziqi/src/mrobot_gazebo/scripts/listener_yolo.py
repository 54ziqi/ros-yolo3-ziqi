#!/usr/bin/env python
# -*- coding: utf-8 -*-

import rospy
from darknet_ros_msgs.msg import BoundingBoxes


class YoloListener:

    def __init__(self):
        rospy.init_node('listener_yolo', anonymous=True)
        rospy.Subscriber('/darknet_ros/bounding_boxes', BoundingBoxes, self.callback)
        rospy.loginfo("YoloListener node started, waiting for bounding boxes...")

    def callback(self, data):
        for box in data.bounding_boxes:
            rospy.loginfo("Detected: %s, probability: %.2f, xmin: %d, ymin: %d, xmax: %d, ymax: %d",
                          box.Class, box.probability, box.xmin, box.ymin, box.xmax, box.ymax)


if __name__ == '__main__':
    try:
        listener = YoloListener()
        rospy.spin()
    except rospy.ROSInterruptException:
        pass
