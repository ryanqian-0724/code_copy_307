from vex import *

# Brain and Controller
brain = Brain()
controller = Controller()

# Motors
motorLeftUp = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)
motorLeftDown = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True)
motorRightUp = Motor(Ports.PORT20, GearSetting.RATIO_18_1, False)
motorRightDown = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)

# Motor groups
lefts = MotorGroup(motorLeftUp, motorLeftDown)
rights = MotorGroup(motorRightUp, motorRightDown)

# Brake mode
current_brake_mode = BRAKE
lefts.set_stopping(current_brake_mode)
rights.set_stopping(current_brake_mode)


def changebrake():
    global current_brake_mode

    if current_brake_mode == BRAKE:
        current_brake_mode = COAST
    elif current_brake_mode == COAST:
        current_brake_mode = HOLD
    else:
        current_brake_mode = BRAKE

    lefts.set_stopping(current_brake_mode)
    rights.set_stopping(current_brake_mode)


def split_arcade():
    while True:
        power = controller.axis3.position()
        turn = controller.axis1.position()

        left_power = power + turn
        right_power = power - turn

        lefts.spin(FORWARD, left_power, PERCENT)
        rights.spin(FORWARD, right_power, PERCENT)

        sleep(10)


# Run the driving code separately so the robot can drive while other code
# (like the intake, arm, or buttons) runs at the same time.
drive = Thread(split_arcade)

