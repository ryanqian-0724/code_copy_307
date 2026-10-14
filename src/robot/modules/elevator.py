# elevator.py - manual (L1/L2) + preset (X/Y/A/B) elevator with soft limits
#
# Position is measured in degrees from the bottom. Home the elevator at
# the bottom before every match (or press Right to zero it there).

elev_motors = MotorGroup(*[Motor(p, ELEV_GEARSET, r) for p, r in zip(ELEV_PORTS, ELEV_REVERSED)])
elev_motors.set_max_torque(ELEV_MAX_TORQUE_PCT, PERCENT)
elev_motors.set_stopping(HOLD)
elev_motors.set_position(0, DEGREES)

elev_target = None   # None = manual control, number = holding a preset


def elev_clamp(deg):
    return max(ELEV_MIN_DEG, min(ELEV_MAX_DEG, deg))


def elev_go_to(name):
    global elev_target
    elev_target = elev_clamp(ELEV_PRESETS[name])
    elev_motors.spin_to_position(elev_target, DEGREES, ELEV_PRESET_SPEED_PCT, PERCENT, False)


def elev_too_hot():
    return elev_motors.temperature(CELSIUS) >= ELEV_TEMP_LIMIT_C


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
            elev_target = None                      # manual overrides preset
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
