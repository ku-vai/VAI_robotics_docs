---
sidebar_position: 2
title: 손목 카메라로 시연 녹화
---

[Teleoperation](./run.md)으로 팔과 그리퍼 입력을 확인한 뒤, 같은 과정을 **한 번의 작업당 한 Episode**로 저장합니다.

## 손목 카메라와 녹화 설정

`VAI_AIWORKER`의 UR5e 실기 노트북(`vai_robotics/ur5e/notebooks/real_teleop.ipynb`)을 열고 설정 셀에서 아래 항목을 바꿉니다. `ROBOT_IP`에는 UR 컨트롤러 주소, `GRIPPER_IP`에는 RG2의 Compute Box 주소를 입력합니다. [실기 노트북](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/notebooks/real_teleop.ipynb)

```python
DEVICE = "spacemouse"
COMMAND_MODE = "eef-delta"
CONTROL_LAW = "position"
RECORD_DIR = repo_root / "datasets" / "ur5e" / "pick_wrist"
RECORD_TASK = "Pick up the block"
RECORD_CAMERAS = {"wrist": "tcp://<CAMERA_HOST>:5571"}
```

`<CAMERA_HOST>`를 작업 장면을 촬영하는 **ZMQ Camera Publisher가 실행 중인 PC의 주소**로 바꾸고, 포트도 그 Publisher 설정에 맞춥니다. 위 설정에서 영상의 이름은 `observation.images.wrist`가 됩니다.

1. 노트북의 실행 셀로 패널을 열고 **REAL RUN**에서 시연을 시작할 자세를 잡습니다.
2. **Record**를 누르고 **Recording**이 표시되면 SpaceMouse Clutch를 누른 채 TCP를 움직입니다. 기본 버튼 설정에서는 버튼 0과 1을 함께 누르면 RG2가 닫히고, 함께 누른 상태를 풀면 열립니다.
3. 작업 한 번을 마칠 때마다 **Save Episode**를 누르고 저장 완료를 확인합니다. 같은 카메라 설정으로 시작 자세와 블록 위치를 바꿔 시연을 반복합니다.

:::info[기존 녹화에 영상이 있는지 확인하세요]
UR5e 기본값인 `RECORD_CAMERAS = {}`로 녹화하면 관절 상태와 TCP 자세는 저장되지만 영상은 저장되지 않습니다. LeRobot 0.6.1의 기본 ACT에는 영상 또는 `observation.environment_state`가 필요하고, UR5e 녹화기는 후자를 기록하지 않습니다. 기존 데이터에 카메라를 추가해 녹화할 때는 새 `RECORD_DIR`을 지정하세요. **DRY RUN**에서는 녹화가 비활성화됩니다.
:::

위 예제의 저장 위치는 `datasets/ur5e/pick_wrist/real/eef-delta-position`입니다. 패널에서 저장이 끝났는지 확인한 뒤 [Policy Training](../policy-training/act.md)에서 첫 프레임을 확인하세요.
