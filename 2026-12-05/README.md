# 2026-12-05

## Folder Contents
- `5_slam`
```text
5_slam
├── 5_slam
│   └── random_motion.py
├── launch
│   └── slam.launch.py
└── setup.py
```  

- `6_gazebo`
```text
6_gazebo
├── launch
│   └── my_world.launch.py
├── setup.py
└── worlds
    └── custom_world.world
```  

- `7_sensor_fusion`
```text
7_sensor_fusion
├── config
│   └── ekf.yaml
├── launch
│   └── sensor_fusion_slam.launch.py
└── setup.py
```  

- `8_custom_config`
```text
8_custom_config
├── config
│   ├── ekf.yaml
│   ├── mapper_params_online_async.yaml
│   └── turtlebot3_burger_bridge.yaml
├── launch
│   ├── custom_slam.launch.py
│   ├── my_world_edit.launch.py
│   ├── online_async_custom.launch.py
│   └── spawn_my_burger.launch.py
├── models
│   └── turtlebot3_burger
│       ├── model-1_4.sdf
│       ├── model.config
│       └── model.sdf
└── setup.py
```  


## Description
### `5_slam`
#### slam.launch.py
A launch file for running a Turtlebot Burger environment in which the robot moves around in random directions.  
- Robot's name: burger  
  
How does it work:  
- Execute a launch file `turtlebot3_world.launch.py` from package `turtlebot3_gazebo`
- Execute a launch file `online_async_launch.py` from package `slam_toolbox`
- Execute Rviz2 and load the configuration from `~/.rviz2/turtlebot_world_example.rviz`
- Execute `ros2 run 4_transform simple_escape.py`

<br>
 
#### random_motion.py  
Publishes TwistStamped velocity commands to /cmd_vel at 5 Hz with a constant linear.x (0.3) and random angular.z (-2.5 to 1.8).  

---

### `6_gazebo`
#### my_world.launch.py 
A launch file for launches a custom Gazebo world (custom_world.world), spawns a TurtleBot3 at (-2.0, -0.5) with use_sim_time enabled, and starts robot_state_publisher  
  
What does it work:  
- Execute a world which is in 6_gazebo/worlds/custom_world.world
- Execute `gz_sim.launch.py` of the `ros_gz_sim` package  
- Execute `robot_state_publisher.launch.py` of the `turtlebot3_gazebo` package
- Execute `spawn_turtlebot3.launch.py` of the `turtlebot3_gazebo` package

<br>

#### custom_world.world
A custom world include some Obstacles and walls

---

### `7_sensor_fusion`
#### sensor_fusion_slam.launch.py
A launch file that executes an example environment where data from multiple sensors is received, combined and processed using an EKF (Extended Kalman Filter), and then output as a more reliable result.
- Robot's name: burger  
  
How does it work:  
- Set Model as a turtlebot3 burger
- Execute a launch file `turtlebot3_world.launch.py` from package `turtlebot3_gazebo`
- Execute a `ekf_node` from `robot_localization` pakage
- Execute `online_async_launch.py` of the `slam_toolbox` package
- Execute Rviz2 and load the configuration from `~/.rviz2/turtlebot_world_example.rviz`
- Execute `ros2 run 4_transform simple_escape.py`

<br>

#### ekf.yaml
Copied a file from ros2 package and edited it. 
Location of original file: /opt/ros/jazzy/share/robot_localization/params/ekf.yaml  
This configuration runs a 2D Extended Kalman Filter (robot_localization) at 30 Hz to fuse wheel odometry and IMU data for planar localization.  
Wheel Odometry (/odom): Uses X/Y position and X/Y linear velocity; ignores Z, orientation, angular velocity, and linear acceleration.  
IMU (/imu): Uses yaw angular rate (Z) and forward linear acceleration (X) with gravity removal enabled.  

---

### `8_custom_config`
An example structure for managing multiple launch files and configuration files within a single package  

#### launch/custom_slam.launch.py
General execution structure of each file:  

```text
custom_slam.launch.py
    ├ my_world_edit.launch.py
    │           ├ custom_world.world                # (from `6_gazebo`)
    │           ├ robot_state_publisher.launch.py   # (from `turtlebot3_gazebo`)
    │           ├ spawn_my_burger.launch.py         # (from `8_custom_config`)
    │           └ gz_sim.launch.py                  # (from `ros_gz_sim`)
    │
    ├ online_async_custom.launch.py                 
    ├ rviz2
    └ ros2 run 4_transform simple_escape.py
```

<br>  

#### config/ekf.yaml
Original file: /opt/ros/jazzy/share/robot_localization/params/ekf.yaml  
  
This configuration runs a 2D Extended Kalman Filter (robot_localization) at 30 Hz to fuse wheel odometry and IMU data for planar localization.  
Wheel Odometry (/odom): Uses X/Y position and X/Y linear velocity; ignores Z, orientation, angular velocity, and linear acceleration.  
IMU (/imu): Uses yaw angular rate (Z) and forward linear acceleration (X) with gravity removal enabled. 

<br>
  
#### config/mapper_params_online_async.yaml
Original file: /opt/ros/jazzy/share/slam_toolbox/config/mapper_params_online_async.yaml
  
Edit settings:
minimum_time_interval: 0.1     # 0.5 -> 0.1  
minimum_travel_distance: 0.05  # 0.5 -> 0.05  
minimum_travel_heading: 0.05   # 0.5 -> 0.05  
  
resolution: 0.05
<br>
  
#### config/turtlebot3_burger_bridge.yaml
Original file: /opt/ros/jazzy/share/turtlebot3_gazebo/params/turtlebot3_burger_bridge.yaml
  
Comment out the settings below:  
```python
# gz topic published by DiffDrive plugin  
# ros_topic_name: "tf"  
# gz_topic_name: "tf"  
# ros_type_name: "tf2_msgs/msg/TFMessage"  
# gz_type_name: "gz.msgs.Pose_V"  
# direction: GZ_TO_ROS  
```

<br>

#### launch/my_world_edit.launch.py
This launch file initializes the Gazebo simulation environment and spawns the TurtleBot3 (Burger) robot:

- Gazebo Server (`gzserver_cmd`): Starts the physics simulation backend using the `6_gazebo/worlds/custom_world.world` environment
- Gazebo Client (`gzclient_cmd`): Launches the Gazebo GUI frontend
- Robot Spawning (`spawn_turtlebot_cmd`): Spawns the robot at the initial coordinates `(-2.0, -0.5)` via `8_custom_config/launch/spawn_my_burger.launch.py`
- Robot State Publisher (`robot_state_publisher_cmd`): Publishes the robot's TF transforms and joint states

<br>

#### launch/spawn_my_burger.launch.py
Spawn a turtlebot3 burger in world  

<br>
  
#### models
Robots and their configuration files for ROS 2 TurtleBot3  
  


## How to Execute
### 5_slam
Build the package in your ROS2 workspace:
```bash
colcon build
source install/setup.bash
```

```bash
# Terminal 1
ros2 launch 5_slam slam.launch.py
```
 


### 6_gazebo
Build the package in your ROS2 workspace:
```bash
colcon build
source install/setup.bash
```

```bash
# Terminal 1
ros2 launch 6_gazebo my_world.launch.py
```


### 7_sensor_fusion
Build the package in your ROS2 workspace:
```bash
colcon build
source install/setup.bash
```

```bash
# Terminal 1
ros2 launch 7_sensor_fusion sensor_fusion_slam.launch.py
```
 

### 8_custom_config
Build the package in your ROS2 workspace:
```bash
colcon build
source install/setup.bash
```

```bash
# Terminal 1
ros2 launch 8_custom_config custom_slam.launch.py
```
