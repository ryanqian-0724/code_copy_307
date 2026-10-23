from vex import *

brain = Brain()
controller = Controller(PRIMARY)

claw = Motor(Ports.PORT13, GearSetting.RATIO_18_1, False)
power = 100

def claw_spin():
    while True:  # Keep checking the buttons forever
        if controller.buttonL1.pressing():
            claw.spin(FORWARD, power, PERCENT)
        elif controller.buttonL2.pressing():
            claw.spin(REVERSE, power, PERCENT)
        else:
            claw.stop(HOLD)  # Stop and hold position so the claw keeps its grip

        wait(20, MSEC)  # Don't hog the CPU

claw_thread = Thread(claw_spin)  # Run in the background