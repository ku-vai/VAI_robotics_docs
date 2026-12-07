---
sidebar_position: 1
title: 공통 환경 구축
---

# 조작 PC 환경 구축

AI Worker와 UR5e 노트북은 Python 3.12와 LeRobot 0.6.1을 사용합니다. 이미 설정된 연구실 PC라면 Jupyter에서 `ri_motion_v5_py312` 커널을 선택한 뒤 사용할 로봇의 연결 절차로 이동하세요.

## 저장소 준비

```bash
git clone https://github.com/ku-vai/VAI_AIWORKER.git
cd VAI_AIWORKER
```

## 환경과 Jupyter 커널

Apple Silicon Mac에서는 다음 명령을 실행합니다.

저장소에 검증된 환경 파일(`environments/ri_motion_v5_py312.macos-arm64.yml`)이 있으니 그대로 복원합니다.

```bash title="VAI_AIWORKER 저장소 루트에서"
conda env create -f environments/ri_motion_v5_py312.macos-arm64.yml
conda activate ri_motion_v5_py312

# LeRobot이 설치한 headless OpenCV를 GUI 버전으로 덮어씁니다 (마지막에 해야 합니다)
python -m pip install --force-reinstall --no-deps opencv-python==4.12.0.88

# Jupyter 커널 등록 — 커널 이름과 표시 이름 모두 ri_motion_v5_py312
python -m ipykernel install --user \
  --name ri_motion_v5_py312 --display-name ri_motion_v5_py312
```

- 같은 환경을 이미 만들어 두었다면 `conda env create` 는 건너뜁니다.
- OpenCV를 다시 설치하지 않으면 녹화·검수 창을 띄울 때 `The function is not implemented` 오류가 납니다.

```bash title="설치 확인"
python -m pip check          # 의존성 충돌이 없어야 합니다
python -c "import cv2; print([l.strip() for l in cv2.getBuildInformation().splitlines() if 'GUI:' in l])"   # COCOA
jupyter kernelspec list      # ri_motion_v5_py312 가 보여야 합니다
```

:::tip[Ubuntu PC]
Ubuntu에서는 저장소 루트의 `bash setup_ubuntu_env.sh` 가 같은 이름의 환경과 커널을 만듭니다.
:::

## 로봇 연결

- **AI Worker** — Orin에 접속하고 ROS 2 드라이버와 worker를 실행합니다. [네트워크와 SSH 설정](../1_ai-worker/operation/1_setup.md) · [로봇 구동](../1_ai-worker/operation/2_robot-start.md)
- **UR5e** — MuJoCo만으로 조작하거나 RTDE로 실기 피드백을 연결합니다. [UR5e Teleoperation](../ur5e/vr-teleoperation/run.md)
- **Quest 3** — 헤드셋에서 조작 PC의 WebXR 페이지를 엽니다. [헤드셋 초기 설정](../2_meta-quest-3/setup.md)
