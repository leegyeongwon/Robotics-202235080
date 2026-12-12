# Project1: Simple LIDAR Obstacle Detection & Autonomous Avoidance
https://github.com/user-attachments/assets/f7a4cccc-fa78-4b49-8c11-5ba997d83475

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
