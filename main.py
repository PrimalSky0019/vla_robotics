import pybullet as p
import pybullet_data
import time
import requests


API_URL = "Ngrok url " 
CAMERA_WIDTH = 224
CAMERA_HEIGHT = 224

def setup_environment():
    """Starts the physics engine and loads the room/robot."""
    p.connect(p.GUI)
    p.setAdditionalSearchPath(pybullet_data.getDataPath())
    p.setGravity(0, 0, -9.81)
    
    
    p.loadURDF("plane.urdf")
    start_pos = [0, 0, 0]
    start_orientation = p.getQuaternionFromEuler([0, 0, 0])
    robot_id = p.loadURDF("franka_panda/panda.urdf", start_pos, start_orientation, useFixedBase=True)
    
    return robot_id

def capture_camera_frame():
    """Takes a picture from the virtual camera."""
    view_matrix = p.computeViewMatrix(
        cameraEyePosition=[0.8, 0, 0.6], 
        cameraTargetPosition=[0, 0, 0], 
        cameraUpVector=[0, 0, 1]
    )
    projection_matrix = p.computeProjectionMatrixFOV(fov=60, aspect=1.0, nearVal=0.1, farVal=10.0)
    
    camera_data = p.getCameraImage(CAMERA_WIDTH, CAMERA_HEIGHT, view_matrix, projection_matrix)
    
    rgb_image = camera_data[2] 
    return rgb_image

def main():
    print("Initializing Simulation...")
    robot_id = setup_environment()
    print("Environment Active! Press CTRL+C in terminal to stop.")
    
    try:
        while True:
            
            p.stepSimulation()
            time.sleep(1./240.)
            
            
            image_data = capture_camera_frame()
            
            
            command_text = "move to the right"
            
    except KeyboardInterrupt:
        p.disconnect()
        print("\nSimulation Closed cleanly.")

if __name__ == "__main__":
    main()