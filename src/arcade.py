# Library imports
from vex import *

# Brain should be defined by default
brain=Brain()

# Define motors
motorLeftUp = Motor(Ports.PORT11, GearSetting.RATIO_18_1, True)
motorLeftDown = Motor(Ports.PORT20, GearSetting.RATIO_18_1, True)
motorRightUp = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
motorRightDown = Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)

# Define motor groups
left_drive = MotorGroup(motorLeftUp, motorLeftDown)
right_drive = MotorGroup(motorRightUp, motorRightDown)

# Define controller
controller = Controller()

# Define arcade mode
def arcade():
    while True:
            # Get joystick positions (Axis3 = Left Stick Y-axis, Axis1 = Right Stick X-axis)
            throttle = controller.axis3.position()
            turn = controller.axis1.position()
            
            # Calculate power for each side using Arcade Drive math
            left_power = throttle + turn
            right_power = throttle - turn
            
            # Apply velocity to motor groups
            left_drive.spin(FORWARD, left_power, PERCENT)
            right_drive.spin(FORWARD, right_power, PERCENT)
            
            # Short sleep to give time to other tasks and prevent CPU overload
            wait(20, MSEC)

drive = Thread(arcade)