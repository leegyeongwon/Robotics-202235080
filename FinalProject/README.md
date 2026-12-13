# ================================================
#   현재 수업 안내 README.md 가져온 상태. 수정 필요
# ================================================

# 최종 프로젝트
본 최종 프로젝트는 **로봇 자율주행: 고수준 판단 및 저수준 제어** 수업에서 학습한 내용을 종합하여 자율주행 시스템을 개발하고 그 결과를 발표하는 것을 목표로 한다. 앞서 수행한 두 개의 프로젝트를 종합하여 결과를 발표하고, Gazebo 시뮬레이션 환경에서 완성한 자율주행 파이프라인을 실제 로봇 하드웨어에 적용한다.

Gazebo 시뮬레이션 환경에서 제공되던 다양한 데이터(TF, Odometry 등)가 실제 로봇에서는 어떤 센서 및 하드웨어 정보를 기반으로 계산되고 생성되어야 하는지 분석한다. 이를 바탕으로 실제 로봇의 구동 방식과 센서 구성을 고려하여 필요한 데이터의 계산 과정, ROS2 토픽 및 TF 구조를 직접 설계하고 구현한다. 나아가 각 데이터의 발행 주기와 노드 간 통신 구조를 설계하여 시뮬레이션에서 사용하던 자율주행 파이프라인이 실제 하드웨어에서도 정상적으로 동작하도록 구성한다.

최종적으로 시뮬레이션 환경에서 검증한 자율주행 기술을 실제 로봇에 연동함으로써, 고수준 자율주행 판단부터 저수준 모터 제어까지 이어지는 통합 자율주행 시스템을 완성한다.

<br>

---

<br>

## 최종 프로젝트 구성 및 발표물
1. 프로젝트 #1                                                                                        (1_OK)
    - 저수준 장애물 회피 주행 알고리즘 설명                                                        (V)
    - 시연 영상                                                                              (V)
2. `3_lidar` 패키지의 탈출 기재를 포함한 최종 장애물 회피 주행. 나는 이게 4에 있음. simple_escape.py           (2_OK)             
    - 알고리즘 설명 (FSM Diagram 이미지도 포함하여 State 및 Transition에 집중하여 설명)                     (V)
    - 코드 리뷰                                                                                     (V)
    - 해당 코드로 `custom_world.world` 맵핑 시연 영상                                                   (V)
3. `narrow_world.world` 월드에서 동서남북 모든 방 자율주행
    - 시연 영상 (시간상 빨리감기 편집하여 영상 시연하는 것을 추천)
    - Costmap 파라미터 튜닝 설명 (local과 global 파라미터 각각 어떻게 설정하였는지, 왜 다르게 설정하였는지 설명)
    - MPPI 파라미터 튜닝 설명 (단독 critic의 cost 설명보단 여러 critic들의 조합이 어떤 영향을 끼치는지에 집중)
4. Behavior Tree
    - RViz2에서 Initial Pose를 의도적으로 잘못 설정하거나 Gazebo 시뮬레이션 환경에서 주행 경로에 장애물을 추가하여 자율주행 실패 상황을 재현
    - Goal Pose를 설정하여 적절한 Recovery 동작을 통해 Localization을 재수행하고 경로를 재계획함으로써 자율주행을 정상적으로 재개할 수 있는지 테스트
    - 시연 영상
    - 수정한 Behavior Tree 스크린샷
    - Behavior Tree 설명
5. 로봇 하드웨어 자율주행
    - Gazebo 시뮬레이션 대신 실제 로봇 하드웨어를 사용하여 주변 환경을 맵핑
    - 작성된 지도에서 자율주행 실행
    - 시연 영상
    - ROS2-MCU 파이프라인 설명 (LiDAR, Encoder, TF, Odometry, Localization 등에 집중하여 설명)
    - `main.cpp` 코드 리뷰 (특히 각 RTOS Task에 집중하여 설명)

<br>

---

<br>

## 제출물:
```text
FinalProject/
│
├── docs/
│   ├── images/
│   ├── videos/
│   └── *.pdf
│
├── robot_navigation
│   ├── colcon_ws/
│   ├── firmware/
│   └── scripts/
│
└── README.md
```

### 1. 최종 ROS2 패키지 (별도 패키지로 사용되는 모든 폴더/파일들을 종합적으로 취합)             ()
```text
colcon_ws/
└── src/
    └── final_project/
        │
        ├── config/
        │   └── nav2_params.yaml
        │
        ├── final_project/
        │   ├── __init__.py
        │   └── odom_dynamic_tf.py
        │
        ├── launch/
        │   ├── full_navigation.launch.py
        │   ├── nav_bringup_final.launch.py
        │   └── pcb_robot_state_publisher.launch.py
        │
        ├── resource/
        │   └── final_project            v
        │
        ├── test/
        │   └── ...                        v
        │
        ├── urdf/
        │   └── pcb_robot.urdf              v
        │
        ├── worlds/
        │   ├── custom_world.world            v
        │   └── narrow_world.world           v
        │ 
        ├── package.xml                         v
        ├── setup.cfg
        └── setup.py
```
- *`full_navigation.launch.py` 런치 파일을 사용하여 단일 명령어로 자율주행에 필요한 모든 준비 작업이 완료되어야 한다.*
- *`full_navigation.launch.py` 런치 파일은 pcb_robot_state_publisher, nav_bringup, rviz2 -d PATH/TO/CONFIG.rviz, odom_dynamic_tf 등 전부 실행한다.*
- *모든 명령어는 `get_package_share_directory()`와 같은 방식으로 본인 장비 외에도 재현이 가능해야 한다.*
- *단, `.rviz` 파일, `nav_to.xml` 파일, `map.yaml` 파일은 `git clone` 이후 `cp` 명령어로 본인이 코드 내에서 지정한 위치에 이동될 수 있도록 실행 방법을 자세히 명시한다.*
- *`worlds/` 폴더는 `setup.py`에 포함시키지 않는다 (오직 본인 보관용으로 업로드).*
<br>

### 2. MCU 소스 코드                                ()
```text
firmware/
└── esp32/
    │
    ├── main/
    │   ├── CMakeLists.txt
    │   ├── esp32_serial_transport.c
    │   ├── esp32_serial_transport.h
    │   ├── idf_component.yml
    │   ├── Kconfig.projbuild
    │   └── main.cpp
    │
    ├── CMakeLists.txt
    ├── dependencies.lock
    └── sdkconfig
    
```

### 3. 스크립트 파일                                 (V)
```text
scripts/
├── arduino-ide
├── groot2
└── idfsh
```

### 4. BT 파일                                     (V)
```text
colcon_ws/
└── behavior_trees/
    └── nav_to.xml
```

### 5. 지도 파일                                     (V)
```text
colcon_ws/
└── map/
    ├── custom_map.pgm
    ├── custom_map.yaml
    ├── final_map.pgm
    ├── final_map.yaml
    ├── narrow_map.pgm
    └── narrow_map.yaml
```

### 6. RViz 설정 파일                                  ()
```text
colcon_ws/
└── rviz/
    └── final_config.rviz
```

### 7. 발표 자료                                       ()
- *.pdf
<br>

### 8. 시연 영상 (5개 + 필요하면 추가)                    ()
- *.mp4
<br>

### 9. 이미지                                         (V)
- 프로젝트 1 알고리즘
- 프로젝트 2 BT
- 기타
<br>

### 10. README.md                                    ()
- 실행 방법 
- 필수 의존성
- 이론적 배경
- 알고리즘 이미지 및 설명 & 시연 영상 (프로젝트 1)
- BT 이미지 및 설명 & 시연 영상 (프로젝트 2)
- 최종 프로젝트 개요
- 최종 프로젝트 소스 코드 및 기타 파일 세부 설명
- 최종 프로젝트 결과 설명
- 최종 프로젝트 시연 영상
- 기타 참고 사항
