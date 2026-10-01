# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       qianhao                                                      #
# 	Created:      9/29/2026, 2:47:03 PM                                        #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# Library imports
from vex import *

def exponential_mapping(axis_value):
    # Define the exponential mapping function
    # This function maps the input axis value to an exponential curve
    # The output will be in the range of -1 to 1 for input values in the range of -1 to 1

    # Define the exponent factor (you can adjust this value for different curves)
    exponent_factor = 3

    # Apply the exponential mapping
    axis_value = abs(axis_value) / 100.0
    return (axis_value ** exponent_factor)/ (100.0 ** (exponent_factor - 1))