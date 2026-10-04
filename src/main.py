# ---------------------------------------------------------------------------- #
#   Module:       split-arcade.py
#   Author:       eyus00
#   Description:  V5 Project - Split Arcade Drivetrain
# ---------------------------------------------------------------------------- #

from vex import *

# Brain and Controller
brain = Brain()
controller = Controller()

# Drive motors
left_drive_1 = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
left_drive_2 = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)
right_drive_1 = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)
right_drive_2 = Motor(Ports.PORT20, GearSetting.RATIO_18_1, True)


def drive_task():
    while True:
        # Get joystick inputs
        power = controller.axis3.position()
        turn = controller.axis1.position()

        # Calculate power for each side
        drive_left = power + turn
        drive_right = power - turn

        # Move the drive motors
        left_drive_1.spin(FORWARD, drive_left, PERCENT)
        left_drive_2.spin(FORWARD, drive_left, PERCENT)
        right_drive_1.spin(FORWARD, drive_right, PERCENT)
        right_drive_2.spin(FORWARD, drive_right, PERCENT)

        sleep(10)


# Run the driving code separately so the robot can drive while other code
# (like the intake, arm, or buttons) runs at the same time.
drive = Thread(drive_task)

