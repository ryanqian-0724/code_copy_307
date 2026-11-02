# ---------------------------------------------------------------------------- #
#                                                                              #
#   Module:       main.py      (COMPETITION PROGRAM - set this as python.main) #
#   Project:      SnooX - VEX V5RC 2026-27 "Override"                          #
#                                                                              #
#   This single file contains everything the robot needs in a match:           #
#     1. Driver control   (drive, crane, toggle arm, claw)                     #
#     2. Autonomous       (5 selectable presets, see below)                    #
#     3. Pre-match checks (sensor calibration, wiring check, selector)         #
#                                                                              #
#   HOW A MATCH WORKS                                                          #
#     The field controller starts "autonomous" (15 s, no driver input), then   #
#     "user_control" (driver period). The Competition object at the bottom of  #
#     this file connects those two functions to the field controller.          #
#                                                                              #
#   DRIVER CONTROLS                                                            #
#     Tank drive            axis 3 = left side, axis 2 = right side            #
#     Split arcade          axis 3 = forward/back, axis 1 = turn               #
#                           (choose with DRIVE_MODE in the config)             #
#     Left button           cycle drive brake mode COAST -> BRAKE -> HOLD      #
#     R1 / R2               crane up / down                                    #
#     A / B                 toggle arm forward / reverse                       #
#     L1 / L2               claw close / open                                  #
#     Right button          TEST_MODE only: run the selected autonomous preset #
#                                                                              #
#   AUTONOMOUS PRESETS  (pick with Up / Down BEFORE the match)                 #
#     NONE            do nothing                                               #
#     LEFT_DROP       left start:  flip toggle, drop cone, stop                #
#     LEFT_DROP_MID   left start:  as above, then drive to the middle          #
#     RIGHT_DROP      right start: flip toggle, drop cone, stop                #
#     RIGHT_DROP_MID  right start: as above, then drive to the middle          #
#                                                                              #
#   The selected preset is shown on the controller and the brain screen.       #
#   Up / Down work any time the robot is on, including while it is disabled.   #
#                                                                              #
#   TESTING AUTONOMOUS WITHOUT FIELD CONTROL                                   #
#     Set TEST_MODE = True in the config, run the program, choose a preset     #
#     with Up / Down and press the Right button. The preset runs, then you     #
#     get driver control back. SET TEST_MODE = False BEFORE COMPETITION.       #
#                                                                              #
# ---------------------------------------------------------------------------- #

from vex import *

# ============================================================================ #
#  CONFIG - every number you may want to change lives in this section
# ============================================================================ #

# ---- Autonomous presets -------------------------------------------------------
# Names are kept at 14 characters or fewer so they fit on one line of the
# controller screen (19 characters wide). The order here is the order you step
# through with Up / Down.
AUTON_ROUTINES = (
    "NONE",
    "LEFT_DROP",
    "LEFT_DROP_MID",
    "RIGHT_DROP",
    "RIGHT_DROP_MID",
)
# The preset that is already selected when the program starts. If nobody
# presses Up / Down, this is the one that runs. It must match a name above.
AUTON_DEFAULT = "LEFT_DROP_MID"

# ---- Test mode ------------------------------------------------------------------
# True  = the Right button runs the selected autonomous preset during driver
#         control, so you can test without a competition switch.
# False = the Right button does nothing. USE FALSE AT COMPETITION, otherwise a
#         stray press during the driver period could start autonomous.
# While it is True, the screens show a "TEST MODE ON" reminder at start-up.
TEST_MODE = True

# ---- Drivetrain ---------------------------------------------------------------
DRIVE_MODE = "split_arcade"              # "tank" or "split_arcade"
DRIVE_LEFT_PORTS = (Ports.PORT1, Ports.PORT11)
DRIVE_RIGHT_PORTS = (Ports.PORT10, Ports.PORT20)
DRIVE_LEFT_REVERSED = True               # left motors are mounted facing the other way
DRIVE_RIGHT_REVERSED = False
DRIVE_DEADBAND = 15                      # joystick values below this (in %) count as 0,
                                         # so a stick that does not return to exactly
                                         # centre will not make the robot creep
LOOP_MS = 20                             # how often the driver loop runs

# Used to convert "inches" into "motor degrees" for autonomous driving.
WHEEL_DIAMETER_IN = 4.0
DRIVE_GEAR_RATIO = 84 / 60               # external gearing between motor and wheel.
                                         # MEASURE: command 24 in and check the real
                                         # distance; fix this number if they differ.

# ---- Crane (two motors lift together) --------------------------------------------
CRANE_LEFT_PORT = Ports.PORT12
CRANE_RIGHT_PORT = Ports.PORT19
CRANE_LEFT_REVERSED = True
CRANE_RIGHT_REVERSED = False             # VERIFY: both motors must lift the same way,
                                         # otherwise they fight each other
CRANE_UP_SPEED = 75                      # percent
CRANE_DOWN_SPEED = 50                    # percent (slower going down)
CRANE_MIN_DEG = None                     # Optional soft limits, in degrees measured from
CRANE_MAX_DEG = None                     # where the crane was when the program started.
                                         # None = no limit.

# ---- Toggle arm ---------------------------------------------------------------------
TOGGLE_PORT = Ports.PORT5
TOGGLE_REVERSED = False
TOGGLE_SPEED = 100                       # percent, driver control

# ---- Claw / intake -----------------------------------------------------------------------
CLAW_PORT = Ports.PORT13
CLAW_REVERSED = False
CLAW_DRIVER_SPEED = 75                   # percent, driver control
CLAW_CLOSE_DIRECTION = FORWARD           # spin direction that grips the cone
CLAW_OPEN_DIRECTION = REVERSE            # spin direction that releases it

# ---- Sensors ---------------------------------------------------------------------------------
INERTIAL_PORT = Ports.PORT6              # measures turning; needed for every turn
INERTIAL_CALIBRATE_TIMEOUT_MS = 5000     # give up waiting after this long

# ---- Autonomous driving / turning (PID) ------------------------------------------------------
# PID = the robot slows down smoothly as it approaches its target instead of
# overshooting. Kp is how hard it pushes per unit of error; Kd damps the motion.
# These values come from auton-left.py / auton-right.py.
DRIVE_KP = 0.4
DRIVE_KD = 0.0
DRIVE_MAX_SPEED = 50                     # percent: top speed while driving in auton
DRIVE_TOLERANCE_DEG = 3                  # "close enough", in motor degrees (about 0.1 in)
DRIVE_TIMEOUT_BASE_MS = 1000             # a drive is abandoned after
DRIVE_TIMEOUT_MS_PER_IN = 80             #   BASE + (distance in inches * PER_IN) ms

TURN_KP = 0.4
TURN_KI = 0.0                            # The old files used 0.1, but their integral was
TURN_KD = 0.0                            # reset every loop so it never worked. If turns
TURN_I_ZONE_DEG = 10                     # stop slightly short, raise TURN_KP to 0.5.
TURN_MAX_SPEED = 50                      # percent: top speed while turning in auton
TURN_TOLERANCE_DEG = 2                   # "close enough", in degrees
TURN_TIMEOUT_BASE_MS = 1500              # a turn is abandoned after
TURN_TIMEOUT_MS_PER_DEG = 8              #   BASE + (degrees * PER_DEG) ms

PID_LOOP_MS = 20                         # PID checks the sensors this often
SETTLE_CYCLES = 5                        # must stay "close enough" this many checks in a
                                         # row (5 x 20 ms) before a move counts as done

# ---- Autonomous mechanism timeouts -------------------------------------------------------------
# If the toggle arm or claw gets stuck during autonomous, the routine gives up on
# that move after this long and carries on with the next step. A normal move takes
# well under 1 s, so these only matter when something jams. Each stuck move costs
# this much of the 15 s, so lower them if your routine is tight on time.
TOGGLE_TIMEOUT_MS = 1500
CLAW_TIMEOUT_MS = 1500
SPIN_DONE_TOLERANCE_DEG = 5              # a move counts as finished within this many degrees

# ---- Protection --------------------------------------------------------------------------------------
MOTOR_TEMP_WARN_C = 55                   # show a warning on the controller above this
MOTOR_WATTS = 11                         # power of one V5 Smart Motor
POWER_LIMIT_W = 88                       # game rule: total motor power must be <= 88 W
                                         # (so at most 8 motors)

# ============================================================================ #
#  DEVICES - the physical parts, created from the config above
# ============================================================================ #

brain = Brain()
controller = Controller(PRIMARY)

# Drivetrain: two motors per side, grouped so a side is commanded as one unit.
left_front = Motor(DRIVE_LEFT_PORTS[0], GearSetting.RATIO_18_1, DRIVE_LEFT_REVERSED)
left_back = Motor(DRIVE_LEFT_PORTS[1], GearSetting.RATIO_18_1, DRIVE_LEFT_REVERSED)
right_front = Motor(DRIVE_RIGHT_PORTS[0], GearSetting.RATIO_18_1, DRIVE_RIGHT_REVERSED)
right_back = Motor(DRIVE_RIGHT_PORTS[1], GearSetting.RATIO_18_1, DRIVE_RIGHT_REVERSED)
left_side = MotorGroup(left_front, left_back)
right_side = MotorGroup(right_front, right_back)

# Crane: two motors that always move together.
crane_left = Motor(CRANE_LEFT_PORT, GearSetting.RATIO_18_1, CRANE_LEFT_REVERSED)
crane_right = Motor(CRANE_RIGHT_PORT, GearSetting.RATIO_18_1, CRANE_RIGHT_REVERSED)
crane = MotorGroup(crane_left, crane_right)

toggle = Motor(TOGGLE_PORT, GearSetting.RATIO_18_1, TOGGLE_REVERSED)
toggle.set_position(0, DEGREES)          # the toggle arm starts at its zero position
claw = Motor(CLAW_PORT, GearSetting.RATIO_18_1, CLAW_REVERSED)

inertial = Inertial(INERTIAL_PORT)

# (name, motor) pairs, used by the power check and the temperature warning.
ALL_MOTORS = (
    ("L-front", left_front), ("L-back", left_back),
    ("R-front", right_front), ("R-back", right_back),
    ("crane-L", crane_left), ("crane-R", crane_right),
    ("toggle", toggle), ("claw", claw),
)

# Program state
inertial_ready = False                   # becomes True once the inertial sensor calibrates
selected_index = 0                       # which entry of AUTON_ROUTINES is selected
for _i in range(len(AUTON_ROUTINES)):
    if AUTON_ROUTINES[_i] == AUTON_DEFAULT:
        selected_index = _i

# ============================================================================ #
#  HELPERS
# ============================================================================ #


def clamp(value, low, high):
    """Limit value to the range low..high."""
    return max(low, min(high, value))


def apply_deadband(value):
    """Treat small joystick values as zero (see DRIVE_DEADBAND)."""
    if abs(value) < DRIVE_DEADBAND:
        return 0
    return value


def stop_all():
    """Stop every mechanism. Called when autonomous ends, even after an error."""
    left_side.stop(BRAKE)
    right_side.stop(BRAKE)
    crane.stop(HOLD)
    toggle.stop(HOLD)
    claw.stop(HOLD)


def check_wiring():
    """Return a warning text if two devices share a port or power exceeds 88 W,
    otherwise None. Runs once at start-up and shows on the screens."""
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
    """Return (name, temperature in C) of the hottest motor."""
    best_name = ""
    best_temp = 0
    for name, m in ALL_MOTORS:
        t = m.temperature(TemperatureUnits.CELSIUS)
        if t > best_temp:
            best_temp = t
            best_name = name
    return best_name, best_temp


def show_selection():
    """Show the selected autonomous preset on both screens."""
    name = AUTON_ROUTINES[selected_index]
    brain.screen.clear_screen()
    brain.screen.set_cursor(1, 1)
    brain.screen.print("SnooX  AUTON: " + name)
    controller.screen.clear_screen()
    controller.screen.set_cursor(1, 1)
    controller.screen.print(name)
    controller.screen.set_cursor(2, 1)
    controller.screen.print("Up/Down = change")


def select_next():
    """Up button: go to the next preset (wraps around to the first)."""
    global selected_index
    selected_index = (selected_index + 1) % len(AUTON_ROUTINES)
    show_selection()


def select_previous():
    """Down button: go to the previous preset (wraps around to the last)."""
    global selected_index
    selected_index = (selected_index - 1) % len(AUTON_ROUTINES)
    show_selection()

# ============================================================================ #
#  AUTONOMOUS TOOLS - drive and turn with PID
#
#  Both functions end when the robot has settled on its target OR when their
#  timeout runs out, so a stuck robot can never freeze the whole routine.
# ============================================================================ #


def inches_to_motor_degrees(inches):
    """How many degrees the drive motors must turn to move the robot `inches`."""
    wheel_degrees = inches / (3.14159 * WHEEL_DIAMETER_IN) * 360
    return wheel_degrees / DRIVE_GEAR_RATIO


def drive_position():
    """Average position of both drive sides, in motor degrees."""
    return (left_side.position(DEGREES) + right_side.position(DEGREES)) / 2


def pid_drive(inches):
    """Drive straight for `inches` (negative = backwards) and then stop."""
    target = inches_to_motor_degrees(inches)
    timeout = DRIVE_TIMEOUT_BASE_MS + abs(inches) * DRIVE_TIMEOUT_MS_PER_IN
    left_side.reset_position()           # measure distance from where we are now
    right_side.reset_position()
    previous_error = target - drive_position()
    settled = 0                          # consecutive checks that were "close enough"
    elapsed = 0

    while elapsed < timeout:
        error = target - drive_position()                  # how far from the target
        output = DRIVE_KP * error + DRIVE_KD * (error - previous_error)
        previous_error = error
        output = clamp(output, -DRIVE_MAX_SPEED, DRIVE_MAX_SPEED)
        left_side.spin(FORWARD, output, PERCENT)
        right_side.spin(FORWARD, output, PERCENT)

        if abs(error) <= DRIVE_TOLERANCE_DEG:
            settled += 1
        else:
            settled = 0
        if settled >= SETTLE_CYCLES:
            break                                          # arrived

        wait(PID_LOOP_MS, MSEC)
        elapsed += PID_LOOP_MS

    left_side.stop(BRAKE)
    right_side.stop(BRAKE)


def pid_turn(degrees):
    """Turn on the spot by `degrees` from the current heading, then stop.
    Positive = clockwise, negative = counter-clockwise. Uses the inertial sensor."""
    timeout = TURN_TIMEOUT_BASE_MS + abs(degrees) * TURN_TIMEOUT_MS_PER_DEG
    inertial.reset_rotation()            # current heading becomes 0
    previous_error = degrees - inertial.rotation(DEGREES)
    integral = 0
    settled = 0
    elapsed = 0

    while elapsed < timeout:
        error = degrees - inertial.rotation(DEGREES)       # degrees still to turn
        if abs(error) < TURN_I_ZONE_DEG:
            integral += error            # only build up the I term close to the target
        else:
            integral = 0

        output = TURN_KP * error + TURN_KI * integral + TURN_KD * (error - previous_error)
        previous_error = error
        output = clamp(output, -TURN_MAX_SPEED, TURN_MAX_SPEED)
        left_side.spin(FORWARD, output, PERCENT)           # sides spin in opposite
        right_side.spin(FORWARD, -output, PERCENT)         # directions to turn

        if abs(error) <= TURN_TOLERANCE_DEG:
            settled += 1
        else:
            settled = 0
        if settled >= SETTLE_CYCLES:
            break                                          # arrived

        wait(PID_LOOP_MS, MSEC)
        elapsed += PID_LOOP_MS

    left_side.stop(BRAKE)
    right_side.stop(BRAKE)

# ============================================================================ #
#  AUTONOMOUS MECHANISM MOVES - toggle and claw, with a timeout
#
#  A plain motor.spin_for(...) waits until the move is finished, so a jammed
#  mechanism would freeze the whole routine. These helpers start the move, watch
#  the motor, and give up after the timeout so the next step still runs.
# ============================================================================ #


def spin_motor_for(motor, direction, degrees, speed, timeout_ms, label):
    """Turn `motor` by `degrees` (like spin_for) but never wait longer than
    `timeout_ms`. Returns True if the move finished, False if it timed out."""
    start = motor.position(DEGREES)
    motor.spin_for(direction, degrees, DEGREES, speed, PERCENT, False)   # False = don't wait
    elapsed = 0
    while elapsed < timeout_ms:
        moved = abs(motor.position(DEGREES) - start)
        if moved >= degrees - SPIN_DONE_TOLERANCE_DEG:
            return True                                    # finished normally
        wait(10, MSEC)
        elapsed += 10
    motor.stop(COAST)                    # stuck: cancel the move and release the motor
    print(label + " TIMED OUT - moving on")
    return False


def flip_toggle():
    """Try one full toggle turn; if it stalls, nudge forward and retry once."""
    if spin_motor_for(toggle, REVERSE, 360, 100, TOGGLE_TIMEOUT_MS, "TOGGLE FIRST TRY"):
        return True

    # The first flip did not finish. Move the robot forward a little to unload
    # the toggle, pause, then make one more attempt. Keep this short for auton.
    print("TOGGLE RETRY: nudging forward 2 inches")
    pid_drive(2)
    wait(150, MSEC)

    if spin_motor_for(toggle, REVERSE, 360, 100, TOGGLE_TIMEOUT_MS, "TOGGLE RETRY"):
        print("TOGGLE RETRY SUCCEEDED")
        return True

    print("TOGGLE FAILED AFTER RETRY - continuing auton")
    return False


def drop_cone():
    """Open the claw to drop the cone. Gives up after CLAW_TIMEOUT_MS if stuck."""
    spin_motor_for(claw, CLAW_OPEN_DIRECTION, 180, 100, CLAW_TIMEOUT_MS, "CLAW")

# ============================================================================ #
#  AUTONOMOUS ROUTINES
#
#  Every preset is a complete, stand-alone routine - autonomous() runs exactly
#  ONE of them:
#    *_drop     flip the toggle, drive to the goal, drop the cone, stop
#    *_middle   the same drop steps, then back away and drive to the middle
#
#  Because they are independent, the drop steps are repeated inside each
#  *_middle routine. If you change a drop, change it in BOTH places.
#
#  Distances are in inches, turns in degrees. The match gives 15 seconds in
#  total, so time every preset on the real robot.
# ============================================================================ #


def auton_left_drop():
    """Left start: flip the toggle, drive to the goal, drop the cone."""
    pid_drive(0.85)                                        # small step off the wall
    claw.set_position(0, DEGREES)                          # reset the claw's position counter
    flip_toggle()                                          # flip the toggle (one full turn)
    pid_drive(12)                                          # drive toward the goal
    wait(100, MSEC)                                        # short pause so the robot is still
    pid_turn(-90)                                          # turn left to face the goal
    wait(500, MSEC)
    pid_drive(20)                                          # approach the goal
    wait(1500, MSEC)                                       # pause so the robot is still
    drop_cone()                                            # open the claw: cone dropped


def auton_left_middle():
    """Left start: flip the toggle, drop the cone, then drive to the middle."""
    # ---- drop (same steps as auton_left_drop) ----
    pid_drive(0.85)                                        # small step off the wall
    claw.set_position(0, DEGREES)                          # reset the claw's position counter
    flip_toggle()                                          # flip the toggle (one full turn)
    pid_drive(12)                                          # drive toward the goal
    wait(100, MSEC)                                        # short pause so the robot is still
    pid_turn(-90)                                          # turn left to face the goal
    wait(500, MSEC)
    pid_drive(20)                                          # approach the goal
    wait(1500, MSEC)                                       # pause so the robot is still
    drop_cone()                                            # open the claw: cone dropped

    # ---- middle ----
    wait(1500, MSEC)                                       # let the cone settle
    pid_drive(-20)                                         # back away from the goal
    wait(100, MSEC)
    pid_turn(90)                                           # turn right, back to the start heading
    wait(500, MSEC)
    pid_drive(35)                                          # drive to the middle


def auton_right_drop():
    """Right start: flip the toggle twice, drive to the goal, drop the cone."""
    pid_drive(0.85)                                        # small step off the wall
    claw.set_position(0, DEGREES)                          # reset the claw's position counter
    flip_toggle()                                          # flip the toggle (one full turn)
    pid_drive(2)                                           # small forward/back nudge
    pid_drive(-2)                                          #   between the two flips
    flip_toggle()                                          # flip the toggle again
    pid_drive(12)                                          # drive toward the goal
    wait(100, MSEC)                                        # short pause so the robot is still
    pid_turn(90)                                           # turn right to face the goal
    wait(500, MSEC)
    pid_drive(20)                                          # approach the goal
    wait(1500, MSEC)                                       # pause so the robot is still
    drop_cone()                                            # open the claw: cone dropped


def auton_right_middle():
    """Right start: flip the toggle twice, drop the cone, then drive to the middle."""
    # ---- drop (same steps as auton_right_drop) ----
    pid_drive(0.85)                                        # small step off the wall
    claw.set_position(0, DEGREES)                          # reset the claw's position counter
    flip_toggle()                                          # flip the toggle (one full turn)
    pid_drive(2)                                           # small forward/back nudge
    pid_drive(-2)                                          #   between the two flips
    flip_toggle()                                          # flip the toggle again
    pid_drive(16)                                          # CHECK: auton_right_drop uses 12 here
    wait(100, MSEC)                                        # short pause so the robot is still
    pid_turn(90)                                           # turn right to face the goal
    wait(500, MSEC)
    pid_drive(20)                                          # approach the goal
    wait(1500, MSEC)                                       # pause so the robot is still
    drop_cone()                                            # open the claw: cone dropped

    # ---- middle ----
    wait(1500, MSEC)                                       # let the cone settle
    pid_drive(-20)                                         # back away from the goal
    wait(100, MSEC)
    pid_turn(-90)                                          # turn left, back to the start heading
    wait(500, MSEC)
    pid_drive(35)                                          # drive to the middle

# ============================================================================ #
#  COMPETITION CALLBACKS
# ============================================================================ #


def pre_auton():
    """Runs once when the program starts, before the match: sets up the
    selector, motor modes and the inertial sensor, and shows a status screen."""
    global inertial_ready

    # Up / Down buttons change the autonomous preset (see select_next/previous).
    controller.buttonUp.pressed(select_next)
    controller.buttonDown.pressed(select_previous)

    # What each motor does when it is told to stop.
    left_side.set_stopping(COAST)        # drive rolls freely
    right_side.set_stopping(COAST)
    crane.set_stopping(HOLD)             # crane, toggle and claw lock in place,
    toggle.set_stopping(HOLD)            # so they do not drop or slip when
    claw.set_stopping(HOLD)              # nobody is pressing a button

    # Calibrate the inertial sensor (the robot must be still, takes about 2 s).
    # The timeout stops a missing or broken sensor from freezing the program.
    brain.screen.clear_screen()
    brain.screen.set_cursor(1, 1)
    brain.screen.print("Calibrating inertial...")
    inertial.calibrate()
    waited = 0
    while inertial.is_calibrating() and waited < INERTIAL_CALIBRATE_TIMEOUT_MS:
        wait(50, MSEC)
        waited += 50
    inertial_ready = not inertial.is_calibrating()

    # Status screen: selected preset, sensor, battery, wiring problems.
    show_selection()
    brain.screen.set_cursor(2, 1)
    if inertial_ready:
        brain.screen.print("Inertial: OK")
    else:
        brain.screen.print("INERTIAL FAILED - auton disabled")
    brain.screen.set_cursor(3, 1)
    brain.screen.print("Battery: " + str(brain.battery.capacity()) + "%")
    if TEST_MODE:
        # Loud reminder so TEST_MODE can never be left on by accident.
        brain.screen.set_cursor(5, 1)
        brain.screen.print("TEST MODE ON - set False for comp")
        controller.screen.set_cursor(3, 1)
        controller.screen.print("TEST MODE ON")
    problem = check_wiring()
    if problem is not None:
        brain.screen.set_cursor(4, 1)
        brain.screen.print("CONFIG: " + problem)
        controller.screen.set_cursor(3, 1)
        controller.screen.print(problem)
        print("CONFIG PROBLEM: " + problem)


def autonomous():
    """Runs when the field controller starts the autonomous period."""
    name = AUTON_ROUTINES[selected_index]
    print("AUTON: " + name)

    if name == "NONE":
        return
    if not inertial_ready:
        # Every preset turns, so without the inertial sensor the robot stays put
        # instead of driving blindly.
        print("AUTON SKIPPED: inertial sensor not ready")
        return

    # BRAKE makes the drive stop quickly at the end of each move.
    left_side.set_stopping(BRAKE)
    right_side.set_stopping(BRAKE)
    try:
        if name == "LEFT_DROP":
            auton_left_drop()
        elif name == "LEFT_DROP_MID":
            auton_left_middle()
        elif name == "RIGHT_DROP":
            auton_right_drop()
        elif name == "RIGHT_DROP_MID":
            auton_right_middle()
    finally:
        stop_all()                       # always stop, even if something went wrong
    print("AUTON done")


def user_control():
    """Runs when the field controller starts the driver period."""
    left_side.set_stopping(BRAKE)
    right_side.set_stopping(BRAKE)
    brake_modes = (COAST, BRAKE, HOLD)
    brake_index = 1                      # starts on BRAKE, matching the line above
    left_was_pressed = False             # lets one button press change the mode only once
    right_was_pressed = False            # same idea for the TEST_MODE button
    cycles = 0                           # counts loops, for the once-a-second check

    # ONE loop handles everything. Do not start extra Threads here: they would
    # keep running during autonomous and fight the routine.
    while True:
        # ---- drive ----
        if DRIVE_MODE == "split_arcade":
            power = apply_deadband(controller.axis3.position())    # forward / back
            turn = apply_deadband(controller.axis1.position())     # left / right
            left_power = clamp(power + turn, -75, 75)              # capped at 75 %
            right_power = clamp(power - turn, -75, 75)
        else:                                                      # tank drive
            left_power = apply_deadband(controller.axis3.position())
            right_power = apply_deadband(controller.axis2.position())
        left_side.spin(FORWARD, left_power, PERCENT)
        right_side.spin(FORWARD, right_power, PERCENT)

        # Left button: cycle the drive brake mode, once per press.
        pressed = controller.buttonLeft.pressing()
        if pressed and not left_was_pressed:
            brake_index = (brake_index + 1) % 3
            left_side.set_stopping(brake_modes[brake_index])
            right_side.set_stopping(brake_modes[brake_index])
        left_was_pressed = pressed

        # ---- crane: R1 up, R2 down, otherwise hold position ----
        crane_pos = crane.position(DEGREES)
        if controller.buttonR1.pressing() and (CRANE_MAX_DEG is None or crane_pos < CRANE_MAX_DEG):
            crane.spin(FORWARD, CRANE_UP_SPEED, PERCENT)
        elif controller.buttonR2.pressing() and (CRANE_MIN_DEG is None or crane_pos > CRANE_MIN_DEG):
            crane.spin(REVERSE, CRANE_DOWN_SPEED, PERCENT)
        else:
            crane.stop(HOLD)

        # ---- toggle arm: A forward, B reverse ----
        if controller.buttonA.pressing():
            toggle.spin(FORWARD, TOGGLE_SPEED, PERCENT)
        elif controller.buttonB.pressing():
            toggle.spin(REVERSE, TOGGLE_SPEED, PERCENT)
        else:
            toggle.stop(HOLD)

        # ---- claw: L1 close, L2 open, otherwise hold the grip ----
        if controller.buttonL1.pressing():
            claw.spin(CLAW_CLOSE_DIRECTION, CLAW_DRIVER_SPEED, PERCENT)
        elif controller.buttonL2.pressing():
            claw.spin(CLAW_OPEN_DIRECTION, CLAW_DRIVER_SPEED, PERCENT)
        else:
            claw.stop(HOLD)

        # ---- TEST_MODE only: Right button runs the selected autonomous preset ----
        # One press = one run. The robot cannot be driven until the routine
        # finishes (every move has a timeout, so it always ends).
        test_pressed = controller.buttonRight.pressing()
        if TEST_MODE and test_pressed and not right_was_pressed:
            autonomous()
            # autonomous() left the drive in BRAKE; put back the driver's choice.
            left_side.set_stopping(brake_modes[brake_index])
            right_side.set_stopping(brake_modes[brake_index])
        right_was_pressed = test_pressed

        # ---- once a second: warn about hot motors ----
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
#  START - these two lines must stay at the very bottom of the file
# ============================================================================ #

competition = Competition(user_control, autonomous)   # hook up to the field controller
pre_auton()                                           # run the start-up checks