---
sidebar_position: 3
title: 로봇 종료
---

작업을 마치면 **시연 저장 → teleop 세션 종료 → 팔 전원 끄기 → Control Box 종료** 순서로 진행합니다. PC에서 세션을 닫으면 제어 연결이 해제되며, 로봇 전원은 펜던트에서 끕니다.

:::warning[E-stop과 RG2 충돌 위험]
**사람이나 장비에 즉각적인 위험이 있으면 펜던트의 빨간 Emergency Stop 버튼을 즉시 누르세요.** UR5e는 제어 감속 후 관절 구동 전원을 차단하고 기계식 브레이크로 팔을 지지합니다. 움직이던 팔에는 정지 거리가 있으므로 RG2 손가락이 작업대나 지그 가까이 있으면 완전히 멈추기 전에 부딪혀 파손될 수 있습니다. [UR의 Emergency Stop 및 브레이크 설명](https://www.universal-robots.com/articles/ur/application-installation/connecting-an-emergency-stop-device-vs-a-safeguard-protective-device/) · [UR의 정지 거리 설명](https://www.universal-robots.com/articles/ur/safety/safety-faq/)

정지 후에도 팔이 처지거나 그리퍼가 작업대에 닿았다면 손으로 받치지 말고 작업 영역 밖에 머무르세요. 재가동 전에 장비 담당자가 원인과 그리퍼 손상 여부를 확인하고 현장의 재가동 절차를 따르도록 하세요.
:::

## 1. 작업물과 PC 세션 정리

1. RG2가 물체를 잡고 있다면 떨어질 수 없는 위치에 내려놓고 그리퍼를 엽니다. 기본 SpaceMouse 설정에서는 버튼 0과 1을 함께 눌렀다 풀면 그리퍼가 열리므로, 버튼을 놓기 전에 물체가 지지되는지 확인합니다.
2. 팔을 작업대·지그와 간섭하지 않는 정지 자세에 두고 Clutch를 놓습니다. 녹화 중인 시연을 보관하려면 **Save Episode**를 누르고 저장 완료를 확인합니다.
3. 패널의 **세션 종료**를 누릅니다. 터미널에서 시작했다면 `Ctrl+C`로 종료할 수 있습니다. 실물 팔이 멈추고 세션이 끝났는지 확인합니다. [시연 저장](../vr-teleoperation/recording.md) · [연구실 teleop 종료 동작](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/real.py)

## 2. 펜던트에서 전원 끄기

1. 앞에서 Remote Control을 사용했다면 프로필을 **Local Control**로 되돌립니다. UR 매뉴얼에 따르면 Remote에서 전원을 끈 장비는 다음에도 Remote로 시작합니다. [Remote Control과 재부팅](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/software/PolyScope/content/hamburger_menu_g5/System_remote_en.htm)
2. PolyScope 왼쪽 아래의 녹색 **Normal** 상태 버튼을 눌러 **Initialize**를 엽니다. **Robot Status** 아래 오른쪽의 **OFF**를 눌러 팔 전원을 끄고, 왼쪽 아래 상태가 빨간색 **Power Off**로 바뀌는지 확인합니다.

   ![정상 구동 중인 Initialize 화면. Robot Status 아래 오른쪽에 OFF 버튼이 있고, 왼쪽 아래 상태는 녹색 Normal이다.](../images/initialize-normal.png)

   <small>© Universal Robots A/S. [UR5e User Manual 5.23, 인쇄면 60쪽](https://www.universal-robots.com/manuals/EN/PDF/SW5_23/user-manual-UR5e-PDF_online/710-965-00_UR5e_User_Manual_en_Global.pdf#page=57)</small>

3. Control Box까지 종료하려면 화면 오른쪽 위 **☰ → Shutdown Robot**을 열고 대화상자에서 **Power Off**를 선택합니다. [Teach Pendant의 ① 물리 전원 버튼](../overview.md#teach-pendant와-polyscope)으로도 종료할 수 있습니다. [PolyScope Software Handbook 5.19, 248쪽](https://www.universal-robots.com/manuals/EN/PDF/SW5_19/Poly5_handbook_online/e-Series_Software_Handbook_en_Global.pdf#page=248)

   주 전원을 분리해야 한다면 정상 종료를 먼저 마칩니다. [UR5e 정상 종료 절차](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/complianceUR5e/H_g5_sections/mechanical_interface_g5/powerdown.htm)
