---
sidebar_position: 1
title: Quest 3와 SpaceMouse로 조작하기
---

MuJoCo에서 먼저 입력 방향과 Clutch를 확인한 뒤, 같은 패널로 실물 UR5e와 OnRobot RG2를 조작할 수 있습니다. [공통 환경 구축](../../3_pipeline/environment.md)을 마치고 `VAI_AIWORKER` 루트에서 시작합니다.

## MuJoCo에서 시작하기

`vai_robotics/ur5e/notebooks/sim_teleop.ipynb`를 열거나 아래 명령 중 하나를 실행하세요. Quest 입력에는 헤드셋에서 접속할 **조작 PC의 LAN 주소**를 사용합니다. SpaceMouse나 실물 장치를 쓸 때는 UR5e의 추가 의존성을 먼저 설치하세요. [시뮬레이션 노트북](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/notebooks/sim_teleop.ipynb) · [장치별 설치 방법](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/README.md#설치)

**Quest 3** — 아래 명령의 주소를 조작 PC 주소로 바꾸세요. 헤드셋에서 터미널에 표시된 HTTPS 주소를 열고 XR 세션을 시작합니다. 로봇을 바라보고 grip을 한 번 놓은 다음, 오른손 측면 grip을 누른 채 손을 움직이거나 돌립니다. 왼손은 `--hand left`를 사용합니다. [Quest 초기 설정](../../2_meta-quest-3/setup.md)

```bash
QUEST_HOST="<조작 PC의 LAN IP>"
python -m vai_robotics.ur5e.teleop --backend sim --input quest --quest-host "$QUEST_HOST"
```

**SpaceMouse** — 장치를 연결하고 버튼 1을 한 번 눌렀다 놓습니다. 다시 버튼 1을 누른 채 캡을 밀거나 비틀면 TCP가 움직입니다. 기본 설정에서는 버튼 0과 1을 함께 눌러 RG2를 닫고 놓아서 엽니다.

```bash
python -m vai_robotics.ur5e.teleop --backend sim --input spacemouse
```

## 실기 연결과 패널

전원을 켜고 펜던트에서 브레이크를 해제하는 절차는 [로봇 구동](../operation/startup.md)을 참고하세요.

`vai_robotics/ur5e/notebooks/real_teleop.ipynb`에서 `ROBOT_IP`에 UR 컨트롤러 주소를, RG2를 사용할 경우 `GRIPPER_IP`에 Compute Box 주소를 입력합니다. `DEVICE`는 `quest` 또는 `spacemouse`입니다. 기본값으로 열면 **DRY RUN**에서 실측 자세와 입력을 먼저 확인할 수 있습니다. [실기 노트북](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/notebooks/real_teleop.ipynb)

| 패널 모드 | 움직임과 기록 |
| --- | --- |
| **SIM RUN** | MuJoCo의 팔을 움직입니다. 시뮬레이션 시연을 녹화할 수 있습니다. |
| **DRY RUN** | 입력에 따른 가상 팔의 움직임을 미리 봅니다. 실기 연결 시 Clutch를 놓으면 실측 자세로 돌아갑니다. |
| **REAL RUN** | 물리 Clutch를 누르면 실물 팔을 조작합니다. MuJoCo에는 실측 자세가 표시되며 실기 시연을 녹화할 수 있습니다. |

실기 조작 전 작업 반경과 비상 정지 수단을 확인하세요. Clutch와 그리퍼 버튼을 놓고 **REAL RUN**을 선택합니다. Clutch를 놓으면 팔 조작이 멈춥니다. 세션을 닫고 Control Box 전원까지 끄려면 [로봇 종료](../operation/shutdown.md)를 따르세요. 시연 저장 절차는 [손목 카메라로 시연 녹화](./recording.md)에서 이어집니다.
