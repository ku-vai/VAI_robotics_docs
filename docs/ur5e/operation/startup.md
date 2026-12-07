---
sidebar_position: 1
title: 로봇 구동
---

설치와 안전 설정을 마친 연구실 UR5e를 다시 켤 때의 절차입니다. **펜던트에서 팔이 Normal 상태인지 확인한 다음**, 조작 PC에서 피드백과 teleop 입력을 확인합니다. 시뮬레이션만 사용할 때는 [MuJoCo 실행](../vr-teleoperation/run.md)부터 진행하세요.

## 1. Control Box와 팔 켜기

1. 팔·그리퍼가 지그나 테이블에 닿아 있지 않은지, 작업 반경에 사람과 장애물이 없는지 확인합니다. 장착한 도구가 고정되어 있고 비상 정지 버튼에 접근할 수 있어야 합니다.
2. [Teach Pendant 그림의 ① 전원 버튼](../overview.md#teach-pendant와-polyscope)을 누르고 PolyScope가 열릴 때까지 기다립니다. 펜던트에서 조작할 때는 프로필이 **Local Control**인지 확인합니다.
3. **Installation → General**에서 장착 방향(**Mounting**)과 도구의 **TCP**를 확인합니다. **Payload**를 열어 활성 항목의 **Mass**와 **Center of Gravity**가 장착한 그리퍼와 작업물에 맞는지 확인합니다. 그림의 0 kg과 0 mm는 매뉴얼의 예시 값입니다.

   ![Installation 탭의 General 메뉴에서 Payload를 선택한 화면. 선택한 Payload의 Mass와 무게중심 CX, CY, CZ가 가운데에 표시된다.](../images/installation-payload.png)

   <small>© Universal Robots A/S. [PolyScope Software Handbook 5.19, 174쪽](https://www.universal-robots.com/manuals/EN/PDF/SW5_19/Poly5_handbook_online/e-Series_Software_Handbook_en_Global.pdf#page=174)</small>

4. 화면 왼쪽 아래 상태 버튼을 눌러 **Initialize**를 열고 **ON**을 누릅니다. 노란색 **Idle** 상태에서는 팔에 전원이 들어오고 브레이크는 체결되어 있습니다. 아래 그림이 이 단계입니다. 위쪽 **Robot Active**가 노란색이고 그 아래 **START** 버튼이 보입니다.

   ![Initialize 화면. Robot Active가 노란색이고, 다음 단계인 Brake Release는 회색이다. 바로 아래에 START 버튼이 있다.](../images/initialize-robot-active.png)

   <small>© Universal Robots A/S. [PolyScope Software Handbook 5.19, 19쪽 위 그림](https://www.universal-robots.com/manuals/EN/PDF/SW5_19/Poly5_handbook_online/e-Series_Software_Handbook_en_Global.pdf#page=19) · [같은 매뉴얼의 구동 순서, 20쪽](https://www.universal-robots.com/manuals/EN/PDF/SW5_19/Poly5_handbook_online/e-Series_Software_Handbook_en_Global.pdf#page=20)</small>
5. 주변이 비어 있는 상태에서 **START**를 눌러 관절 브레이크를 해제합니다. 해제음과 함께 팔이 조금 움직일 수 있습니다. **Brakes Released**를 확인하고 **Exit**로 돌아왔을 때 상태가 녹색 **Normal**이면 팔이 준비된 것입니다. [UR5e 구동과 상태 표시](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/complianceUR5e/H_g5_sections/mechanical_interface_g5/insert_serialnum.htm) · [TCP 설정](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/software/PolyScope/content/installation_g5/installation_TCP_configuration_en.htm)

:::warning[Protective Stop이 표시될 때]
펜던트의 경고와 로그를 확인하고, 충돌·장착 상태·Payload 설정 등 정지 원인을 조사해 해결한 뒤 재개하세요. 원인을 확인하지 않은 상태에서 경고를 반복 해제하거나 자동 리셋하면 안 됩니다. [UR의 Protective Stop 지침](https://www.universal-robots.com/articles/ur/robot-care-maintenance/understanding-protective-stops/)
:::

## 2. 조작 PC에서 DRY RUN 확인하기

실기 노트북을 기본 설정으로 열면 수신 전용 **DRY RUN**에서 시작합니다. 연구실 노트북의 주소 예시는 아래와 같습니다. 장비가 달라지면 현장에서 확인한 주소를 입력하세요. [실기 노트북 설정](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/notebooks/real_teleop.ipynb)

**펜던트에서 `ROBOT_IP` 확인하기** — PolyScope 오른쪽 위 **☰ → Settings → System → Network**를 엽니다. **Network detailed settings**의 첫 줄 **IP address**에 표시된 값을 실기 노트북의 `ROBOT_IP`에 입력합니다. 위쪽에는 할당 방식(**DHCP** 또는 **Static Address**)이 표시됩니다. 주소는 **☰ → About → General**에서도 확인할 수 있습니다. [UR의 Network 설명](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/software/PolyScope/content/hamburger_menu_g5/System_network_en.htm) · [UR의 About 설명](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/software/PolyScope/content/hamburger_menu_g5/about_en.htm)

![e-Series 펜던트에서 System의 Network를 선택한 화면. Network detailed settings의 첫 줄 IP address에 172.16.1.2가 표시된다.](../images/polyscope-network-ip.png)

그림의 `172.16.1.2`는 매뉴얼 예시 주소입니다. 연구실 펜던트의 같은 칸에 `192.168.0.252`가 보이면 `ROBOT_IP`에 그 값을 입력하세요.

<small>© Universal Robots A/S. [UR Modbus TCP Client 가이드, 3쪽](https://s3-eu-west-1.amazonaws.com/ur-support-site/16363/UR%20Modbus%20TCP%20Client%20V1.3.pdf#page=3)</small>

**펜던트에서 RG2의 `GRIPPER_IP` 확인하기**

1. OnRobot URCap이 설치된 펜던트에서 **Installation → URCaps → OnRobot Setup**을 엽니다. **Device info**에서 RG2가 연결된 Compute Box를 선택하고 **Detected device(s)** 목록에 **RG2**가 보이는지 확인합니다. 목록이 비어 있으면 드롭다운 오른쪽의 새로고침(↻)을 누릅니다. 아래 그림처럼 RG2가 표시되면 패널 오른쪽 아래의 파란 **›** 버튼을 눌러 상세 정보를 엽니다.

   ![OnRobot Setup의 Device info 기본 화면. Detected device(s)에 RG2와 RG6가 있고 오른쪽 아래에 파란 상세 보기 버튼이 있다.](../images/onrobot-rg2-device-info.png)

   <small>© OnRobot. [UR용 OnRobot 매뉴얼 v1.17.0, RG2 예시 25쪽](https://media.ecosphere-solutions.de/instructions/de/onrobot/RG2/User_Manual_For_UR_Robots_Quick_Changer_RG2_v1.17.0_EN.pdf#page=25)</small>

2. 상세 화면의 **Selected IP address**가 선택한 Compute Box의 주소입니다. 이 값을 실기 노트북의 `GRIPPER_IP`에 입력합니다. 바로 아래 **UR Robot IP**는 UR Control Box의 주소로, 노트북의 `ROBOT_IP`에 해당합니다.

   ![Device info 상세 화면. Selected IP address에 192.168.1.1, 그 아래 UR Robot IP에 192.168.1.2가 표시된다.](../images/onrobot-compute-box-ip.png)

   매뉴얼의 상세 화면은 VG10을 연결한 예시입니다. RG2를 선택한 펜던트에서 **Selected IP address**가 `192.168.0.72`로 표시되면 그 값을 사용합니다.

   <small>© OnRobot. [같은 매뉴얼의 Device info 상세 화면, 21쪽](https://media.ecosphere-solutions.de/instructions/de/onrobot/RG2/User_Manual_For_UR_Robots_Quick_Changer_RG2_v1.17.0_EN.pdf#page=21)</small>

| 설정 | 연결 대상 | 연구실 예시 |
| --- | --- | --- |
| `ROBOT_IP` | UR Control Box | `192.168.0.252` |
| `GRIPPER_IP` | RG2의 OnRobot Compute Box | `192.168.0.72` |
| `QUEST_HOST` | 헤드셋에서 접속할 조작 PC | PC의 LAN 주소 |

패널의 **Measured**에 현재 TCP 자세가 들어오고 입력을 놓은 상태의 MuJoCo 팔이 실제 관절 자세와 일치하는지 확인합니다. RG2를 연결했다면 실측 개도도 확인합니다. 팔의 피드백 수신과 그리퍼 연결은 별개입니다. [프로젝트의 실기 연결 설명](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/README.md#실물-ur5e-연결)

## 3. REAL RUN으로 전환하기

1. 펜던트에서 다른 실행 중인 프로그램을 정지하고 외부에서 제어할 준비가 되었는지 확인합니다.
2. **☰ → Settings → System → Remote Control**에서 기능이 꺼져 있으면 **Enable**을 선택합니다. 이어 상단 **프로필 메뉴 → Remote Control**을 선택합니다. Enable은 프로필을 사용할 수 있게 하는 단계이고, 프로필 선택이 실제 전환입니다. [UR의 Remote Control 설정](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/software/PolyScope/content/hamburger_menu_g5/System_remote_en.htm)
   ![PolyScope 오른쪽 위 확대. 빨간 테두리는 Local 프로필 아이콘이고, 맨 오른쪽 세 줄은 설정 메뉴다.](../images/local-profile.png)

   오른쪽 끝의 **☰** 버튼을 누르면 설정 메뉴가 열립니다. 기능을 활성화한 뒤 **Exit**로 돌아와 빨간 테두리 속 **Local** 아이콘을 누르고 **Remote Control**을 선택하세요. 다시 **Local Control**로 돌아올 때도 같은 자리를 누릅니다.

   <small>© Universal Robots A/S. [Universal Robots의 PolyScope 5 설정 화면](https://docs.universal-robots.com/Universal_Robots_ROS2_Documentation/doc/ur_client_library/doc/setup/robot_setup.html) · [PolyScope Software Handbook 5.19, 239쪽](https://www.universal-robots.com/manuals/EN/PDF/SW5_19/Poly5_handbook_online/e-Series_Software_Handbook_en_Global.pdf#page=239)</small>

3. RG2 손가락과 작업대·지그 사이에 정지할 여유 거리가 있는지 확인합니다. 이동 중에는 E-stop을 눌러도 완전히 멈추기 전까지 그리퍼가 더 움직일 수 있습니다. Clutch와 그리퍼 버튼을 놓고 조작 PC 패널에서 **REAL RUN**을 선택합니다. 준비 상태를 확인하고 Clutch를 눌러 조작합니다. 장치별 버튼과 종료 방법은 [Quest 3와 SpaceMouse 조작](../vr-teleoperation/run.md), [로봇 종료](./shutdown.md)를 참고하세요.
