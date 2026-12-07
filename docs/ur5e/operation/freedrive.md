---
sidebar_position: 2
title: Freedrive로 자세 잡기
---

Freedrive는 작업자가 손으로 팔을 안내해 시작 자세를 잡는 펜던트 기능입니다. 실험 중 TCP 목표로 되돌아오는 응답을 보려면 teleop 패널의 Impedance Control을 사용합니다. [UR Freedrive 매뉴얼](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/complianceUR5e/H_g5_sections/firstuse/Freedrive_ur20_en.htm) · [프로젝트의 Impedance 설명](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/README.md#impedance-gains)

1. 실기 teleop이 실행 중이면 먼저 물체를 안전하게 내려놓고 세션을 종료합니다. 펜던트 프로필을 **Local Control**로 전환하고, 팔이 정지했는지 확인합니다. Remote Control에서는 펜던트 Freedrive를 사용할 수 없습니다. [UR의 Local 및 Remote Control](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/software/PolyScope/content/hamburger_menu_g5/System_remote_en.htm)
2. 장착 방향과 Payload가 실제 장비와 일치하고 그리퍼가 단단히 고정되어 있는지 확인합니다. 팔을 밀거나 기대고 있는 상태에서 Freedrive를 켜면 팔이 흐를 수 있으므로, 팔에 힘을 가하지 않은 상태에서 활성화합니다.
3. **일반 펜던트**에서는 Freedrive 버튼을 누른 채 유지합니다. [**3PE 펜던트**](../overview.md#teach-pendant와-polyscope)에서는 Manual 모드에서 뒷면 3PE 버튼을 가볍게 한 번 눌렀다 놓고, 곧바로 다시 가볍게 눌러 그 위치를 유지합니다. 활성화된 동안 팔을 천천히 원하는 자세로 안내합니다. 설정한 안전 평면이나 한계에 가까워지면 저항이 커질 수 있습니다. [펜던트별 조작 방법](https://www.universal-robots.com/manuals/EN/HTML/SW5_23/Content/prod-usr-man/complianceUR5e/H_g5_sections/firstuse/Freedrive_ur20_en.htm) · [UR의 표준 펜던트 안내](https://www.universal-robots.com/articles/ur/robot-care-maintenance/inspection-and-maintenance-plan/)
   ![PolyScope Freedrive 패널. 위쪽에 Freedrive, 아래쪽에 기준 좌표계와 X, Y, Z, RX, RY, RZ 축 스위치가 보인다.](../images/freedrive-panel.png)

   Freedrive가 활성화되면 화면 오른쪽에 이 패널이 나타납니다. **Feature**는 기준 좌표계입니다. 그림의 **All axes are free**는 그 좌표계에서 이동 3축과 회전 3축이 모두 열려 있다는 뜻입니다.

   <small>© Universal Robots A/S. [PolyScope Software Handbook 5.19, 14–15쪽](https://www.universal-robots.com/manuals/EN/PDF/SW5_19/Poly5_handbook_online/e-Series_Software_Handbook_en_Global.pdf#page=14)</small>

4. 팔의 움직임을 멈추고 버튼을 놓아 Freedrive를 끝냅니다. 팔이 자세를 유지하는지 확인한 다음 손을 뗍니다. 팔이 흘러가거나 예상 밖으로 움직이면 작업을 중단하고 Mounting과 Payload를 확인합니다. [실기 teleop으로 돌아가기](./startup.md#3-real-run으로-전환하기)
