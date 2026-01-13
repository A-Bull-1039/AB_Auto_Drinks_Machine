import time
from adafruit_motorkit import MotorKit

class PumpController:
    def __init__(self):
        self.kit = MotorKit(address=0x60)

        self.pumps = {
            1: self.kit.motor1,
            2: self.kit.motor2,
            3: self.kit.motor3,
            4: self.kit.motor4,
        }

        # ml per second (calibrate once)
        self.calibration = {
            1: 20,
            2: 20,
            3: 18,
            4: 19,
        }

    def pour_spirit(self, pump_id, amount_ml):
        motor = self.pumps[pump_id]
        duration = amount_ml / self.calibration[pump_id]

        motor.throttle = 1.0
        time.sleep(duration)
        motor.throttle = 0

    def emergency_stop(self):
        for motor in self.pumps.values():
            motor.throttle = 0
