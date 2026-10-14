# SnooX Codebase Overview

*Written 2026-10-14. Describes the repository as provided in `snoox-main.zip`, plus one new file, `src/robot.py`.*

**Game:** 2026-2027 *Override* (see `core-rules.md`). **Platform:** VEX V5, Python, VEX VS Code extension. **Project name:** SnooX, program slot 8.

---

## 1. Summary: what is new compared to the original

| Area | Original repo | This version |
|---|---|---|
| Robot code | Several independent single-file programs in `src/` (tank, arcade, split arcade, PID, template) | Same files, **untouched**, plus **one new file: `src/robot.py`** |
| Elevator / crane | Not implemented (strategy log chose "automatic height" crane, no code) | In `robot.py`: manual control, presets, soft limits, torque cap, overheat cut-out |
| Tunable numbers | Hard-coded in every file | One CONFIG block at the top of `robot.py` |
| Drive style | One program per style | `DRIVE_MODE = "tank"` or `"split_arcade"` in `robot.py` |
| Build procedure | Set the file in settings, build | **Same.** No extra steps, no bundler, no generated files |
| Documentation | Wiki: rules, git, setup, howto | Wiki now also has this file |

**No existing file was modified or deleted.** Known problems in the existing files are in section 6; they were deliberately not changed silently.

---

## 2. Repository layout

```
snoox-main/
|-- .gitignore                     ignores .vscode/ (but a .vscode/ folder is present in the zip)
|-- .vscode/
|   |-- extensions.json            recommends ms-python.python
|   `-- vex_project_settings.json  VEX extension settings: slot 8, SDK V5_1_0_1_25, main = src/tank.py
|-- readme.md                      invite note for the ProtoDock organisation / snoox teams
|-- vexproject.json                project metadata (name SnooX, platform V5, language Python)
|-- Testing.py                     notes/checklist of things to test (brain, controller, radio, motor, AI vision)
|-- Testing_motor.py               first motor experiment: spin and spin_for
|-- docs/
|   |-- logs/coding/week-1..3.md   per-person coding logs
|   |-- logs/strategy/week-1.md    rules review log
|   `-- wiki/
|       |-- core-rules.md          game rules cheat sheet
|       |-- git-and-github-workflow.md
|       |-- howto.md               Markdown guide
|       |-- setup-guide.md         first-time setup (Scoop, Git, VS Code, VEX extension)
|       `-- codebase-overview.md   <- this file (NEW)
`-- src/
    |-- tank.py                    tank drive + brake-mode toggle   (current project main)
    |-- arcade.py                  arcade drive
    |-- split-arcade.py            split-arcade drive + brake toggle
    |-- drive_pid.py               PID drive-distance experiment
    |-- main.py                    split-arcade variant using threads
    |-- main-template.py           VEX example-style template (drive + arm + claw + aux)
    |-- test_controller_deadband.py  prints joystick axes for finding drift
    `-- robot.py                   (NEW) full robot: drivetrain + elevator, one file
```

---

## 3. The existing code (unchanged)

All programs start with `from vex import *`, create a `Brain()` and usually a `Controller()`, define motors with `Motor(port, gear_ratio, reversed)`, and run control loops in `Thread`s. They are **alternatives**, not parts of one program: the extension builds whichever file is set as `python.main`.


| File | What it does | Controls | Notes |
|---|---|---|---|
| `tank.py` | Left stick (axis 3) drives left side, right stick (axis 2) drives right side. Left button cycles brake mode COAST, HOLD, BRAKE. Deadband variable, set to 0. | Axis 3, axis 2, Left button | Currently the project main. Has a bug (6.1). |
| `arcade.py` | Axis 3 = throttle, axis 1 = turn; left = throttle + turn, right = throttle - turn. | Axis 3, axis 1 | Has a bug (6.2). No deadband. |
| `split-arcade.py` | Arcade math plus deadband and the brake toggle. | Axis 3, axis 1, Left button | Has a bug (6.3). |
| `main.py` | Split arcade using raw motors (no groups), deadband 15, `sleep(10)`. Header comment says `split-arcade.py`. | Axis 3, axis 1 | Works as written. |
| `main-template.py` | Tank drive plus arm, claw and two aux motors on buttons (L1/L2, R1/R2, Up/Down, A/B), `MAX_SPEED = 40`, claw torque capped at 25 %. | Tank sticks + 8 buttons | Source of the deadband 15 value. Different ports from `tank.py`. |
| `drive_pid.py` | Drives a target of 1127.9 degrees (about 1 m with 4 in wheels) with P and D terms. | None (runs once) | `Kp`, `Ki`, `Kd` are all 0.0; `Ki` is never used (6.4). |
| `test_controller_deadband.py` | Prints all four joystick axes forever so drift can be measured. | Read-only | Useful for choosing the deadband. |
| `Testing.py` | Text notes: things to test (brain, controller, radio, motor, AI vision). | n/a | Not runnable code in any useful sense. |
| `Testing_motor.py` | `spin` at 120 RPM and `spin_for` 90 degrees on port 1. | n/a | Early experiment. |

### Port map used by the existing programs

All drive motors are `RATIO_18_1` on ports 1, 10, 11 and 20, but **which side each port belongs to differs between files**:

| File | Left side | Right side |
|---|---|---|
| `tank.py`, `split-arcade.py` | 1 and 11 (reversed) | 10 and 20 |
| `drive_pid.py` | 10 and 1 (reversed) | 20 and 11 |
| `arcade.py` | 20 and 10 (reversed) | 11 and 1 |
| `main.py` | 1 and 10 | 20 and 11 (reversed) |
| `main-template.py` | 1 and 11 | 10 and 20 (reversed) |

`tank.py` and `split-arcade.py` have the **verified-correct** mapping (left 1 and 11 reversed, right 10 and 20). The new `src/robot.py` uses exactly that. The other files' maps are older experiments.

---

## 4. The new file: `src/robot.py`

One self-contained program, same style as the others (`from vex import *`, motors, `Thread`s). It is organised in labelled sections:

1. **CONFIG**: every number you may want to change.
2. **DEVICES**: brain, controller, drive motor groups, elevator motor group.
3. **DRIVETRAIN**: `drive_task()` thread.
4. **ELEVATOR**: `elevator_task()` thread and helpers.
5. **START**: starts the two threads.

### 4.1 CONFIG

| Group | Names | Meaning |
|---|---|---|
| Drivetrain | `DRIVE_MODE` ("tank" or "split_arcade"), `DRIVE_LEFT_PORTS` (1, 11), `DRIVE_RIGHT_PORTS` (10, 20), `DRIVE_LEFT_REVERSED` (True), `DRIVE_RIGHT_REVERSED` (False), `DRIVE_DEADBAND` (15), `DRIVE_LOOP_MS` (20) | Ports and reverse flags are from `tank.py` / `split-arcade.py` |
| Elevator wiring | `ELEV_PORTS` (5, 6), `ELEV_REVERSED` (False, True), `ELEV_GEARSET` (36:1) | **Placeholders**, set to the real build |
| Elevator motion | `ELEV_MAX_TORQUE_PCT` (100), `ELEV_MANUAL_SPEED_PCT` (60), `ELEV_PRESET_SPEED_PCT` (80), `ELEV_LOOP_MS` (20) | Speed and force |
| Elevator range | `ELEV_MIN_DEG` (0), `ELEV_MAX_DEG` (1000), `ELEV_PRESETS` (floor 0, low 300, mid 650, high 1000) | Degrees above the bottom. **Placeholders, measure on the robot** |
| Protection | `ELEV_TEMP_LIMIT_C` (55) | Elevator stops above this temperature |

### 4.2 Drivetrain

- `left_side` and `right_side` are `MotorGroup`s built from the config ports; both start in COAST like the originals.
- **Tank mode:** axis 3 drives the left side, axis 2 the right side.
- **Split arcade mode:** axis 3 is forward/back, axis 1 is turn; left = power + turn, right = power - turn, clamped to -100..100. (This is the calculation that `split-arcade.py` is missing, see 6.3.)
- Deadband (default 15) is applied to the joystick inputs in both modes.
- The Left button cycles the stopping mode COAST, BRAKE, HOLD. It acts once per press (edge-triggered), same behavior as `tank.py` but without global flag variables.

### 4.3 Elevator

Uses a `MotorGroup` so two motors move together. Position is in **degrees from the bottom**.

| Input | Action |
|---|---|
| L1 (hold) | Up at `ELEV_MANUAL_SPEED_PCT`, stops at `ELEV_MAX_DEG` |
| L2 (hold) | Down, stops at `ELEV_MIN_DEG` |
| X / A / B / Y | Go to preset floor / low / mid / high (non-blocking `spin_to_position`) |
| Right | Re-zero the position (use with the elevator physically at the bottom) |
| Release manual | Elevator holds position (HOLD stopping mode) |

Safety behavior:
- **Soft limits:** manual movement stops at the min/max degrees; presets are clamped to the range.
- **Torque cap:** `set_max_torque` (VEX default is 50 %; here 100 % for lifting, lower it if the mechanism can jam).
- **Overheat:** above `ELEV_TEMP_LIMIT_C` the group coasts, "ELEV HOT" prints on the controller, and control resumes once it cools.
- Manual input cancels a running preset.
- Preset buttons are edge-triggered, so holding one sends a single move command instead of one every 20 ms.

**Limitation:** position starts at 0 whenever the program starts, so the elevator **must start at the bottom** (or be re-zeroed with Right). There is no limit switch or stall-detect homing yet.

### 4.4 Controller map

| Control | Function |
|---|---|
| Axis 3 / Axis 2 | Left / right drive (tank) |
| Axis 3 / Axis 1 | Forward-back / turn (split arcade) |
| Left button | Cycle brake mode |
| L1 / L2 | Elevator up / down |
| X / A / B / Y | Elevator floor / low / mid / high |
| Right button | Zero elevator position |

---

## 5. How to build and run

1. Pull the repo and open it in VS Code with the VEX extension (see `setup-guide.md`).
2. Edit the CONFIG block at the top of `src/robot.py` (elevator ports and heights at minimum).
3. Set `python.main` in `.vscode/vex_project_settings.json` to `src/robot.py` (currently `src/tank.py`; this was **not** changed in the repo). The same file is what you build and download to slot 8.

To go back to an older program, point `python.main` at that file. Adding a subsystem later just means adding another section and `Thread` to `robot.py`.

### First-run checklist
- Check each drive motor's spin direction; flip a reverse flag in CONFIG if needed.
- Run `test_controller_deadband.py` to see drift and adjust `DRIVE_DEADBAND`.
- Elevator at the bottom, power on, then test slowly: manual up and down before presets.
- Measure the real top position in degrees (watch `elev_motors.position(DEGREES)`) and set `ELEV_MAX_DEG` and the presets.
- Check total motor power (see 7).

---

## 6. Known issues in the existing files (not fixed)

1. **`src/tank.py`**: `MotorGroup(motor1, motor2)` and `(motor3, motor4)` refer to names that do not exist. The motors are called `motorLeftUp`, `motorLeftDown`, `motorRightUp`, `motorRightDown`. It will raise `NameError` at startup, and it is the configured project main. Also `deadband = 0` means no drift protection.
2. **`src/arcade.py`**: `MotorGroup(left_up_motor, ...)` uses names that do not exist (the motors are named `motorLeftUp` etc.). No deadband.
3. **`src/split-arcade.py`**: the loop reads `power` and `turn`, but then uses `left_power` and `right_power` without ever computing them (`power + turn`, `power - turn`), and `deadband = 0`.
4. **`src/drive_pid.py`**: `Ki` is declared but not used; `Kp`, `Kd` are 0.0 so the robot will not move; `pid_drive()` is called at import time and blocks (not in a thread); `previous_error` is set to the same value as `error` at the start, which is fine, but the derivative term is not time-scaled.
5. **`src/main.py`**: header comment names `split-arcade.py` and a different author. Cosmetic.
6. **`.gitignore`** lists `.vscode/`, yet the zip includes `.vscode/`. Either remove it from git or accept that it is local-only.
7. **Port maps differ between files** (section 3), so the files cannot all be right for one robot.

---

## 7. Rules that constrain the code

From `core-rules.md`:
- **88 W total motor power**, and installed-but-unconnected motors count. A V5 Smart Motor is 11 W, so the legal maximum is **8 motors**. `robot.py` uses 4 drive + 2 elevator = 6, leaving room for **2 more** (for example intake or claw).
- Robot must start within 18 x 18 x 18 in, so the elevator has to start retracted. This matches the "must start at the bottom" homing limitation above.
- Driver control and autonomous have separate rules; **no autonomous routine exists yet** in any file.

---

## 8. Suggested next steps

- Fix or retire the broken files in section 6, or replace them with `src/robot.py` and delete duplicates.
- Add an intake / claw section (spinning wheels were chosen in the strategy log) and an autonomous routine to `robot.py`.
- Add limit-switch or stall-based elevator homing.
- Turn `drive_pid.py` into a reusable `drive_to(distance)` function inside `robot.py` once tuned.
- Log this work in `docs/logs/coding/week-3.md`.
