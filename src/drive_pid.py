# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       qianhao                                                      #
# 	Created:      10/7/2026, 3:36:33 PM                                        #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# Library imports
from vex import *

# Brain should be defined by default
brain = Brain()

# Define motors
motorLeftUp = Motor(Ports.PORT20, GearSetting.RATIO_18_1, True)
motorLeftDown = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)
motorRightUp = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)  
motorRightDown = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)

# Define motor groups
rights = MotorGroup(motorRightUp, motorRightDown)
lefts = MotorGroup(motorLeftUp, motorLeftDown)

# Define variables for PID control
Kp = 0.5  # Proportional gain
Ki = 0.0  # Integral gain
Kd = 1.0  # Derivative gain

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
        output = max(-100, min(100, output))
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

pid_drive(drive_target_inches)  # Start PID control function