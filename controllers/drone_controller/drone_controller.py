from controller import Supervisor

# You only need to initialize the Supervisor. 
# It has all the features of a Robot + extra powers.
robot = Supervisor()
timestep = int(robot.getBasicTimeStep())

# Find the person using the exact name we gave them in the Scene Tree
person = robot.getFromDef("TargetPerson")

if person is None:
    print("ERROR: Cannot find TargetPerson! Did you name the person correctly in the Scene Tree?")
else:
    print("SUCCESS: Drone has locked onto the person!")

# Main loop
while robot.step(timestep) != -1:
    if person is None:
        continue
        
    # Get the person's exact X, Y, Z position
    x, y, z = person.getPosition()
    
    # Print it to the Webots console (Look at the bottom panel of Webots to see this)
    print(f"Person is at X: {x:.2f}, Y: {y:.2f}, Z: {z:.2f}")