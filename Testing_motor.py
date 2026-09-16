# ---------------------------------------------------------------------------- #
#                                                                              #
# 	Module:       main.py                                                      #
# 	Author:       qianhao                                                      #
# 	Created:      9/16/2026, 4:13:49 PM                                        #
# 	Description:  V5 project                                                   #
#                                                                              #
# ---------------------------------------------------------------------------- #

# Library imports
from vex import *

# Brain should be defined by default
brain=Brain()

motor_1 = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)

motor_1.spin(FORWARD, 120, RPM)

# servo mode
motor_1.spin_for(FORWARD, 90, DEGREES, 120, RPM, wait)