import os
import time
from adafruit_motorkit import MotorKit
kit = MotorKit()

def dc_motor_test(motor):
    kit.motor.throttle = 1.0
    time.sleep(0.5)
    kit.motor.throttle = 0
    time.sleep(0.5)
    kit.motor.throttle = -1.0
    time.sleep(0.5)
    kit.motor.throttle = 0