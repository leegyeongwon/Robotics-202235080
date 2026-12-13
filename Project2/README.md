# Project 2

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