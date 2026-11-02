from vex import *

brain = Brain()
controller = Controller(PRIMARY)

motorLeftUp = Motor(Ports.PORT1, GearSetting.RATIO_18_1, True)
motorLeftDown = Motor(Ports.PORT11, GearSetting.RATIO_18_1, True)
motorRightUp = Motor(Ports.PORT10, GearSetting.RATIO_18_1, False)
motorRightDown = Motor(Ports.PORT20, GearSetting.RATIO_18_1, False)

toggle = Motor(Ports.PORT5, GearSetting.RATIO_18_1, False)

claw = Motor(Ports.PORT13, GearSetting.RATIO_18_1, False)

rights = MotorGroup(motorRightUp, motorRightDown)
lefts = MotorGroup(motorLeftUp, motorLeftDown)

GOAL = 0
PIN = 1

Kp = 0.4  # Proportional gain
Ki = 0.0  # Integral gain
Kd = 0.0  # Derivative gain

drive_target_inches = 23.622 * 2

def pid_drive(drive_target_inches):
    global Kp, Ki, Kd, error, previous_error

    lefts.reset_position()
    rights.reset_position()

    current_position = get_position()  # Current position or speed
    drive_target_degrees = cal_meter_to_degree(drive_target_inches)
    error = drive_target_degrees - current_position  # Error calculation
    previous_error = error  # Store previous error for derivative calculation

    while abs(error) > 1:  # Continue until the error is small enough
        
        current_position = get_position()  # Current position
        error = drive_target_degrees - current_position  # Error calculation

        # Add PID control logic here
        p = Kp * error  # Proportional term
        derivative = error - previous_error  # Derivative term
        d = Kd * derivative  # Derivative term
        output = p + d  # Total output
        
        # Clamp output to motor limits
        output = max(-50, min(50, output))
        #print out the output
        print({output})

        # Apply output to motors
        lefts.spin(FORWARD, output, PERCENT)
        rights.spin(FORWARD, output, PERCENT)
        previous_error = error  # Update previous error

        wait(20, MSEC)  # Wait to give time and not overheat engine

    lefts.stop(BRAKE)
    rights.stop(BRAKE)

def get_position():
    # Placeholder function to get the current position or speed
    # Replace this with actual code to read from sensors or encoders
    # calculation with how many degrees a motor should spin for 1m
    # 4 inches = 0.1016 meters so circumference = 0.1016 * 3.14159 = 0.319185344 meters
    # so we need 1127.9 degrees

    return (lefts.position(DEGREES) + rights.position(DEGREES)) / 2

def cal_meter_to_degree(inches):
    # Diameter of the wheel is 4 inches
    diameter = 4
    circumference = diameter * 3.14159
    gear_ratio = 84/60
    wheel_degree = (inches / circumference) * 360  # Calculate degrees based on distance
    degree = wheel_degree / gear_ratio  # Adjust for gear ratio
    return degree

turn_Kp = 0.4
turn_Ki = 0.1
turn_Kd = 0.0

inertial = Inertial(Ports.PORT6) #which port the inertial sensor is plugged into
inertial.calibrate() #calibrate the inertial sensor
while inertial.is_calibrating():
    wait(50, MSEC)  # Wait for calibration to complete

def pid_turn(turn_target):
    global turn_Kp, turn_Ki, turn_Kd, turn_error, turn_previous_error

    inertial.reset_rotation()  # reset the inertial sensor position to 0 (degrees)

    current_position = get_turn_position()  # Current position or speed
    turn_error = turn_target - current_position  # Error calculation
    turn_previous_error = turn_error  # Store previous error for derivative calculation

    while abs(turn_error) > 1:  # Continue until the error is small enough
        
        current_position = get_turn_position()  # Current position or speed
        turn_error = turn_target - current_position  # Error calculation

        # Add PID control logic here
        p = turn_Kp * turn_error  # Proportional term

        integral = 0  # Initialize integral term
        if (abs(turn_error) < 10):  # Only accumulate integral when error is small
            integral += turn_error  # Integral term
        else:
            integral = 0  # Reset integral term when error is large
        i = turn_Ki * integral  # Accumulate integral term

        derivative = turn_error - turn_previous_error  # Derivative term
        d = turn_Kd * derivative  # Derivative term

        output = p + i + d  # Total output
        
        # Clamp output to motor limits
        output = max(-50, min(50, output))

        # Apply output to motors
        lefts.spin(FORWARD, output, PERCENT)
        rights.spin(FORWARD, -output, PERCENT)
        turn_previous_error = turn_error  # Update previous error

        wait(20, MSEC)  # Wait to give time and not overheat engine

    lefts.stop(BRAKE)
    rights.stop(BRAKE)

def get_turn_position():
    return inertial.rotation(DEGREES)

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
SIDE = "LEFT"

def auton():
    pid_drive(0.85)                                        # small step off the wall
    claw.set_position(0, DEGREES)                          # reset the claw's position counter
    toggle.spin_for(FORWARD, 500, DEGREES, 100, PERCENT) 
    pid_drive(2)
    pid_drive(-2)
    toggle.spin_for(FORWARD, 500, DEGREES, 100, PERCENT)  # flip the toggle (one full turn)
    pid_drive(12)                                          # drive toward the goal
    wait(100, MSEC)                                        # short pause so the robot is still
    pid_turn(-90)                                          # turn left to face the goal
    wait(500, MSEC)
    pid_drive(20)                                          # approach the goal
    wait(1500, MSEC)                                       # pause so the robot is still
    claw.spin_for(REVERSE, 180, DEGREES, 100, PERCENT)     # open the claw: cone dropped

    # ---- middle ----
    wait(1500, MSEC)                                       # let the cone settle
    pid_drive(-20)                                         # back away from the goal
    wait(100, MSEC)
    pid_turn(90)                                           # turn right, back to the start heading
    wait(500, MSEC)
    pid_drive(35)   



    ''' /*
    # Goal (600, 1200) -> cone 1 (1200, 1200)
    pid_turn(-34.9)
    pid_drive(23.6)
    #pick_up()
 
    # Cone 1 -> back to goal
    pid_turn(180)
    pid_drive(23.6)
    #drop()
 
    # Goal -> cone 2 (600, 600)
    pid_turn(-90)
    pid_drive(23.6)
    #pick_up()
 
    # Cone 2 -> back to goal
    pid_turn(180)
    pid_drive(23.6)
    #drop()
 
    # Goal -> wall pin (600, 1745)
    # (no turn: after the last move the robot already faces the wall)
    pid_drive(21.5)
    #pick_up()
 
    # Wall pin -> back to goal
    pid_turn(180)
    pid_drive(21.5)
    #drop()
    */'
    '''

def autonomous():
    auton()
 
    lefts.stop(BRAKE)
    rights.stop(BRAKE)

autonomous()