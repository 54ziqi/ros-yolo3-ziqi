#!/usr/bin/env python

import sys
import termios
import tty
import rospy
from geometry_msgs.msg import Twist

move_bindings = {
    'w': (1, 0),
    's': (-1, 0),
    'a': (0, 1),
    'd': (0, -1),
}

speed_bindings = {
    'q': (1.1, 1.1),
    'e': (0.9, 0.9),
}

def get_key(settings):
    tty.setraw(sys.stdin.fileno())
    key = sys.stdin.read(1)
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return key

def main():
    settings = termios.tcgetattr(sys.stdin)

    rospy.init_node('mrobot_teleop_key', anonymous=False)

    speed = rospy.get_param('~speed', 0.2)
    turn = rospy.get_param('~turn_speed', 1.0)
    speed_limit = rospy.get_param('~speed_limit', 1.5)
    turn_limit = rospy.get_param('~turn_limit', 3.0)

    vel_pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)

    x = 0
    th = 0
    status = 0

    try:
        while not rospy.is_shutdown():
            key = get_key(settings)

            if key in move_bindings:
                x = move_bindings[key][0]
                th = move_bindings[key][1]
            elif key in speed_bindings:
                speed = min(speed_limit, speed * speed_bindings[key][0])
                turn = min(turn_limit, turn * speed_bindings[key][1])
                if speed < 0.01:
                    speed = 0.01
                if turn < 0.01:
                    turn = 0.01
            elif key == ' ':
                x = 0
                th = 0
            else:
                if key == '\x03':
                    break

            twist = Twist()
            twist.linear.x = x * speed
            twist.angular.z = th * turn
            vel_pub.publish(twist)

    except Exception as e:
        rospy.logerr(e)
    finally:
        twist = Twist()
        twist.linear.x = 0
        twist.angular.z = 0
        vel_pub.publish(twist)
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)

if __name__ == '__main__':
    main()
