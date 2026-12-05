ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
rviz2
ros2 launch slam_toolbox online_async_launch.py
ros2 run nav2_map_server map_saver_cli -f $HOME/robot_navigation/colcon_ws/map/world_map


cd /opt/ros/jazzy/share/slam_toolbox/config
sudo nano ...

ros2 launch nav2_bringup bringup_launch.py map:=$HOME/robot_navigation/colcon_ws/map/world_map.yaml use_sim_time:=true

sudo cp /opt/ros/jazzy/share/turtlebot3_gazebo/models/turtlebot3_burger/model.sdf /opt/ros/jazzy/share/turtlebot3_gazebo/models/turtlebot3_burger/model.sdf.backup
sudo nano /opt/ros/jazzy/share/turtlebot3_gazebo/models/turtlebot3_burger/model.sdf

sudo cp /opt/ros/jazzy/share/robot_localization/params/ekf.yaml 7_sensor_fustion/config/



***File structure*** 
make readme analysis file structure.
what file connected with other files ...


# 2026-11-29

## Folder Contents
- 


## Description
### .py

---

### .py

---

### .py

---

### .py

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
 
# Terminal 2
 
# Terminal 3

```
 

### .py
```bash
# Terminal 1
 
# Terminal 2
```
 

### .py
```bash
# Terminal 1
 
# Terminal 2

# Terminal 3 
```
 