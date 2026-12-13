# Theoretical Background

## Project 1: LiDAR-Based Obstacle Detection & Autonomous Avoidance

### 1. LiDAR

LiDAR is a sensing technology that uses laser beams to measure the distance between a sensor and surrounding objects. By collecting distance measurements across multiple angles, a 360-degree LiDAR sensor can detect obstacles and identify their relative positions around the robot.

### 2. Obstacle Avoidance

Obstacle avoidance is the process of detecting obstacles and selecting an appropriate movement direction to prevent collisions.

In this project, the robot compares the measured distance with a predefined threshold of 100 mm (10 cm). When an obstacle is detected within this range in front of the robot, it stops and evaluates the surrounding space to determine an appropriate avoidance direction.

### 3. Finite State Machine (FSM)

A Finite State Machine (FSM) is a control model in which a system operates through a set of predefined states and transitions between them according to specific conditions.

This project uses five states:

- **GO_FRONT:** Moves the robot forward.
- **STOP:** Stops the robot and evaluates surrounding obstacles.
- **GO_RIGHT:** Moves the robot to the right.
- **GO_LEFT:** Moves the robot to the left.
- **GO_BACK:** Moves the robot backward when both sides are blocked.

The FSM provides a simple and structured way to manage the robot's movement and obstacle avoidance behavior.

---

## Project 2: ROS 2 Nav2-Based Autonomous Navigation

### 1. ROS 2

ROS2 is a robotics middleware that provides communication and software infrastructure for developing robotic applications.

It enables independent software components, called nodes, to communicate through mechanisms such as Topics, Services, and Actions.

In this project, ROS 2 provides the foundation for integrating robot simulation, navigation, path planning, and control components.

### 2. Costmap

A Costmap is a grid-based representation of the environment that assigns traversal costs to different areas based on obstacles and their proximity.

Nav2 uses two main types of costmaps:

- **Global Costmap:** Represents the environment for global path planning and helps determine a feasible route toward the goal.
- **Local Costmap:** Represents the robot's nearby environment and supports local navigation and obstacle avoidance.

The robot's footprint or radius and the inflation radius influence how much space the navigation system considers necessary for safe movement.

### 3. Path Planning and Path Following

Autonomous navigation generally involves two main processes:

- **Global Path Planning:** Calculates a route from the robot's current position to the target destination.
- **Local Path Following:** Generates control commands to move the robot along the planned route while responding to nearby obstacles.

This project uses Nav2's planning and control components to perform these tasks.

### 4. MPPI Controller

MPPI is a sampling-based model predictive control method.

It generates multiple candidate control sequences, predicts their corresponding future trajectories, and evaluates them using a cost function. The resulting costs are used to determine an appropriate control input.

In Nav2, the MPPI Controller is used for local trajectory generation and robot motion control.

Its behavior can be adjusted through different critics, which evaluate factors such as path alignment, obstacle proximity, and forward movement preference.

### 5. Behavior Tree (BT)

A Behavior Tree is a hierarchical control structure used to organize and manage complex robot behaviors.

It consists of different types of nodes, including:

- **Sequence:** Executes child nodes in order until one fails.
- **Fallback:** Tries alternative child nodes until one succeeds.
- **Recovery:** Executes recovery behaviors when navigation fails.

Nav2 uses Behavior Trees to coordinate navigation tasks, including path planning, path following, and recovery actions.

In this project, the default navigation Behavior Tree was modified to improve the robot's ability to handle navigation failures.



# Project1: Simple LIDAR Obstacle Detection & Autonomous Avoidance
https://github.com/user-attachments/assets/f7a4cccc-fa78-4b49-8c11-5ba997d83475

## Dependencies
- Arduino IDE
- ESP32 Arduino Core
- ESP32 Board Support Package

## Description

ESP32, 360° LIDAR sensor, and 4 DC motors are used to implement basic obstacle detection and avoidance.

The robot moves forward by default. When an obstacle is detected within 10 cm in front of the robot, it stops and checks the left and right sides. If either side is clear, the robot moves in that direction. If both sides are blocked, the robot moves backward before resuming forward movement.

### Motor Configuration

The motors are controlled through 8 GPIO pins using a motor driver.

* **Front Right Motor (FR):** `[26, 25]` → `[forward, backward]`
* **Front Left Motor (FL):** `[19, 27]` → `[forward, backward]`
* **Rear Right Motor (RR):** `[23, 12]` → `[forward, backward]`
* **Rear Left Motor (RL):** `[0, 15]` → `[forward, backward]`

### LIDAR Configuration

* **LIDAR RX Pin:** GPIO 16
* **Serial Communication:** UART (`Serial2`)
* **Measurement Range:** 360°
* **Obstacle Detection Limit:** `100 mm` (10 cm)

The LIDAR data is received angles from 0° to 359°.

### Obstacle Avoidance Logic

The robot uses the following states to determine its movement.

* **GO_FRONT:** Move forward until an obstacle is detected in front.
* **STOP:** Stop the motors and check whether the left or right side is clear.
* **GO_RIGHT:** Move right if the right side is clear.
* **GO_LEFT:** Move left if the right side is blocked and the left side is clear.
* **GO_BACK:** Move backward if both sides are blocked.

The robot returns to forward movement after completing a turn or moving backward.

---

## How to Execute

### Hardware Requirements

* ESP32 Development Board
* LIDAR Sensor
* 4 DC Motors

### Steps (Arduino IDE)

1. Connect the 4 DC motors to the motor driver according to the pin configuration in the code.
2. Connect the LIDAR sensor's signal output to GPIO 16 (RX).
3. Connect the LIDAR power and ground according to its specifications.
4. Open the code in **Arduino IDE**.
5. Select the appropriate ESP32 board port.
6. Compile and upload the code (`→`) to the board.

### Operation

1. The robot moves forward by default.
2. When an obstacle is detected within 10 cm in front, the robot stops.
3. It checks the left and right sides for obstacles.
4. If the right side is clear, it moves right.
5. If the right side is blocked but the left side is clear, it moves left.
6. If both sides are blocked, it moves backward for 1 second.
7. After the avoidance movement, the robot resumes forward movement.

<img width="685" height="517" alt="스크린샷 2026-11-29 110830" src="https://github.com/user-attachments/assets/0419c8ec-6ca1-46e1-855b-16cff91cb1f0" />

---

## Serial Monitor

Set the Serial Monitor baud rate to `115200`.

If you can use Serial Monitor, it displays obstacle detection and movement state messages, such as:

* `장애물 감지: 정지`
* `오른쪽 장애물 없음 우회전`
* `왼쪽 장애물 없음 좌회전`
* `좌우 장애물 있음 후진`
* `우회전 중`
* `좌회전 중`
* `다시 전진`

# Project 2

## Depencencies
- ROS 2
- Nav2
- Nav2 Behavior Tree
- Nav2 MPPI Controller
- Gazebo
- TurtleBot3 Packages
- RViz2
- colcon
- 6_gazebo
- 10_costmap
- 11_bt
- narrow_world.yaml

## Folder Contents
```text
.
├── config
│   └── nav2_params.yaml
├── edit
│   └── nav_to.xml
├── images
│   ├── bt_entire.png
│   ├── bt_part1.png
│   └── bt_part2.png
└── original
    ├── nav2_tree_nodes.xml
    ├── navigate_through_poses_w_replanning_and_recovery.xml
    └── navigate_to_pose_w_replanning_and_recovery.xml

```   

## Description
This project use launch file `my_nav_world.launch.py` from package `11_bt` and `nav2_params.yaml` from package `10_costmap`.

### my_nav_world.launch.py
A launch file that opens a map of `6_gazebo` and executes `spawn_my_burger_edit.launch.py`  
As a result, `narrow_world.world`, the **Gazebo simulation environment**, and the **TurtleBot3 Burger** are prepared.

### nav2_params.yaml
A central configuration file that determines the behavior of the entire ROS 2 Navigation2 stack.   
The modifications made in this project are as follows:  

#### Global Costmap
- **robot_radius:** 0.22 -> 0.20  
When creating a global costmap, set it conservatively and significantly to find a safe path.  

- **inflation_radius:** 0.7 -> 0.5  
Reduced the values ​​to prevent overly conservative, "safe-path-only" behavior that avoids getting anywhere near walls.               

<br>

#### Local Costmap
- **robot_radius:** 0.22 -> 0.155  
Enables it to determine that gaps narrower than the global cost map are drivable. It is expected to respond flexibly to sudden obstacle situations.  

<br>

#### MPPI parameters
- **PathAlignCritic:** 14 -> 10
Rather than being overly fixated on a global path, remain flexible in choosing alternative routes.  

- **CostCritic**: 3.81 -> 3.0
Keeps a close enough distance to walls or obstacles to allow for entry into some narrow gaps.  

- **PreferForwardCritic:** 5.0 -> 6.0
To further minimize reversing and instead favor forward movement and on-the-spot rotation.


## Behavior Tree

<img width="1489" height="946" alt="bt_part1" src="https://github.com/user-attachments/assets/6476da56-36eb-4f82-9007-2477a75e22fc" />

<img width="1489" height="946" alt="bt_part2" src="https://github.com/user-attachments/assets/ca57e67c-d5ec-41d6-a21e-85eea1ff3271" />

<img width="1348" height="453" alt="bt_entire" src="https://github.com/user-attachments/assets/fac18be5-8dbc-4910-92ee-7bf430a8a709" />

## Nav2 Behavior Tree (`nav_to.xml`)
### 1. Nominal Navigation & Replanning (`NavigateWithReplanning`)

Executed via a `PipelineSequence` that continuously ticks upstream nodes while tracking the active path:

* **Plugin Selection:** `ControllerSelector` and `PlannerSelector` dynamically select plugins from topics, defaulting to `FollowPath` and `GridBased` when no external selection message is received.
* **Path Planning (`1.0 Hz`):** Throttled by a `RateController`, `ComputePathToPose` generates a `{raw_path}` to `{goal}`. If planning fails and `WouldAPlannerRecoveryHelp` returns true, the global costmap is cleared (`global_costmap/clear_entirely_global_costmap`) and planning is retried once.
* **Path Smoothing with Fallback:** `SmoothOrUseRawPath` attempts to refine `{raw_path}` using `simple_smoother` with collision checking enabled (`check_for_collisions="true"`). If smoothing fails, it falls back to assigning `{raw_path}` directly to `{path}`.
* **Path Execution:** `FollowPath` drives the robot along `{path}`. If execution fails and `WouldAControllerRecoveryHelp` is satisfied, the local costmap is cleared (`local_costmap/clear_entirely_local_costmap`) and tracking is retried once.

### 2. Recovery Pipeline (`RecoveryActions`)

When `NavigateWithReplanning` fails, control transfers to the recovery branch, which aborts immediately if a new goal arrives (`GoalUpdated`):

1. **Error Validation:** Confirms that either `WouldAControllerRecoveryHelp` or `WouldAPlannerRecoveryHelp` matches the active error code.
2. **Sequential Recovery (`RoundRobin`):** Steps through one recovery behavior per retry cycle:
* **Spin:** Rotates in place by `1.57 rad` (~90°).
* **Wait:** Pauses execution for `5.0 s` to allow dynamic obstacles to clear.
* **BackUp:** Reverses `0.30 m` at `0.15 m/s`.
* **ClearingActions:** Clears the global or local costmap depending on whether the failure originated from the planner or controller.





## How to Execute
```bash
colcon build
```

```bash
# Terminal 1
ros2 launch 11_bt my_nav_world.launch.py

# Terminal 2
rviz2

# Terminal 3
ros2 launch 10_costmap nav_bringup_costmap.launch.py map:=$HOME/robot_navigation/colcon_ws/map/narrow_world.yaml use_sim_time:=true autostart:=true
```

## Result

<video src="../FinalProject/docs/vidios/발표3.mp4" controls width="640"></video>

Note: In conclusion, it was unsuccessful.  
Even though the robot radius in the global and local costmaps was reduced, it remains too large; as a result, while the system plans paths relatively well in open, spacious areas, it almost always fails in narrow spaces.  
  
Further experiments involving a greater reduction of these radii are required.  
  
Can't see video ->  
You can find same video in `/FinalProject/docs/vidios/발표3.mp4`


# 프로젝트 3 (UDP 통신과 ROS2를 이용한 자율주행)
프로젝트 3까지 도달하지 못하였다