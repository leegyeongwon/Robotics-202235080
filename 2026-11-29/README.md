# 2026-11-29

## Folder Contents
- `4_transform`  
```text

4_transform
    └── 4_transform
        ├── lidar_mapper.py
        ├── processor.py
        ├── simple_escape.py
        ├── tf_dynamic.py
        ├── tf_listener.py
        └── tf_static.py
```  

## Description
### simple_escape.py
A example code for ROS2. Get topics 'scan', 'odom' and publish a topic 'cmd_vel'.

The node is a simple state machine that drives forward, avoids obstacles, and escapes when it seems to be stuck.

#### Sensor
- `front_min`: the minimum distance among the front scan values (`ranges[:31]` and `ranges[-30:]`)
- `left_avg`, `right_avg`: the average distance of the front-left and front-right sectors
- The current yaw is calculated from the orientation quaternion in `odom`

#### States
The node starts in the `MOVE` state.

**MOVE**
- Moves forward at 0.2 m/s while `front_min >= 0.25` 
- When an obstacle is detected, picks the side with the larger average distance (`1`: left, `-1`: right) and stores it in `turn_history`
- `turn_history` keeps at most the 3 most recent turn directions
- If 3 directions are stored and the 0th and 2nd are the same, the robot is considered stuck: the history is cleared and the state changes to `ESCAPE`
- Otherwise, the state changes to `TURN`

**TURN**
- Rotates π/6 in the chosen direction at 0.5 rad/s
- Returns to `MOVE` when the yaw error is within 0.05 rad

**ESCAPE**
1. `BACKUP`: moves backward at 0.1 m/s for 1.5 seconds
2. `TURN`: rotates π/2 toward the side with the larger average distance, then returns to `MOVE`

---


### tf_static.py
A example code for ROS2 node that calculates the coordinates of the laser sensor and the IMU sensor relative to `hello_base_link` and publishes them as static TF.

- The laser sensor `hello_laser` is located at x = 0.2 , y = 0.3 , z = 1.0  from `hello_base_link`.
- The IMU sensor `hello_imu` is located at x = 0.0 , y = 0.0 , z = -1.0  from `hello_base_link`.
- Neither sensor is rotated (quaternion x = 0.0, y = 0.0, z = 0.0, w = 1.0).

---

### tf_listener.py

A example code for ROS2 node that uses TF to calculate the coordinates of the `hello_base_link` origin as seen from the laser sensor frame `hello_laser`, and prints the result every 0.5 seconds.

- The input point is x = 0.0, y = 0.0, z = 0.0 in `hello_base_link`.
- The transformed point is x = -0.2, y = -0.3, z = -1.0 in `hello_laser`.
- If the transform is not yet available, the node prints a `TF not ready` warning.

---


### tf_dynamic.py

A ROS2 node that calculates the coordinates of `hello_base_link` relative to `hello_odom` as it moves in a circle, and publishes them as dynamic TF every 0.1 seconds.

- The position is x = cos(angle) , y = sin(angle) , z = 0.0 , so the circle has a radius of 1.0 .
- The angle starts at 0.0 rad and increases by 0.05 rad every 0.1 seconds (0.5 rad/s, about 12.6 seconds per revolution).
- The frame is not rotated (quaternion x = 0.0, y = 0.0, z = 0.0, w = 1.0).
---


### processor.py

A ROS2 node that subscribes to the topic `scan`, converts each laser scan into 2D points relative to `hello_base_link`, and prints them to the log.

- On every scan, the origin of `hello_base_link` is transformed into the `hello_laser` frame using TF. With the values in `tf_static.py`, the result is x = -0.2, y = -0.3, z = -1.0.
- Each range value is converted from polar to Cartesian coordinates, and the transformed offset is subtracted:
  - x = distance * cos(angle) - transformed_x
  - y = distance * sin(angle) - transformed_y
- Ranges equal to `inf` are skipped.

---

### lidar_mapper.py

A ROS2 node that subscribes to the topic `scan`, transforms the laser points into the `odom` frame using TF, and publishes them as a `MarkerArray` on the topic `lidar_points`.

- Each finite range value is converted into a point in the frame of the scan message (`msg.header.frame_id`), then transformed into `odom`.
- Each point is published as a red sphere with a diameter of 0.05 at z = 0.0, in the namespace `lidar_points`.

---


## How to Execute
### processor.py, lidar_mapper.py
Build the package in your ROS2 workspace:
```bash
colcon build
source install/setup.bash
```
 
Run the following commands in order, each in a **separate terminal** (run `source install/setup.bash` in each one):
```bash
# Terminal 1
ros2 run 4_transform tf_static
 
# Terminal 2 : Gazebo world
export TURTLEBOT3_MODEL=burger
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py    # or turtlebot3_dqn_stage2.launch.py
 
# Terminal 3 : RViz2 
rviz2
 
# Terminal 4
ros2 run 4_transform processor    # or lidar_mapper
```
 

### tf_static.py, tf_listener.py
```bash
# Terminal 1
ros2 run 4_transform tf_static
 
# Terminal 2
ros2 run 4_transform tf_listener
```
 

### tf_dynamic.py
`tf_dynamic` runs on its own. RViz2 is used to see the moving frame.
```bash
# Terminal 1
ros2 run 4_transform tf_dynamic
 
# Terminal 2 : RViz2 
rviz2
 
# Terminal 3 
ros2 run 4_transform tf_static
```
 