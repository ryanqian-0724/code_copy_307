# drivetrain.py - tank drive with brake-mode toggle (Left button)

drive_brake_modes = (COAST, BRAKE, HOLD)
drive_brake_index = 0

left_side = MotorGroup(*[Motor(p, GearSetting.RATIO_18_1, DRIVE_LEFT_REVERSED) for p in DRIVE_LEFT_PORTS])
right_side = MotorGroup(*[Motor(p, GearSetting.RATIO_18_1, DRIVE_RIGHT_REVERSED) for p in DRIVE_RIGHT_PORTS])
left_side.set_stopping(COAST)
right_side.set_stopping(COAST)


def drive_apply_deadband(value):
    if abs(value) < DRIVE_DEADBAND:
        return 0
    return value


def drive_cycle_brake():
    global drive_brake_index
    drive_brake_index = (drive_brake_index + 1) % len(drive_brake_modes)
    mode = drive_brake_modes[drive_brake_index]
    left_side.set_stopping(mode)
    right_side.set_stopping(mode)


def drive_task():
    was_pressed = False
    while True:
        left_side.spin(FORWARD, drive_apply_deadband(controller.axis3.position()), PERCENT)
        right_side.spin(FORWARD, drive_apply_deadband(controller.axis2.position()), PERCENT)

        pressed = controller.buttonLeft.pressing()
        if pressed and not was_pressed:
            drive_cycle_brake()
        was_pressed = pressed

        wait(DRIVE_LOOP_MS, MSEC)
