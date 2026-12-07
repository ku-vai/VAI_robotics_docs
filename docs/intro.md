---
sidebar_position: 1
title: Intro
---

# V&AI Lab 로봇 문서

처음 사용하는 PC라면 [Pipeline의 환경 구축](./3_pipeline/environment.md)에서 Python과 Jupyter 커널을 준비하세요. Quest 컨트롤러를 사용한다면 [Meta Quest 3 초기 설정](./2_meta-quest-3/setup.md)도 진행합니다.

## 사용할 로봇 선택하기

| 작업 | AI Worker (FFW-SG2) | UR5e + RG2 |
| --- | --- | --- |
| 시작 | [장비 개요](./1_ai-worker/1_overview.md) · [로봇 구동](./1_ai-worker/operation/2_robot-start.md) | [장비 개요](./ur5e/overview.md) · [로봇 구동](./ur5e/operation/startup.md) · [종료](./ur5e/operation/shutdown.md) |
| 조작과 녹화 | [양손 VR Teleoperation](./1_ai-worker/vr-teleoperation/1_overview.md) · [Interactive Marker](./1_ai-worker/interactive-marker/interactive-marker.md) | [Quest 3와 SpaceMouse](./ur5e/vr-teleoperation/run.md) · [시연 녹화](./ur5e/vr-teleoperation/recording.md) |
| Policy Training | [FFW-SG2 관절 명령으로 ACT 학습](./1_ai-worker/policy-training/act.md) | [UR5e TCP 목표로 ACT 학습](./ur5e/policy-training/act.md) |
| Policy Inference | [정책 점검과 실기 실행](./1_ai-worker/policy-inference/policy-inference.md) | [녹화 프레임으로 예측 점검](./ur5e/policy-inference/offline.md) |

[문서 기여 방법](./contributing.md)에서 페이지 수정과 추가 절차를 확인할 수 있습니다.
