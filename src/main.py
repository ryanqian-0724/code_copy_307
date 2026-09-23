# ---------------------------------------------------------------------------- #
#                                                                              #
#   Module:       split-arcade.py                                                      #
#   Author:       eyus00                                                      #
#   Description:  V5 Project  Split Arcade Drivetrain               #
#                                                                              #
# ---------------------------------------------------------------------------- #

from vex import *

# Brain and Controller setup
brain = Brain()
controller = Controller()

# Drive motors
# Adjust port numbers and True/False settings to match your physical robot
left_drive_1 = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
left_drive_2 = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)
right_drive_1 = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)
right_drive_2 = Motor(Ports.PORT20, GearSetting.RATIO_18_1, True)

def drive_task():
    # Deadband threshold to stop joystick drift
    deadband = 15

    # Main driver control loop
    while True:
        # Split Arcade Inputs:
        # Axis 3 = Left stick Up/Down (Forward / Reverse)
        # Axis 1 = Right stick Left/Right (Turning)
        power = controller.axis3.position()
        turn = controller.axis1.position()

        # Ignore tiny joystick drift near zero
        if abs(power) < deadband:
            power = 0
        if abs(turn) < deadband:
            turn = 0

        # Calculate motor power for each side
        drive_left = power + turn
        drive_right = power - turn

        # Apply calculated speeds to drivetrain motors
        left_drive_1.spin(FORWARD, drive_left, PERCENT)
        left_drive_2.spin(FORWARD, drive_left, PERCENT)
        right_drive_1.spin(FORWARD, drive_right, PERCENT)
        right_drive_2.spin(FORWARD, drive_right, PERCENT)

        # Brief pause to keep CPU usage low
        sleep(10)

# Start drive control in a background thread
drive = Thread(drive_task)