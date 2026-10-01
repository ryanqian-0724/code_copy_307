from vex import *

# Initialize Brain and Controller
brain = Brain()
controller = Controller()

# Motor Definitions
motorLeftUp = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True) # right up
motorLeftDown = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True) # right down
motorRightUp = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)  # left up (Reversed)
motorRightDown = Motor(Ports.PORT20, GearSetting.RATIO_18_1, False)   # left down (Reversed)

rights = MotorGroup(motorRightUp, motorRightDown)
lefts = MotorGroup(motorLeftUp, motorLeftDown)

# Track current brake mode state manually
current_brake_mode = BRAKE
lefts.set_stopping(current_brake_mode)
rights.set_stopping(current_brake_mode)

button_was_pressed = False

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

deadband = 5

while True:
    if controller.buttonLeft.pressing():
        if not button_was_pressed:
            changebreak()
            button_was_pressed = True
    else:
        button_was_pressed = False

    leftpower = controller.axis3.position()
    rightpower = controller.axis2.position()

    if abs(leftpower) < deadband:
        leftpower = 0
    if abs(rightpower) < deadband:
        rightpower = 0

    lefts.spin(FORWARD, leftpower, PERCENT)
    rights.spin(FORWARD, rightpower, PERCENT)

    wait(20, MSEC)
