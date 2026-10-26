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
turn_Kp = 0.8
turn_Ki = 0.0
turn_Kd = 0.0

i_threshold = 10  # Integral threshold to prevent windup
turn_target = 180 #turn 90 degrees

inertial = Inertial(Ports.PORT6) #which port the inertial sensor is plugged into
inertial.calibrate() #calibrate the inertial sensor
while inertial.is_calibrating():
    wait(50, MSEC)  # Wait for calibration to complete

def pid_turn(turn_target):
    global turn_Kp, turn_Ki, turn_Kd, i_threshold, turn_error, turn_previous_error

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
        if (abs(turn_error) < i_threshold):  # Only accumulate integral when error is small
            integral += turn_error  # Integral term
        else:
            integral = 0  # Reset integral term when error is large
        i = turn_Ki * integral  # Accumulate integral term

        derivative = turn_error - turn_previous_error  # Derivative term
        d = turn_Kd * derivative  # Derivative term

        output = p + i + d  # Total output
        
        # Clamp output to motor limits
        output = max(-100, min(100, output))

        # Apply output to motors
        lefts.spin(FORWARD, output, PERCENT)
        rights.spin(FORWARD, -output, PERCENT)
        turn_previous_error = turn_error  # Update previous error

        wait(20, MSEC)  # Wait to give time and not overheat engine

    lefts.stop(BRAKE)
    rights.stop(BRAKE)

def get_turn_position():
    return inertial.rotation(DEGREES)

pid_turn(turn_target)  # Start PID turn function