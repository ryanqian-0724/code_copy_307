# main_robot.py - entry point: creates brain/controller and starts threads
brain = Brain()
controller = Controller(PRIMARY)

drive = Thread(drive_task)
elevator = Thread(elevator_task)
