from vex import *

# Initialize Brain and Controller
brain = Brain()
controller = Controller(PRIMARY)

# Motor Definitions
motor1 = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False) # Left Up
motor2 = Motor(Ports.PORT12, GearSetting.RATIO_18_1, False) # Left Down
motor3 = Motor(Ports.PORT13, GearSetting.RATIO_18_1, True)  # Right Up (Reversed)
motor4 = Motor(Ports.PORT4, GearSetting.RATIO_18_1, True)   # Right Down (Reversed)

lefts = MotorGroup(motor1, motor2)
rights = MotorGroup(motor3, motor4)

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
