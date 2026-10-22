from vex import *

brain = Brain()
controller = Cotroller(PRIMARY)

motorLeftUp = Motor(Ports.PORT20, GearSetting.RATIO_18_1, True)
motorLeftDown = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)
motorRightUp = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)
motorRightDown = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)

rights = MotorGroup(motorRightUp, motorRightDown)
lefts = MotorGroup(motorLeftUp, motorLeftDown)

claw = Motor(Ports.PORT13, GearSetting.RATIO_18_1, False)
power = 30

inertial = Inertial(Ports.PORT6)

QUADRANT = 1

AUTON_TIME_LIMIT = 15

CLAW_CLOSE_DIRECTION = FORWARD
CLAW_OPEN_DIRECTION = REVERSE
CLAW_POWER = 50
CLAW_TIME = 400   

#coordinates
SIDE = "RIGHT"

QUAD1_PATH = [
    [600, 1200, GOAL],    # Blue goal (the "Blue base")
    [1200, 1200, PIN],    # Cone 1
    [600, 1200, GOAL],    # back to blue goal
    [600, 600, PIN],      # Cone 2
    [600, 1200, GOAL],    # back to blue goal
    [600, 1745, PIN],     # Pin against the top wall (point 8 on the map)
    [600, 1200, GOAL],    # back to blue goal
]

def auton_right():
    # Start (0, 1618) -> blue goal (600, 1200)
    pid_turn(-55.1)
    pid_drive(28.8)
 
    # Goal (600, 1200) -> cone 1 (1200, 1200)
    pid_turn(-34.9)
    pid_drive(23.6)
    pick_up()
 
    # Cone 1 -> back to goal
    pid_turn(180)
    pid_drive(23.6)
    drop()
 
    # Goal -> cone 2 (600, 600)
    pid_turn(-90)
    pid_drive(23.6)
    pick_up()
 
    # Cone 2 -> back to goal
    pid_turn(180)
    pid_drive(23.6)
    drop()
 
    # Goal -> wall pin (600, 1745)
    # (no turn: after the last move the robot already faces the wall)
    pid_drive(21.5)
    pick_up()
 
    # Wall pin -> back to goal
    pid_turn(180)
    pid_drive(21.5)
    drop()

def auton_left():
    # Mirror image of auton_right: same distances, every turn flipped
    # Start (0, 1618) -> goal (-600, 1200)
    pid_turn(55.1)
    pid_drive(28.8)
 
    # Goal (-600, 1200) -> cone 1 (-1200, 1200)
    pid_turn(34.9)
    pid_drive(23.6)
    pick_up()
 
    # Cone 1 -> back to goal
    pid_turn(-180)
    pid_drive(23.6)
    drop()
 
    # Goal -> cone 2 (-600, 600)
    pid_turn(90)
    pid_drive(23.6)
    pick_up()
 
    # Cone 2 -> back to goal
    pid_turn(-180)
    pid_drive(23.6)
    drop()
 
    # Goal -> wall pin (-600, 1745)
    pid_drive(21.5)
    pick_up()
 
    # Wall pin -> back to goal
    pid_turn(-180)
    pid_drive(21.5)
    drop()

def autonomous():
    if SIDE == "RIGHT":
        auton_right()
    else:
        auton_left()
 
    lefts.stop(BRAKE)
    rights.stop(BRAKE)
