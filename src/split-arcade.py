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

# Define motors
motorLeftUp = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)
motorLeftDown = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True)
motorRightUp = Motor(Ports.PORT20, GearSetting.RATIO_18_1, False)  
motorRightDown = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False) 

# Define motor groups
rights = MotorGroup(motorRightUp, motorRightDown)
lefts = MotorGroup(motorLeftUp, motorLeftDown)

current_brake_mode = BRAKE
lefts.set_stopping(current_brake_mode)
rights.set_stopping(current_brake_mode) 
def changebreak():
    global current_brake_mode
    if current_brake_mode == BRAKE:
        current_brake_mode = COAST
    elif current_brake_mode == COAST:
        current_brake_mode = HOLD
    else:
        current_brake_mode = BRAKE
    
    lefts.set_stopping(current_brake_mode)
    rights.set_stopping(current_brake_mode)
    
    controller.screen.clear_line(1)
    controller.screen.set_cursor(1, 1)

button_was_pressed = False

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
        lefts.spin(FORWARD, drive_left, PERCENT)
        rights.spin(FORWARD, drive_right, PERCENT)

        # Brief pause to keep CPU usage low
        sleep(10)

# Start drive control in a background thread
drive = Thread(drive_task)