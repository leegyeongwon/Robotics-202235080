# 2026-11-28

## Folder Contents
- `3_lidar`  
```text
3_lidar
 └── 3_lidar
    └── 3_lidar
        ├── simple_escape.py (It is for 2026-11-29 folder, '4_transform' pakage)
        ├── simple_oa.py
        └── simple_yaw_oa.py
```  

## Description
### simple_oa.py
An example code for ROS2. Subscribes to the topic `scan` and publishes the topic `cmd_vel`.

- If the front distance (`scan.ranges[0]`) is at least 0.25, the robot moves forward at 0.2 m/s
- Otherwise, it stops and rotates at 0.5 rad/s toward the side with the larger average distance (left if `left_avg > right_avg`, else right)
- `left_avg` and `right_avg` are calculated from `ranges[:31]` and `ranges[-30:]`, ignoring non-finite values


---

### simple_yaw_oa.py
An example code for ROS2. Subscribes to the topics `scan` and `odom` and publishes the topic `cmd_vel`.

The node starts in the `MOVE` state.

- **MOVE**: moves forward at 0.2 m/s while `scan.ranges[0]` is at least 0.25. Otherwise, it sets a target yaw π/6 toward the side with the larger average distance (left if `left_avg > right_avg`, else right) and changes to `TURN`
- **TURN**: rotates at 0.5 rad/s until the yaw error from `odom` is within 0.05 rad, then returns to `MOVE`

---


## How to Execute

### 1. simple_escape.py, simple_yaw_oa.py, simple_oa.py
Build the package in your ROS2 workspace:
```bash
colcon build
source install/setup.bash
```

Run the following commands in **two separate terminals**:
```bash
# Terminal 1
ros2 launch turtlebot3_gazebo turtlebot3_dqn_stage1.launch.py

# Terminal 2
ros2 run 3_lidar simple_oa    # or simple_yaw_oa 
```