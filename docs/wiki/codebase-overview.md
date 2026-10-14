# SnooX Codebase Overview

*Written 2026-10-14. Describes the repository as provided in `snoox-main.zip`, plus the new `src/robot/` package added on top of it.*

**Game:** 2026-2027 *Override* (see `core-rules.md`). **Platform:** VEX V5, Python, VEX VS Code extension. **Project name:** SnooX, program slot 8.

---

## 1. Summary: what is new compared to the original

| Area | Original repo | This version |
|---|---|---|
| Robot code layout | Several independent single-file programs in `src/` (tank, arcade, split arcade, PID, template) | Same files, **untouched**, plus a new modular package `src/robot/` |
| Elevator / crane | Not implemented (strategy log chose "automatic height" crane, no code) | New `elevator.py` with manual control, presets, soft limits, torque cap and overheat cut-out |
| Tunable numbers | Hard-coded in every file | All in `src/robot/modules/config.py` |
| Multi-file support | None; every program is self-contained | `src/robot/bundle.py` merges modules into one file (`dist/robot.py`) because the VEX extension builds one `.py` file only |
| Documentation | Wiki: rules, git, setup, howto | Wiki now also has this file |

**No existing file was modified or deleted.** Known problems in the existing files are listed in section 6 so the team can decide how to fix them; they were deliberately not changed silently.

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
    |-- tank.py                    tank drive + brake-mode toggle   (project main)
    |-- arcade.py                  arcade drive
    |-- split-arcade.py            split-arcade drive + brake toggle
    |-- drive_pid.py               PID drive-distance experiment
    |-- main.py                    split-arcade variant using threads
    |-- main-template.py           VEX example-style template (drive + arm + claw + aux)
    |-- test_controller_deadband.py  prints joystick axes for finding drift
    `-- robot/                     (NEW)
        |-- bundle.py              merges modules into one file
        |-- modules/
        |   |-- config.py          all tunables
        |   |-- drivetrain.py      tank drive + brake toggle
        |   |-- elevator.py        elevator subsystem
        |   `-- main_robot.py      brain, controller, thread start-up
        `-- dist/robot.py          GENERATED bundle to download to the brain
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

The new `src/robot/` package uses the `tank.py` mapping, because `tank.py` is the project main. **Check the real robot wiring before first run.**

---

## 4. The new `src/robot/` package

### 4.1 Why a package and a bundler

The VEX extension builds **one selected `.py` file**. Sibling `import config` style imports do not work on the brain, so splitting code across files would normally be impossible. `bundle.py` solves this: it concatenates the modules in a fixed order into `dist/robot.py`, which is the single file you build and download.

Consequence: all modules share **one flat namespace** after bundling. That is why names are prefixed (`drive_`, `elev_`) and why the bundler checks for collisions.

### 4.2 `bundle.py`

Run from anywhere with a normal PC Python (not on the brain):

```
python src/robot/bundle.py
```

What it does:

1. Reads the modules listed in `ORDER` (`config`, `drivetrain`, `elevator`, `main_robot`). **Order matters**: `config` first (everything uses it), `main_robot` last (it starts the threads).
2. Parses each module with `ast` and collects its top-level names (functions, classes, assigned variables).
3. **Fails the build** if two modules define the same name, or if a module contains a local `import` (unsupported on the brain). Imports from `vex` are allowed.
4. Removes each module's own `from vex import *` and writes a single one at the top of the output.
5. Writes `dist/robot.py` and checks that the result is valid Python.

To add a new subsystem: create `modules/<name>.py`, prefix its names, add `"<name>"` to `ORDER` before `"main_robot"`, create its `Thread` in `main_robot.py`, then re-run the bundler.

`dist/robot.py` is **generated**: do not edit it by hand, your changes will be overwritten. Edit `modules/` and re-bundle.

### 4.3 `modules/config.py`

Only constants. Uses `Ports`, `GearSetting` at import time, which is fine because the bundle imports `vex` first.

| Group | Names | Meaning |
|---|---|---|
| Drivetrain | `DRIVE_LEFT_PORTS`, `DRIVE_RIGHT_PORTS`, `DRIVE_LEFT_REVERSED`, `DRIVE_RIGHT_REVERSED`, `DRIVE_DEADBAND` (15), `DRIVE_LOOP_MS` (20) | Wiring and joystick handling |
| Elevator wiring | `ELEV_PORTS` (5, 6), `ELEV_REVERSED` (False, True), `ELEV_GEARSET` (36:1) | **Placeholders**, set to the real build |
| Elevator motion | `ELEV_MAX_TORQUE_PCT` (100), `ELEV_MANUAL_SPEED_PCT` (60), `ELEV_PRESET_SPEED_PCT` (80), `ELEV_LOOP_MS` (20) | Speed and force |
| Elevator range | `ELEV_MIN_DEG` (0), `ELEV_MAX_DEG` (1000), `ELEV_PRESETS` (floor 0, low 300, mid 650, high 1000) | Degrees above the bottom. **Placeholders, measure on the robot** |
| Protection | `ELEV_TEMP_LIMIT_C` (55) | Elevator stops above this temperature |

### 4.4 `modules/drivetrain.py`

- Builds `left_side` and `right_side` `MotorGroup`s from the config ports.
- `drive_task()` (runs as a thread): axis 3 drives the left side, axis 2 the right side, each through `drive_apply_deadband()`.
- The Left button cycles the stopping mode COAST, BRAKE, HOLD through `drive_cycle_brake()`. It is edge-triggered (acts once per press), same behavior as `tank.py` but without the global flags.
- Starts in COAST like the original.

### 4.5 `modules/elevator.py`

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
- **Torque cap:** `set_max_torque` (default VEX torque is 50 %, here 100 % for lifting, lower it if the mechanism can jam).
- **Overheat:** above `ELEV_TEMP_LIMIT_C` the group coasts, "ELEV HOT" prints on the controller, and normal control resumes once it cools.
- Manual input cancels a running preset.
- Preset buttons are edge-triggered, so holding one sends a single move command instead of one every 20 ms.

**Limitation:** the position starts at 0 whenever the program starts, so the elevator **must start at the bottom** (or be re-zeroed with Right). There is no limit switch or stall-detect homing yet.

### 4.6 `modules/main_robot.py`

Creates `brain` and `controller` (`Controller(PRIMARY)`), then starts `drive = Thread(drive_task)` and `elevator = Thread(elevator_task)`. The drive and elevator modules use `controller` only inside their functions, so it is fine that it is defined later in the bundle, as long as the threads start after it exists.

### 4.7 Controller map (new package)

| Control | Function |
|---|---|
| Axis 3 / Axis 2 | Left / right drive (tank) |
| Left button | Cycle brake mode |
| L1 / L2 | Elevator up / down |
| X / A / B / Y | Elevator floor / low / mid / high |
| Right button | Zero elevator position |

---

## 5. How to build and run

1. Pull the repo and open it in VS Code with the VEX extension (see `setup-guide.md`).
2. Edit `src/robot/modules/config.py` for the real ports and elevator numbers.
3. Run `python src/robot/bundle.py`.
4. Set `python.main` in `.vscode/vex_project_settings.json` to `src/robot/dist/robot.py` (currently `src/tank.py`). This was **not** changed in the repo.
5. Build and download to slot 8 using the extension.

To go back to the older programs, point `python.main` at the file you want.

### First-run checklist
- Put each motor on its expected port and check the spin direction; flip a reverse flag in `config.py` if needed.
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
- **88 W total motor power**, and installed-but-unconnected motors count. A V5 Smart Motor is 11 W, so the legal maximum is **8 motors**. The new package uses 4 drive + 2 elevator = 6, leaving room for **2 more** (for example intake or claw).
- Robot must start within 18 x 18 x 18 in, so the elevator has to start retracted. This matches the "must start at the bottom" homing limitation above.
- Driver control and autonomous have separate rules; **no autonomous routine exists yet** in any file.

---

## 8. Suggested next steps

- Fix or retire the broken files in section 6, or replace them with `src/robot/` and delete duplicates.
- Decide on a single port map and update `config.py`.
- Add an intake / claw module (spinning wheels were chosen in the strategy log) and an autonomous module following the same pattern.
- Add limit-switch or stall-based elevator homing.
- Turn `drive_pid.py` into a reusable `drive_to(distance)` function in a module once tuned.
- Log this work in `docs/logs/coding/week-3.md`.
