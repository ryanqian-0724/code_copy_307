from vex import *

controller = Controller()

while True:
    leftleft = controller.axis3.position()
    leftright = controller.axis4.position()
    rightleft = controller.axis1.position()
    rightright = controller.axis2.position()
    print("Left Stick: ", leftleft, leftright)
    print("Right Stick: ", rightleft, rightright)
