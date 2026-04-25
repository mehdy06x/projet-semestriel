from controller import Robot
import time

robot = Robot()
timestep = int(robot.getBasicTimeStep())

# Get the robot itself
self_node = robot.getSelf()

# Start a timer
start_time = robot.getTime()

while robot.step(timestep) != -1:
    # Walk forward at 0.1 meters per second
    current_time = robot.getTime()
    distance = (current_time - start_time) * 0.1

    # Set new position (Walk along X axis)
    # You can change the '0' to '1' or '2' to change direction
    current_pos = self_node.getPosition()
    self_node.setPosition([distance, current_pos[1], current_pos[2]])