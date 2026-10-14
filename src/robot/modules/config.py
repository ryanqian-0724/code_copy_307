# ---------------------------------------------------------------------------- #
#  config.py - every tunable number lives here. Edit this file, not the logic.
#  Modules share one flat namespace after bundling, so prefix names clearly.
# ---------------------------------------------------------------------------- #

# ---- Drivetrain (ports/reverse flags taken from src/tank.py) ----------------
DRIVE_LEFT_PORTS = (Ports.PORT1, Ports.PORT11)
DRIVE_RIGHT_PORTS = (Ports.PORT10, Ports.PORT20)
DRIVE_LEFT_REVERSED = True
DRIVE_RIGHT_REVERSED = False
DRIVE_DEADBAND = 15            # percent; template uses 15, tank.py had 0 (drift)
DRIVE_LOOP_MS = 20

# ---- Elevator ---------------------------------------------------------------
# TODO: set to the real ports once the elevator is built.
ELEV_PORTS = (Ports.PORT5, Ports.PORT6)
ELEV_REVERSED = (False, True)  # one motor usually faces the other way
ELEV_GEARSET = GearSetting.RATIO_36_1   # torque for lifting; use 18_1 if too slow
ELEV_MAX_TORQUE_PCT = 100
ELEV_MANUAL_SPEED_PCT = 60
ELEV_PRESET_SPEED_PCT = 80
ELEV_MIN_DEG = 0               # bottom, after homing
ELEV_MAX_DEG = 1000            # top soft limit - MEASURE on the robot
ELEV_PRESETS = {               # degrees above bottom
    "floor": 0,
    "low": 300,
    "mid": 650,
    "high": 1000,
}
ELEV_TEMP_LIMIT_C = 55         # stop driving motors above this
ELEV_LOOP_MS = 20
