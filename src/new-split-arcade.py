from vex import *

brain = Brain()
controller = Controller()

motorLeftUp    = Motor(Ports.PORT10, GearSetting.RATIO_18_1, True)
motorLeftDown  = Motor(Ports.PORT1,  GearSetting.RATIO_18_1, True)
motorRightUp   = Motor(Ports.PORT20, GearSetting.RATIO_18_1, False)
motorRightDown = Motor(Ports.PORT11, GearSetting.RATIO_18_1, False)

rights = MotorGroup(motorRightUp, motorRightDown)
lefts  = MotorGroup(motorLeftUp, motorLeftDown)

# ---- Tuning values ----
DEADBAND   = 5      # stick deadband (was 15)
TURN_SCALE = 0.8    # 1.0 = full turn authority, lower = gentler turning
TURN_EXPO  = 0.4    # 0 = linear, 1 = fully cubic
SLEW_UP    = 12     # max % speed increase per loop (10ms)
SLEW_DOWN  = 25     # max % speed decrease per loop (let it stop faster)

brake_modes = [BRAKE, COAST, HOLD]
brake_names = ["BRAKE", "COAST", "HOLD"]
brake_index = 0

def apply_brake():
    lefts.set_stopping(brake_modes[brake_index])
    rights.set_stopping(brake_modes[brake_index])
    controller.screen.clear_line(1)
    controller.screen.set_cursor(1, 1)
    controller.screen.print(brake_names[brake_index])

def changebrake():
    global brake_index
    brake_index = (brake_index + 1) % len(brake_modes)
    apply_brake()

controller.buttonA.pressed(changebrake)   # pick whichever button you want
apply_brake()

def shape_input(value, deadband):
    """Deadband that rescales so output starts at 0 instead of jumping."""
    if abs(value) < deadband:
        return 0
    sign = 1 if value > 0 else -1
    return sign * (abs(value) - deadband) / (100 - deadband) * 100

def expo(value, amount):
    """Blend linear and cubic response. Input/output in -100..100."""
    v = value / 100
    return 100 * ((1 - amount) * v + amount * v * v * v)

def slew(current, target):
    """Limit how fast the motor command can change per loop."""
    diff = target - current
    # Speeding up (moving away from 0) vs slowing down
    limit = SLEW_UP if abs(target) > abs(current) else SLEW_DOWN
    if diff > limit:
        return current + limit
    if diff < -limit:
        return current - limit
    return target

def drive_task():
    left_out = 0
    right_out = 0

    while True:
        power = shape_input(controller.axis3.position(), DEADBAND)
        turn  = shape_input(controller.axis1.position(), DEADBAND)
        turn  = expo(turn, TURN_EXPO) * TURN_SCALE

        left_target  = power + turn
        right_target = power - turn

        # Desaturate: scale both sides together so the turn ratio survives
        biggest = max(abs(left_target), abs(right_target))
        if biggest > 100:
            left_target  = left_target  * 100 / biggest
            right_target = right_target * 100 / biggest

        left_out  = slew(left_out,  left_target)
        right_out = slew(right_out, right_target)

        lefts.spin(FORWARD, left_out, PERCENT)
        rights.spin(FORWARD, right_out, PERCENT)

        wait(10, MSEC)

drive = Thread(drive_task)