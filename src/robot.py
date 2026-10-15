# ---------------------------------------------------------------------------- #
#                                                                              #
#   Module:       robot.py                                                     #
#   Description:  SnooX V5 robot - drivetrain + elevator in ONE file.          #
#                                                                              #
#   Everything you may need to change is in the CONFIG section just below.     #
#   Ports and reverse flags for the drivetrain are the verified ones from      #
#   tank.py / split-arcade.py.                                                 #
#                                                                              #
#   Controls                                                                   #
#     Drive (tank)          axis 3 = left side, axis 2 = right side            #
#     Drive (split arcade)  axis 3 = forward/back, axis 1 = turn               #
#     Left button           cycle brake mode COAST -> BRAKE -> HOLD            #
#     L1 / L2               elevator up / down (hold)                          #
#     X / A / B / Y         elevator floor / low / mid / high                  #
#     Right button          zero elevator position (elevator must be at bottom)#
#                                                                              #
# ---------------------------------------------------------------------------- #

from vex import *

# ============================================================================ #
#  CONFIG - tunable numbers live here
# ============================================================================ #

# ---- Drivetrain (same as tank.py / split-arcade.py) -------------------------
DRIVE_MODE = "tank"            # "tank" or "split_arcade"
DRIVE_LEFT_PORTS = (Ports.PORT1, Ports.PORT11)
DRIVE_RIGHT_PORTS = (Ports.PORT10, Ports.PORT20)
DRIVE_LEFT_REVERSED = True
DRIVE_RIGHT_REVERSED = False
DRIVE_DEADBAND = 15            # percent; stops joystick drift (tank.py used 0)
DRIVE_LOOP_MS = 20

# ---- Elevator ---------------------------------------------------------------
# TODO: set to the real ports/gearing once the elevator is built.
ELEV_PORTS = (Ports.PORT5, Ports.PORT6)
ELEV_REVERSED = (False, True)  # one motor usually faces the other way
ELEV_GEARSET = GearSetting.RATIO_36_1   # torque for lifting; use RATIO_18_1 if too slow
ELEV_MAX_TORQUE_PCT = 100
ELEV_MANUAL_SPEED_PCT = 60
ELEV_PRESET_SPEED_PCT = 80
ELEV_MIN_DEG = 0               # bottom
ELEV_MAX_DEG = 1000            # top soft limit - MEASURE on the robot
ELEV_PRESETS = {               # degrees above the bottom
    "floor": 0,
    "low": 300,
    "mid": 650,
    "high": 1000,
}
ELEV_TEMP_LIMIT_C = 55         # elevator stops above this temperature
ELEV_LOOP_MS = 20

# ============================================================================ #
#  DEVICES
# ============================================================================ #

brain = Brain()
controller = Controller(PRIMARY)

left_side = MotorGroup(*[Motor(p, GearSetting.RATIO_18_1, DRIVE_LEFT_REVERSED) for p in DRIVE_LEFT_PORTS])
right_side = MotorGroup(*[Motor(p, GearSetting.RATIO_18_1, DRIVE_RIGHT_REVERSED) for p in DRIVE_RIGHT_PORTS])
left_side.set_stopping(COAST)
right_side.set_stopping(COAST)

elev_motors = MotorGroup(*[Motor(p, ELEV_GEARSET, r) for p, r in zip(ELEV_PORTS, ELEV_REVERSED)])
elev_motors.set_max_torque(ELEV_MAX_TORQUE_PCT, PERCENT)
elev_motors.set_stopping(HOLD)
elev_motors.set_position(0, DEGREES)

# ============================================================================ #
#  DRIVETRAIN
# ============================================================================ #

drive_brake_modes = (COAST, BRAKE, HOLD)
drive_brake_index = 0


def drive_apply_deadband(value):
    if abs(value) < DRIVE_DEADBAND:
        return 0
    return value


def drive_clamp(value):
    return max(-100, min(100, value))


def drive_cycle_brake():
    global drive_brake_index
    drive_brake_index = (drive_brake_index + 1) % len(drive_brake_modes)
    mode = drive_brake_modes[drive_brake_index]
    left_side.set_stopping(mode)
    right_side.set_stopping(mode)


def drive_task():
    was_pressed = False
    while True:
        if DRIVE_MODE == "split_arcade":
            power = drive_apply_deadband(controller.axis3.position())
            turn = drive_apply_deadband(controller.axis1.position())
            left_power = drive_clamp(power + turn)
            right_power = drive_clamp(power - turn)
        else:  # tank
            left_power = drive_apply_deadband(controller.axis3.position())
            right_power = drive_apply_deadband(controller.axis2.position())

        left_side.spin(FORWARD, left_power, PERCENT)
        right_side.spin(FORWARD, right_power, PERCENT)

        # edge-triggered: one press = one brake-mode change
        pressed = controller.buttonLeft.pressing()
        if pressed and not was_pressed:
            drive_cycle_brake()
        was_pressed = pressed

        wait(DRIVE_LOOP_MS, MSEC)

# ============================================================================ #
#  ELEVATOR
#  Position is in degrees from the bottom. The elevator must start at the
#  bottom when the program starts (or be re-zeroed with the Right button).
# ============================================================================ #

elev_target = None   # None = manual control, a number = holding/going to a preset


def elev_clamp(deg):
    return max(ELEV_MIN_DEG, min(ELEV_MAX_DEG, deg))


def elev_go_to(name):
    global elev_target
    elev_target = elev_clamp(ELEV_PRESETS[name])
    elev_motors.spin_to_position(elev_target, DEGREES, ELEV_PRESET_SPEED_PCT, PERCENT, False)


def elev_too_hot():
    return elev_motors.temperature(TemperatureUnits.CELSIUS) >= ELEV_TEMP_LIMIT_C


def elevator_task():
    global elev_target
    last_btn = None
    while True:
        if elev_too_hot():
            elev_motors.stop(COAST)
            controller.screen.print("ELEV HOT")
            wait(500, MSEC)
            continue

        up = controller.buttonL1.pressing()
        down = controller.buttonL2.pressing()
        pos = elev_motors.position(DEGREES)

        if up or down:
            elev_target = None                      # manual overrides a preset
            if up and pos < ELEV_MAX_DEG:
                elev_motors.spin(FORWARD, ELEV_MANUAL_SPEED_PCT, PERCENT)
            elif down and pos > ELEV_MIN_DEG:
                elev_motors.spin(REVERSE, ELEV_MANUAL_SPEED_PCT, PERCENT)
            else:
                elev_motors.stop(HOLD)              # at a soft limit
        elif elev_target is None:
            elev_motors.stop(HOLD)                  # hold where released
        # else: a preset move is already running

        # edge-triggered so a held button sends one move command, not 50/sec
        btn = None
        if controller.buttonX.pressing():
            btn = "floor"
        elif controller.buttonA.pressing():
            btn = "low"
        elif controller.buttonB.pressing():
            btn = "mid"
        elif controller.buttonY.pressing():
            btn = "high"
        if btn is not None and btn != last_btn:
            elev_go_to(btn)
        last_btn = btn

        if controller.buttonRight.pressing():
            elev_motors.set_position(0, DEGREES)    # re-zero at the bottom

        wait(ELEV_LOOP_MS, MSEC)

# ============================================================================ #
#  START
# ============================================================================ #

drive = Thread(drive_task)
elevator = Thread(elevator_task)
