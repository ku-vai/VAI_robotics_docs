---
slug: /pipeline/setup
sidebar_position: 1
title: AI Worker 환경 구축
---

# AI Worker 환경 구축

:::note
먼저 [공통 환경 구축](../../3_pipeline/environment.md)에서 저장소와 Jupyter 커널을 준비하세요. 아래 단계는 FFW-SG2의 Orin 연결과 노트북 실행에 필요합니다.
끝나면 [로봇 구동](./2_robot-start.md)으로 넘어가세요.
:::

## 1. 네트워크

Quest·맥북·로봇이 **모두 같은 네트워크(192.168.6.x)** 에 있어야 합니다.

| 장치 | 주소 |
| --- | --- |
| 맥북 | 192.168.6.x (DHCP, 바뀔 수 있음) |
| Orin (로봇) | 192.168.6.2 / `ffw-SNPR48A1115.local` |

- **맥북**: 로봇 네트워크에 유선 또는 무선으로 연결합니다.
- **Quest 3**: Wi-Fi `AIWORKER1115` 연결 (PW: `AIWORKER1115`) — [Meta Quest 3 초기 설정](../../2_meta-quest-3/setup.md) 참고. VR Teleoperation을 쓸 때만 필요합니다.

### 1.1. 맥북 → Orin SSH / Docker 접속 설정

`~/.ssh/config` 에 등록해 둡니다.

```text title="~/.ssh/config"
Host ffw-SNPR48A1115.local
    HostName ffw-SNPR48A1115.local
    User robotis
    ForwardX11 yes
```

```bash title="맥북 터미널"
ssh robotis@ffw-SNPR48A1115.local     # System password: root
docker_exec                           # = docker exec -it ai_worker bash
```

비밀번호 없이 접속하려면(선택):

```bash
ssh-copy-id robotis@ffw-SNPR48A1115.local
```

## 2. Interactive Marker를 쓸 경우 — Xcode Command Line Tools

Joint/EEF 노트북은 준비 셀에서 C++ IK 모듈을 **현재 Python에 맞게 직접 빌드**합니다. 컴파일러가 필요하므로 한 번 설치해 둡니다.

```bash
xcode-select --install
```

별도의 `pip install` 은 필요 없습니다. Joint/EEF/Base 노트북도 VR Teleoperation과 같은 `VR_teleoperation/` 공통 런타임을 불러 씁니다.

## 3. 커널은 항상 새로 시작

모든 노트북이 첫 셀에서 `VR_teleoperation/package/init_project.py` 를 실행합니다. 이 스크립트는 `vendor/` 사본을 `sys.path` 앞에 넣어 모듈 경로를 고정합니다. 이때 **프로젝트 폴더 바깥에서 불러온 모듈이 이미 커널에 올라와 있으면 예외를 던지고 멈춥니다.**

```text title="이 오류가 나면 커널 재시작"
RuntimeError: An earlier project module is already loaded (...).
Restart this notebook's kernel before using VR_teleoperation.
```

다른 프로젝트 노트북을 돌린 커널을 재사용하지 말고, 항상 **Restart 후 첫 셀부터** 순서대로 실행하세요.

## 관련 문서

- [로봇 구동](./2_robot-start.md)
- [로봇 종료](./3_robot-exit.md)
- [AI WORKER 개요](../1_overview.md)
