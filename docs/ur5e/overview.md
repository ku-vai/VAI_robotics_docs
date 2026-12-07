---
sidebar_position: 1
title: UR5e 개요
---

UR5e는 독립적으로 회전하는 관절 6개를 가진 Universal Robots의 **6 DoF(6자유도)** 로봇 팔입니다. 연구실에서는 손목 플랜지에 OnRobot RG2 그리퍼를 장착하고, 조작 PC에서 Quest 3 또는 SpaceMouse로 TCP를 움직입니다. 실물 로봇을 처음 켤 때는 [로봇 구동](./operation/startup.md), 로봇 없이 조작을 연습할 때는 [MuJoCo로 시작하기](./vr-teleoperation/run.md)로 이동하세요.

## 장비 사양

| 항목 | 제조사 사양 |
| --- | --- |
| 팔의 자유도(DoF) | 6 DoF · 회전 관절 6개 |
| 관절 회전 범위 | J3(Elbow) ±160°, 나머지 관절 ±360° |
| 최대 관절 속도 | 180°/s |
| 도달 거리 | 850 mm |
| 최대 Payload | 5 kg |
| 로봇 팔 자체 무게 | 20.7 kg |
| 자세 반복 정밀도 | ±0.03 mm (ISO 9283) |
| RG2 | 전동 2-finger gripper, 최대 stroke 110 mm |

Payload를 계산할 때는 **플랜지에 장착한 그리퍼·어댑터와 파지한 물체**를 모두 포함합니다. 무게중심(CoG)의 위치도 허용 하중에 영향을 주므로 5 kg을 물체 하나의 허용 무게로 적용하면 안 됩니다. [UR5e 기술 사양](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/complianceUR5e/H_g5_sections/appendix_g5/tech_spec_sheet.htm) · [UR 매뉴얼의 Payload 설명](https://www.universal-robots.com/manuals/EN/PDF/SW5_23/user-manual-UR5e-PDF_online/710-965-00_UR5e_User_Manual_en_Global.pdf) · [OnRobot RG2 사양](https://onrobot.com/en/products/rg2-finger-gripper)

## J1–J6과 TCP

베이스에서 그리퍼 쪽으로 관절을 따라가면 **J1 (Base) → J2 (Shoulder) → J3 (Elbow) → J4 (Wrist 1) → J5 (Wrist 2) → J6 (Wrist 3)** 순서입니다. Joint 모드에서는 각 관절의 목표 각도를 지정합니다. TCP 모드에서는 공구의 위치(X, Y, Z)와 방향(회전 3자유도)을 지정하고, 여러 관절이 함께 움직여 그 자세를 만듭니다.

RG2의 두 손가락은 하나의 열림 폭(width) 명령으로 함께 움직입니다. 이 값은 팔의 6 DoF와 별도로 제어합니다.

## 연구실 장비 연결

| 장비 | 역할 |
| --- | --- |
| Control Box | 팔의 전원과 관절 제어를 담당합니다. 조작 PC는 이 컨트롤러에서 RTDE로 실측 관절각과 TCP 자세를 읽습니다. |
| Teach Pendant | PolyScope에서 팔의 전원·브레이크·안전 상태를 확인하고 Local Control 또는 Remote Control을 선택합니다. |
| OnRobot Compute Box | RG2의 개도 피드백과 그리퍼 명령을 처리합니다. UR 컨트롤러와 별도 IP를 사용합니다. |
| 조작 PC | 입력 장치, teleop 패널, MuJoCo 뷰어를 실행합니다. Quest는 이 PC의 LAN 주소로 접속합니다. |

TCP(Tool Center Point)는 플랜지 중심을 기준으로 위치와 방향을 지정하는 작업 좌표계입니다. 예를 들어 두 손가락 사이를 회전 중심으로 쓰려면 그 지점에 정의한 TCP를 펜던트에서 활성화합니다. 이 프로젝트의 독립 MuJoCo 모델은 플랜지의 `attachment_site`를 기준으로 하며, 실기는 활성 TCP를 기준으로 합니다. [UR의 TCP 설정](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/software/PolyScope/content/installation_g5/installation_TCP_configuration_en.htm) · [연구실 UR5e 구성](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/README.md)

## Teach Pendant와 PolyScope

Teach Pendant는 Control Box에 케이블로 연결하는 휴대용 조작기입니다. 아래는 UR5e 매뉴얼에 나온 **3PE Teach Pendant**입니다. 앞면의 **① 흰색 전원 버튼**으로 Control Box를 켭니다. 옆의 **② 빨간 버튼**은 Emergency Stop입니다. **③**은 USB 포트, **④**는 뒷면 양쪽의 3PE 버튼입니다. 현장 펜던트 종류에 따른 [Freedrive 조작 방법](./operation/freedrive.md)도 확인할 수 있습니다.

![3PE Teach Pendant 외형. 앞면의 전원 버튼과 빨간 Emergency Stop, 측면 USB 포트와 뒷면의 노란 3PE 버튼에 번호가 표시되어 있다.](./images/teach-pendant-3pe.png)

<small>© Universal Robots A/S. [UR5e User Manual 5.23, 인쇄면 23쪽](https://www.universal-robots.com/manuals/EN/PDF/SW5_23/user-manual-UR5e-PDF_online/710-965-00_UR5e_User_Manual_en_Global.pdf#page=20)</small>

펜던트를 켜면 터치스크린에 **PolyScope**가 열립니다. 아래 그림에서 **A**는 상단 탭과 오른쪽 끝 **☰** 메뉴, **B**는 왼쪽 끝에 **Initialize** 상태 버튼이 있는 하단 바, **C**는 선택한 탭의 작업 화면입니다.

![PolyScope 첫 화면. 상단 Header에 A, 하단 Footer에 B, 가운데 작업 화면에 C가 표시되어 있다.](./images/polyscope-layout.png)

<small>© Universal Robots A/S. [PolyScope Software Handbook 5.19, 9쪽](https://www.universal-robots.com/manuals/EN/PDF/SW5_19/Poly5_handbook_online/e-Series_Software_Handbook_en_Global.pdf#page=9)</small>

구동·종료 문서의 메뉴 이름은 **PolyScope 5.23** 기준입니다. 장비의 실제 버전은 펜던트 오른쪽 위 **☰ → About → General**에서 확인하세요. [UR의 버전 확인 방법](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/software/PolyScope/content/hamburger_menu_g5/about_en.htm)
