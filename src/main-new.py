# ---------------------------------------------------------------------------- #
#                                                                              #
#   Module:       main.py   (COMPETITION PROGRAM - set this as python.main)   #
#   Project:      SnooX - VEX V5RC 2026-27 "Override"                          #                                                                       #
#   DRIVER CONTROLS                                                            #
#     Tank drive            axis 3 = left side, axis 2 = right side            #
#     Split arcade          axis 3 = forward/back, axis 1 = turn               #
#                           (switch with DRIVE_MODE below)                     #
#     Left button           cycle drive brake mode COAST -> BRAKE -> HOLD      #
#     R1 / R2               crane up / down                                    #
#     X / Y                 toggle arm forward / reverse                       #
#     L1 / L2               claw close / open                                  #
#                                                                              #
#   AUTONOMOUS SELECTION (any time before the match, robot disabled)           #
#     Up / Down button      next / previous autonomous routine                 #
#     The selected routine is shown on the controller and the brain screen.    #
#                                                                              #
# ---------------------------------------------------------------------------- #

from vex import *

# ============================================================================ #
#  CONFIG - every tunable number lives here
# ============================================================================ #

# ---- Autonomous --------------------------------------------------------------
# Routine that is selected when the program starts. Change it with Up/Down.
#   "NONE"       do nothing (safe default - no routine has been validated yet)
#   "SHORT"      drive 12 in, turn 90, drive 14 in (from emergencytest.py)
#   "LEFT_FULL"  7-step route from auton.py, mirrored side   (UNTESTED)
#   "RIGHT_FULL" 7-step route from auton.py                  (UNTESTED)
AUTON_ROUTINES = ("NONE", "SHORT", "LEFT_FULL", "RIGHT_FULL")
AUTON_DEFAULT = "NONE"

# ---- Drivetrain ---------------------------------------------------------------
# Ports/reverse flags agree in tank.py, arcade.py, split-arcade.py, drive_pid.py,
# pid_turn.py and auton.py. emergencytest.py has a DIFFERENT map - see guide.
DRIVE_MODE = "split_arcade"                      # "tank" or "split_arcade"
DRIVE_LEFT_PORTS = (Ports.PORT1, Ports.PORT11)
DRIVE_RIGHT_PORTS = (Ports.PORT10, Ports.PORT20)
DRIVE_LEFT_REVERSED = True
DRIVE_RIGHT_REVERSED = False
DRIVE_DEADBAND = 15                      # percent; stops joystick drift
LOOP_MS = 20                             # driver loop period

WHEEL_DIAMETER_IN = 4.0
DRIVE_GEAR_RATIO = 84 / 60               # from drive_pid.py - MEASURE (guide 6.2)

# ---- Crane (two motors lift together) --------------------------------------------
CRANE_LEFT_PORT = Ports.PORT12
CRANE_RIGHT_PORT = Ports.PORT19
CRANE_LEFT_REVERSED = True               # crane.py: True / False
CRANE_RIGHT_REVERSED = False             # cranetest.py has True here - VERIFY
CRANE_UP_SPEED = 75                      # crane.py
CRANE_DOWN_SPEED = 50                    # cranetest.py
CRANE_MIN_DEG = None                     # soft limits in degrees from where the
CRANE_MAX_DEG = None                     # crane was at program start. None = off.

# ---- Toggle arm ---------------------------------------------------------------------
TOGGLE_PORT = Ports.PORT5
TOGGLE_REVERSED = False
TOGGLE_SPEED = 100


# ---- Claw / intake -----------------------------------------------------------------------
CLAW_PORT = Ports.PORT13
CLAW_REVERSED = False
CLAW_DRIVER_SPEED = 75
CLAW_CLOSE_DIRECTION = FORWARD           # from auton.py
CLAW_OPEN_DIRECTION = REVERSE
CLAW_AUTON_SPEED = 50
CLAW_AUTON_MS = 400

# ---- Sensors ---------------------------------------------------------------------------------
INERTIAL_PORT = Ports.PORT6
INERTIAL_CALIBRATE_TIMEOUT_MS = 5000

# ---- Autonomous PID (values from drive_pid.py / pid_turn.py / auton.py) --------------------------
DRIVE_KP = 0.5
DRIVE_KD = 1.0
DRIVE_TOLERANCE_DEG = 3                  # motor degrees (~0.1 in)
DRIVE_TIMEOUT_BASE_MS = 1000
DRIVE_TIMEOUT_MS_PER_IN = 80

TURN_KP = 0.8
TURN_KI = 0.0                            # auton.py had 0.1 but its integral never
TURN_KD = 0.0                            # accumulated (guide 6.3); raise carefully
TURN_I_ZONE_DEG = 10
TURN_TOLERANCE_DEG = 2
TURN_TIMEOUT_BASE_MS = 1500
TURN_TIMEOUT_MS_PER_DEG = 8

PID_LOOP_MS = 20
SETTLE_CYCLES = 5                        # cycles inside tolerance = "arrived"

# ---- Protection --------------------------------------------------------------------------------------
MOTOR_TEMP_WARN_C = 55                   # warn on controller above this
MOTOR_WATTS = 11                         # one V5 Smart Motor
POWER_LIMIT_W = 88                       # game rule: max 88 W total

# ============================================================================ #
#  DEVICES
# ============================================================================ #

brain = Brain()
controller = Controller(PRIMARY)

left_front = Motor(DRIVE_LEFT_PORTS[0], GearSetting.RATIO_18_1, DRIVE_LEFT_REVERSED)
left_back = Motor(DRIVE_LEFT_PORTS[1], GearSetting.RATIO_18_1, DRIVE_LEFT_REVERSED)
right_front = Motor(DRIVE_RIGHT_PORTS[0], GearSetting.RATIO_18_1, DRIVE_RIGHT_REVERSED)
right_back = Motor(DRIVE_RIGHT_PORTS[1], GearSetting.RATIO_18_1, DRIVE_RIGHT_REVERSED)
left_side = MotorGroup(left_front, left_back)
right_side = MotorGroup(right_front, right_back)

crane_left = Motor(CRANE_LEFT_PORT, GearSetting.RATIO_18_1, CRANE_LEFT_REVERSED)
crane_right = Motor(CRANE_RIGHT_PORT, GearSetting.RATIO_18_1, CRANE_RIGHT_REVERSED)
crane = MotorGroup(crane_left, crane_right)

toggle = Motor(TOGGLE_PORT, GearSetting.RATIO_18_1, TOGGLE_REVERSED)
toggle.set_position(0, DEGREES)
claw = Motor(CLAW_PORT, GearSetting.RATIO_18_1, CLAW_REVERSED)

inertial = Inertial(INERTIAL_PORT)

# name -> motor, used for the power check and temperature warnings
ALL_MOTORS = (
    ("L-front", left_front), ("L-back", left_back),
    ("R-front", right_front), ("R-back", right_back),
    ("crane-L", crane_left), ("crane-R", crane_right),
    ("toggle", toggle), ("claw", claw),
)

inertial_ready = False
selected_index = 0
for _i in range(len(AUTON_ROUTINES)):
    if AUTON_ROUTINES[_i] == AUTON_DEFAULT:
        selected_index = _i

# ============================================================================ #
#  HELPERS
# ============================================================================ #


def clamp(value, low, high):
    return max(low, min(high, value))


def apply_deadband(value):
    if abs(value) < DRIVE_DEADBAND:
        return 0
    return value


def stop_all():
    left_side.stop(BRAKE)
    right_side.stop(BRAKE)
    crane.stop(HOLD)
    toggle.stop(HOLD)
    claw.stop(HOLD)


def check_wiring():
    """Print/return a warning string if ports clash or power exceeds 88 W."""
    ports = [DRIVE_LEFT_PORTS[0], DRIVE_LEFT_PORTS[1], DRIVE_RIGHT_PORTS[0],
             DRIVE_RIGHT_PORTS[1], CRANE_LEFT_PORT, CRANE_RIGHT_PORT,
             TOGGLE_PORT, CLAW_PORT, INERTIAL_PORT]
    for p in ports:
        if ports.count(p) > 1:
            return "PORT CONFLICT"
    watts = len(ALL_MOTORS) * MOTOR_WATTS
    if watts > POWER_LIMIT_W:
        return "OVER " + str(POWER_LIMIT_W) + "W: " + str(watts)
    return None


def hottest_motor():
    """Return (name, temp_C) of the hottest motor."""
    best_name = ""
    best_temp = 0
    for name, m in ALL_MOTORS:
        t = m.temperature(TemperatureUnits.CELSIUS)
        if t > best_temp:
            best_temp = t
            best_name = name
    return best_name, best_temp


def show_selection():
    name = AUTON_ROUTINES[selected_index]
    brain.screen.clear_screen()
    brain.screen.set_cursor(1, 1)
    brain.screen.print("SnooX  AUTON: " + name)
    controller.screen.clear_screen()
    controller.screen.set_cursor(1, 1)
    controller.screen.print("AUTO: " + name)
    controller.screen.set_cursor(2, 1)
    controller.screen.print("Up/Down = change")


def select_next():
    global selected_index
    selected_index = (selected_index + 1) % len(AUTON_ROUTINES)
    show_selection()


def select_previous():
    global selected_index
    selected_index = (selected_index - 1) % len(AUTON_ROUTINES)
    show_selection()

# ============================================================================ #
#  AUTONOMOUS TOOLS - PID drive / turn with timeouts (a stuck PID can never
#  hang the match: every move ends when it settles OR when its timeout expires)
# ============================================================================ #


def inches_to_motor_degrees(inches):
    wheel_degrees = inches / (3.14159 * WHEEL_DIAMETER_IN) * 360
    return wheel_degrees / DRIVE_GEAR_RATIO


def drive_position():
    return (left_side.position(DEGREES) + right_side.position(DEGREES)) / 2


def pid_drive(inches):
    """Drive straight a distance in inches. Return True if target is reached."""
    target = inches_to_motor_degrees(inches)
    timeout = DRIVE_TIMEOUT_BASE_MS + abs(inches) * DRIVE_TIMEOUT_MS_PER_IN
    left_side.reset_position()
    right_side.reset_position()
    previous_error = target - drive_position()
    settled = 0
    elapsed = 0

    while elapsed < timeout:
        error = target - drive_position()
        output = DRIVE_KP * error + DRIVE_KD * (error - previous_error)
        previous_error = error
        output = clamp(output, -100, 100)
        left_side.spin(FORWARD, output, PERCENT)
        right_side.spin(FORWARD, output, PERCENT)

        if abs(error) <= DRIVE_TOLERANCE_DEG:
            settled += 1
        else:
            settled = 0

        if settled >= SETTLE_CYCLES:
            break

        wait(PID_LOOP_MS, MSEC)
        elapsed += PID_LOOP_MS

    left_side.stop(BRAKE)
    right_side.stop(BRAKE)
    return settled >= SETTLE_CYCLES


def pid_turn(degrees):
    """Turn relative to the current heading. Return True if target is reached."""
    if not inertial_ready:
        print("TURN FAILED: inertial sensor not ready")
        return False

    timeout = TURN_TIMEOUT_BASE_MS + abs(degrees) * TURN_TIMEOUT_MS_PER_DEG
    inertial.reset_rotation()
    previous_error = degrees - inertial.rotation(DEGREES)
    integral = 0
    settled = 0
    elapsed = 0

    while elapsed < timeout:
        error = degrees - inertial.rotation(DEGREES)
        if abs(error) < TURN_I_ZONE_DEG:
            integral += error
        else:
            integral = 0

        output = TURN_KP * error + TURN_KI * integral + TURN_KD * (error - previous_error)
        previous_error = error
        output = clamp(output, -100, 100)
        left_side.spin(FORWARD, output, PERCENT)
        right_side.spin(FORWARD, -output, PERCENT)

        if abs(error) <= TURN_TOLERANCE_DEG:
            settled += 1
        else:
            settled = 0

        if settled >= SETTLE_CYCLES:
            break

        wait(PID_LOOP_MS, MSEC)
        elapsed += PID_LOOP_MS

    left_side.stop(BRAKE)
    right_side.stop(BRAKE)
    return settled >= SETTLE_CYCLES


def pick_up():
    claw.spin(CLAW_CLOSE_DIRECTION, CLAW_AUTON_SPEED, PERCENT)
    wait(CLAW_AUTON_MS, MSEC)
    claw.stop(HOLD)


def drop():
    claw.spin(CLAW_OPEN_DIRECTION, CLAW_AUTON_SPEED, PERCENT)
    wait(CLAW_AUTON_MS, MSEC)
    claw.stop(HOLD)

# ============================================================================ #
#  AUTONOMOUS ROUTINES
#  The two FULL routes are the team's auton.py routes (distances in inches,
#  turns in degrees). were never run with a real claw - test before use.
# ============================================================================ #


def auton_short():
    print("AUTO: drive 12 in")
    if not pid_drive(12):
        print("AUTO FAILED: drive 12 in")
        return False

    print("AUTO: turn 90 deg")
    if not pid_turn(90):
        print("AUTO FAILED: turn 90 deg")
        return False

    print("AUTO: drive 14 in")
    if not pid_drive(14):
        print("AUTO FAILED: drive 14 in")
        return False

    return True


def auton_full(side):
    """side = +1 for RIGHT route, -1 for mirrored LEFT route."""
    steps = (
        ("drive 15 in", lambda: pid_drive(15)),
        ("initial turn", lambda: pid_turn(-55.1 * side)),
        ("drive 28.8 in", lambda: pid_drive(28.8)),
        ("turn toward cone 1", lambda: pid_turn(-34.9 * side)),
        ("drive to cone 1", lambda: pid_drive(23.6)),
    )
    for label, action in steps:
        print("AUTO: " + label)
        if not action():
            print("AUTO FAILED: " + label)
            return False

    pick_up()
    print("AUTO: return from cone 1")
    if not pid_turn(180 * side) or not pid_drive(23.6):
        print("AUTO FAILED: return from cone 1")
        return False
    drop()

    print("AUTO: turn toward cone 2")
    if not pid_turn(-90 * side):
        print("AUTO FAILED: turn toward cone 2")
        return False
    print("AUTO: drive to cone 2")
    if not pid_drive(23.6):
        print("AUTO FAILED: drive to cone 2")
        return False
    pick_up()

    print("AUTO: return from cone 2")
    if not pid_turn(180 * side) or not pid_drive(23.6):
        print("AUTO FAILED: return from cone 2")
        return False
    drop()

    print("AUTO: drive to wall pin")
    if not pid_drive(21.5):
        print("AUTO FAILED: drive to wall pin")
        return False
    pick_up()

    print("AUTO: return from wall pin")
    if not pid_turn(180 * side) or not pid_drive(21.5):
        print("AUTO FAILED: return from wall pin")
        return False
    drop()
    return True

# ============================================================================ #
#  COMPETITION CALLBACKS
# ============================================================================ #


def pre_auton():
    global inertial_ready
    controller.buttonUp.pressed(select_next)
    controller.buttonDown.pressed(select_previous)

    # motor modes
    left_side.set_stopping(COAST)
    right_side.set_stopping(COAST)
    crane.set_stopping(HOLD)
    toggle.set_stopping(HOLD)
    claw.set_stopping(HOLD)

    # inertial: calibrate once, with a timeout so a missing sensor can't freeze us
    brain.screen.clear_screen()
    brain.screen.set_cursor(1, 1)
    brain.screen.print("Calibrating inertial...")
    inertial.calibrate()
    waited = 0
    while inertial.is_calibrating() and waited < INERTIAL_CALIBRATE_TIMEOUT_MS:
        wait(50, MSEC)
        waited += 50
    inertial_ready = not inertial.is_calibrating()

    show_selection()
    brain.screen.set_cursor(2, 1)
    if inertial_ready:
        brain.screen.print("Inertial: OK")
    else:
        brain.screen.print("INERTIAL FAILED - turns disabled")
    brain.screen.set_cursor(3, 1)
    brain.screen.print("Battery: " + str(brain.battery.capacity()) + "%")
    problem = check_wiring()
    if problem is not None:
        brain.screen.set_cursor(4, 1)
        brain.screen.print("CONFIG: " + problem)
        controller.screen.set_cursor(3, 1)
        controller.screen.print(problem)
        print("CONFIG PROBLEM: " + problem)


def autonomous():
    name = AUTON_ROUTINES[selected_index]
    print("AUTON start: " + name)
    left_side.set_stopping(BRAKE)
    right_side.set_stopping(BRAKE)
    success = True
    try:
        if name == "SHORT":
            success = auton_short()
        elif name == "RIGHT_FULL":
            success = auton_full(1)
        elif name == "LEFT_FULL":
            success = auton_full(-1)
        # "NONE": do nothing
    finally:
        stop_all()

    if success:
        print("AUTON end: success")
    else:
        print("AUTON ABORTED: movement failed")
        brain.screen.set_cursor(5, 1)
        brain.screen.print("AUTON ABORTED - check log")


def user_control():
    left_side.set_stopping(BRAKE)
    right_side.set_stopping(BRAKE)
    brake_modes = (COAST, BRAKE, HOLD)
    brake_index = 0
    left_was_pressed = False
    cycles = 0

    # ONE loop handles everything. Do not start extra Threads: they would keep
    # running during autonomous and fight the routine.
    while True:
        # ---- drive ----
        if DRIVE_MODE == "split_arcade":
            power = apply_deadband(controller.axis3.position())
            turn = apply_deadband(controller.axis1.position())
            left_power = clamp(power + turn, -100, 100)
            right_power = clamp(power - turn, -100, 100)
        else:
            left_power = apply_deadband(controller.axis3.position())
            right_power = apply_deadband(controller.axis2.position())
        left_side.spin(FORWARD, left_power, PERCENT)
        right_side.spin(FORWARD, right_power, PERCENT)

        # one press = one brake-mode change
        pressed = controller.buttonLeft.pressing()
        if pressed and not left_was_pressed:
            brake_index = (brake_index + 1) % 3
            left_side.set_stopping(brake_modes[brake_index])
            right_side.set_stopping(brake_modes[brake_index])
        left_was_pressed = pressed

        # ---- crane (independent of the other mechanisms) ----
        crane_pos = crane.position(DEGREES)
        if controller.buttonR1.pressing() and (CRANE_MAX_DEG is None or crane_pos < CRANE_MAX_DEG):
            crane.spin(FORWARD, CRANE_UP_SPEED, PERCENT)
        elif controller.buttonR2.pressing() and (CRANE_MIN_DEG is None or crane_pos > CRANE_MIN_DEG):
            crane.spin(REVERSE, CRANE_DOWN_SPEED, PERCENT)
        else:
            crane.stop(HOLD)

        # ---- toggle arm ----
        if controller.buttonA.pressing():
            toggle.spin(FORWARD, TOGGLE_SPEED, PERCENT)
        elif controller.buttonB.pressing():
            toggle.spin(REVERSE, TOGGLE_SPEED, PERCENT)
        else:
            toggle.stop(HOLD)

        # ---- claw ----
        if controller.buttonL2.pressing():
            claw.spin(CLAW_CLOSE_DIRECTION, CLAW_DRIVER_SPEED, PERCENT)
        elif controller.buttonL1.pressing():
            claw.spin(CLAW_OPEN_DIRECTION, CLAW_DRIVER_SPEED, PERCENT)
        else:
            claw.stop(HOLD)

        # ---- once a second: temperature warning ----
        cycles += 1
        if cycles >= 1000 // LOOP_MS:
            cycles = 0
            name, temp = hottest_motor()
            if temp >= MOTOR_TEMP_WARN_C:
                warning = "HOT " + name + " " + str(temp) + "C"
                controller.screen.set_cursor(3, 1)
                controller.screen.print(warning)
                print("MOTOR TEMP WARNING: " + warning)

        wait(LOOP_MS, MSEC)

# ============================================================================ #
#  START
# ============================================================================ #

competition = Competition(user_control, autonomous)
pre_auton()