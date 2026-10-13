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

# Motors
motorLeftUp = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True)
motorLeftDown = Motor(Ports.PORT11, GearSetting.RATIO_18_1, True)
motorRightUp = Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)
motorRightDown = Motor(Ports.PORT20, GearSetting.RATIO_18_1, False)

# Motor groups
lefts = MotorGroup(motorLeftUp, motorLeftDown)
rights = MotorGroup(motorRightUp, motorRightDown)

# Brake mode
current_brake_mode = COAST
lefts.set_stopping(current_brake_mode)
rights.set_stopping(current_brake_mode)

buttonLeft_was_pressed = False
deadband = 0

def changebrake():
    global current_brake_mode
    global buttonLeft_was_pressed
    while True:
        if controller.buttonLeft.pressing():
            if not buttonLeft_was_pressed:
                if current_brake_mode == BRAKE:
                    current_brake_mode = COAST
                elif current_brake_mode == COAST:
                    current_brake_mode = HOLD
                else:
                    current_brake_mode = BRAKE

                lefts.set_stopping(current_brake_mode)
                rights.set_stopping(current_brake_mode)
                buttonLeft_was_pressed = True
        else:
            buttonLeft_was_pressed = False

        wait(20, MSEC)  # Short sleep to give time to other tasks and prevent CPU overload


def split_arcade():
    while True:
        global deadband

        power = controller.axis3.position()
        turn = controller.axis1.position()

        # Ignore tiny joystick drift near zero
        if abs(power) < deadband:
            power = 0
        if abs(turn) < deadband:
            turn = 0

        if abs(left_power) < deadband:
            left_power = 0
        if abs(right_power) < deadband:
            right_power = 0

        lefts.spin(FORWARD, left_power, PERCENT)
        rights.spin(FORWARD, right_power, PERCENT)

        wait(20, MSEC)  

# Run the driving code separately so the robot can drive while other code
# (like the intake, arm, or buttons) runs at the same time.
drive = Thread(split_arcade)
change_brake = Thread(changebrake)

