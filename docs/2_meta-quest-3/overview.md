---
sidebar_position: 1
title: 개요
---

# Meta Quest 3 개요

:::note
팀에서 VR teleoperation 입력 장치로 사용하는 Meta Quest 3의 역할과 사양입니다.
기본 사용법은 [초기 설정 및 사용법](./setup.md), 공식 안내는 [Meta Quest 3 시작하기](https://www.meta.com/ko-kr/help/quest/1994971530885728/)를 참고하세요.
:::

## 팀에서의 역할

Quest 3는 Touch Plus 컨트롤러의 위치·자세와 버튼 입력을 WebXR로 조작 PC에 보냅니다. 헤드셋 브라우저에서 노트북이 표시한 HTTPS 주소에 접속하면 됩니다.

- **AI Worker**는 양손 입력을 받아 FFW-SG2의 두 팔을 조작합니다. [입력 경로와 버튼 배치](../1_ai-worker/vr-teleoperation/1_overview.md)
- **UR5e**는 선택한 한 손의 측면 grip을 Clutch로 사용합니다. [UR5e 조작 방법](../ur5e/vr-teleoperation/run.md)

:::warning[컨트롤러 전용]
현재 파이프라인은 **Touch Plus 컨트롤러만** 인식합니다. 맨손(핸드 트래킹)으로는 동작하지 않습니다.
:::

## 주요 사양

| 항목 | 값 |
| --- | --- |
| 디스플레이 | LCD 2개, 눈당 2064 x 2208 |
| 렌즈 | 팬케이크 렌즈 |
| 시야각 | 약 110°(H) x 96°(V) |
| 주사율 | 72 / 90 / 120 Hz |
| 프로세서 | Qualcomm Snapdragon XR2 Gen 2 (Adreno 740) |
| 메모리 / 저장 용량 | 8 GB RAM / 128 GB 또는 512 GB |
| 무게 | 약 515 g (헤드셋) |
| 배터리 | 일반 사용 기준 약 2.2시간 |
| 트래킹 | 인사이드-아웃 6DoF (외부 센서 불필요) |
| 컨트롤러 | Touch Plus 2개 |
| 패스스루 | 컬러 패스스루 지원 |
| 무선 | Wi-Fi 6E |

## 처음 사용할 때

헤드셋 설정, Wi-Fi 연결, 브라우저에서 XR 세션을 여는 순서는 [초기 설정 및 사용법](./setup.md)을 참고하세요.
