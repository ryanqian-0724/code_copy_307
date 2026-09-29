# Library imports
from vex import *

# Brain should be defined by default
brain=Brain()

# Define motors
left_up_motor = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
left_down_motor = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)
right_up_motor = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)
right_down_motor = Motor(Ports.PORT20, GearSetting.RATIO_18_1, True)

# Define motor groups
left_drive = MotorGroup(left_up_motor, left_down_motor)
right_drive = MotorGroup(right_up_motor, right_down_motor)

# Define controller
controller = Controller()

# Define arcade mode
def arcade():
    while True:
            # Get joystick positions (Axis3 = Left Stick Y-axis, Axis4 = Left Stick X-axis)
            throttle = controller.axis3.position()
            turn = controller.axis4.position()
            
            # Calculate power for each side using Arcade Drive math
            left_power = throttle + turn
            right_power = throttle - turn
            
            # Apply velocity to motor groups
            left_drive.spin(FORWARD, left_power, PERCENT)
            right_drive.spin(FORWARD, right_power, PERCENT)
            
            # Short sleep to give time to other tasks and prevent CPU overload
            wait(20, MSEC)

arcade()