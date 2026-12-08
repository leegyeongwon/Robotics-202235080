# 2026-12-06

## Folder Contents
- `9_navigation`
```text
9_navigation
├── 9_navigation
│   └── __init__.py
├── config
│   └── turtlebot3_burger_bridge.yaml
├── launch
│   ├── my_nav_world.launch.py
│   └── spawn_my_burger_edit.launch.py
├── models
│   └── turtlebot3_burger
│       ├── model-1_4.sdf
│       ├── model.config
│       └── model.sdf
└── setup.py
```   
  
- `10_costmap`
```text
10_costmap
├── 10_costmap
│   └── __init__.py
├── config
│   └── nav2_params.yaml
├── launch
│   └── nav_bringup_costmap.launch.py
└── setup.py
```   



## Description
### `9_navigation`
#### my_nav_world.launch.py
A launch file that opens a map of `6_gazebo` and executes `spawn_my_burger_edit.launch.py`

<br>

#### spawn_my_burger_edit.launch.py
A launch file that connects `turtlebot3_burger_bridge.yaml` (from the `9_navigation`) package with the TurtleBot3 Burger model (from the `models` folder) to spawn the robot into the world.

<br>

#### turtlebot3_burger_bridge.yaml
Modified version of the robot configuration file.  
Comment out the following part of the code

```python
# gz topic published by DiffDrive plugin
#- ros_topic_name: "tf"
#  gz_topic_name: "tf"
#  ros_type_name: "tf2_msgs/msg/TFMessage"
#  gz_type_name: "gz.msgs.Pose_V"
#  direction: GZ_TO_ROS
```


#### models
A folder contains a model file turtlebot3 burger

---

### `10_costmap`
#### nav_bringup_costmap.launch.py
Launch file for draw a localization + costmap using `my_nav_world.launch.py` of `9_navigation` package

- Execute `slam_launch.py` from package `nav2_bringup`
- Execute `localization_launch.py` from package `nav2_bringup`
- Execute `navigation_launch.py` from package `nav2_bringup`
- Use `config/nav2_params.yaml` as configuration file

<br>

#### nav2_params.yaml
A configuration file containing parameters such as the robot's radius, resolution, MPPI critics and algorithms etc...  



## How to Execute
### 9_navigation
Build the package in your ROS2 workspace:
```bash
colcon build
source install/setup.bash
```

```bash
# Terminal 1
ros2 launch 9_navigation my_nav_world.launch.py

# Terminal 2
ros2 launch nav2_bringup bringup_launch.py map:=$HOME/robot_navigation/colcon_ws/map/custom_world.yaml use_sim_time:=true autostart:=true
```

---

### 10_costmap
Build the package in your ROS2 workspace:
```bash
colcon build
source install/setup.bash
```

```bash
# Terminal 1: Open gazebo world and
ros2 launch 9_navigation my_nav_world.launch.py

# Termianl 2
ros2 launch nav2_bringup bringup_launch.py map:=$HOME/robot_navigation/colcon_ws/map/custom_world.yaml use_sim_time:=true autostart:=true

# Terminal 3
ros2 launch 10_costmap nav_bringup_costmap.launch.py
```
