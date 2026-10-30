from vex import *

brain = Brain()
controller = Controller()
#defining motor groups

left_crane = Motor(Ports.PORT12, GearSetting.RATIO_18_1, True)
right_crane = Motor(Ports.PORT2, GearSetting.RATIO_18_1, False)
toggle_crane = Motor(Ports.PORT5, GearSetting.RATIO_18_1, False)
claw = Motor(Ports.PORT13, GearSetting.RATIO_18_1, False)
power = 100
toggle_crane.set_position(0, DEGREES)
def get_position():
    return (left_crane.position(DEGREES) + right_crane.position(DEGREES)) / 2

postion = get_position()
def crane_controll():
    while True:
        if controller.buttonR1.pressing():
            left_crane.spin(FORWARD, power , PERCENT)
            right_crane.spin(FORWARD, power, PERCENT)
        elif controller.buttonR2.pressing():
            left_crane.spin(REVERSE, power , PERCENT)
            right_crane.spin(REVERSE, power, PERCENT)
        elif controller.buttonA.pressing():
            #toggle_crane.spin(REVERSE, power, PERCENT)
            toggle_crane.spin_for(FORWARD, 180, DEGREES)
        elif controller.buttonX.pressing():
            #toggle_crane.spin(FORWARD, power, PERCENT)
            toggle_crane.spin_for(REVERSE, 180, DEGREES)
        else:
            left_crane.stop(HOLD)
            right_crane.stop(HOLD)
            toggle_crane.stop(HOLD)
        wait(20, MSEC)

Crane = Thread(crane_controll)

crane_controll()