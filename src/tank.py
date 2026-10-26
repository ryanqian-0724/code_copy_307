from vex import *

# Initialize Brain and Controller
brain = Brain()
controller = Controller(PRIMARY)

# Motor Definitions
motorLeftUp = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True)
motorLeftDown = Motor(Ports.PORT11, GearSetting.RATIO_18_1, True)
motorRightUp = Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)
motorRightDown = Motor(Ports.PORT20, GearSetting.RATIO_18_1, False)

lefts = MotorGroup(motorLeftUp, motorLeftDown)
rights = MotorGroup(motorRightUp, motorRightDown)

# Track current brake mode state manually
current_brake_mode = COAST  # Default is COAST, can be changed to BRAKE or HOLD
lefts.set_stopping(current_brake_mode)
rights.set_stopping(current_brake_mode)

deadband = 0  #joystick deadband to prevent drift when joysticks are near center position 

#use buttonLeft_was_pressed to prevent multiple brake mode changes from a single button press
buttonLeft_was_pressed = False  
def changebrake():
    global current_brake_mode     #Defualt is COAST, can be changed to BRAKE or HOLD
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


def tank_drive():
    while True:
        global deadband

        left_power = controller.axis3.position()
        right_power = controller.axis2.position()

        if abs(left_power) < deadband:
            left_power = 0
        if abs(right_power) < deadband:
            right_power = 0

        lefts.spin(FORWARD, left_power, PERCENT)
        rights.spin(FORWARD, right_power, PERCENT)

        wait(20, MSEC)

drive = Thread(tank_drive)
change_brake = Thread(changebrake)
