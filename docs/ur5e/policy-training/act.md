---
sidebar_position: 1
slug: /policy-training/ur5e-act
title: UR5e 시연으로 ACT 정책 학습
---

import Link from '@docusaurus/Link';

이 예제에서는 UR5e와 RG2로 블록을 집는 시연을 사용해, 손목 카메라 영상과 관절 상태를 보고 다음 TCP 목표와 그리퍼 개도를 예측하는 ACT 정책을 학습합니다. 학습에는 로봇 연결이 필요하지 않습니다. 데이터가 없다면 먼저 [손목 카메라로 시연 녹화](../vr-teleoperation/recording.md)를 진행하세요.

## 1. 학습 환경과 첫 프레임 확인하기

다음 명령은 **CUDA GPU가 있는 Ubuntu 학습 PC의 `VAI_AIWORKER` 루트**를 기준으로 합니다. Python 3.12와 CUDA용 PyTorch가 준비된 환경을 활성화합니다. 연구실의 `lerobot_act` 환경에 LeRobot 0.6.1과 학습 의존성이 이미 설치되어 있으면 설치 줄은 건너뛰세요. 새 PC에서는 프로젝트의 Ubuntu 설정으로 환경을 준비한 뒤 아래 첫 줄에 해당 환경 이름을 사용하세요. [Ubuntu 환경 설정](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/SETUP.md)

```bash
conda activate lerobot_act
python -m pip install 'lerobot[training]==0.6.1'
python -c "import accelerate, lerobot, torch; print(lerobot.__version__, torch.cuda.is_available())"
```

버전과 CUDA 확인 결과는 `0.6.1 True`여야 합니다. 저장 경로는 녹화기가 `RECORD_DIR` 아래에 실행 환경과 Command Mode·Control Law를 덧붙여 결정합니다. **아래 블록은 같은 터미널에서 순서대로** 실행합니다.

아래 파일을 다운로드해 `VAI_AIWORKER` 루트에 저장한 뒤 실행하세요.

<Link to="pathname:///examples/ur5e/inspect_dataset.py" download="inspect_dataset.py">inspect_dataset.py 다운로드</Link>

```python title="inspect_dataset.py"
"""Print the fields in the first frame of a UR5e wrist-camera recording."""

import argparse
from pathlib import Path

from lerobot.datasets.lerobot_dataset import LeRobotDataset


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path, help="Dataset directory containing meta/info.json")
    args = parser.parse_args()
    if not (args.dataset / "meta/info.json").is_file():
        parser.error(f"Dataset metadata missing in {args.dataset}")
    ds = LeRobotDataset("local/ur5e", root=args.dataset, video_backend="pyav")
    if not len(ds):
        parser.error("Save an episode before inspecting the dataset.")

    frame = ds[0]
    print(f"{ds.meta.total_episodes} episodes, {len(ds)} frames, {ds.meta.fps} Hz")
    for key in ("observation.images.wrist", "observation.state", "action"):
        print(key, tuple(frame[key].shape), ds.meta.features[key]["names"])


if __name__ == "__main__":
    main()
```

```bash
export DATA_ROOT="$PWD/datasets/ur5e/pick_wrist/real/eef-delta-position"
python inspect_dataset.py "$DATA_ROOT"
```

| 첫 프레임에서 볼 값 | 이 예제의 의미 |
| --- | --- |
| `observation.images.wrist` · `(3, H, W)` | PyAV가 디코딩한 RGB 영상입니다. `H`와 `W`는 녹화 해상도입니다. |
| `observation.state` · `(7,)` | 실측 J1–J6 각도(rad)와 RG2 개도(mm)입니다. |
| `action` · `(8,)` | 베이스 기준 TCP 목표 `x, y, z`(m), quaternion `qw, qx, qy, qz`, RG2 목표 개도(mm) 순서입니다. |

**SpaceMouse를 Delta로 조작해도 학습하는 `action`은 절대 TCP 목표입니다.** `observation.eef_pose`에는 같은 순서의 실측 TCP 자세가 별도로 저장됩니다. Joint 모드의 `action`은 절대 J1–J6 목표(rad)이고, RG2를 연결하면 마지막에 개도(mm)가 붙습니다. 체크포인트를 사용할 때도 녹화 당시의 좌표계·단위와 출력 순서를 유지하세요. [UR5e 프레임 정의](https://github.com/ku-vai/VAI_AIWORKER/blob/e1a8add2e5e0de7fb4a45863c6a914e000ee14ff/vai_robotics/ur5e/demonstrations.py)

## 2. ACT 학습하기

아래 값은 첫 실험을 위한 예시입니다. ACT는 50 Hz로 기록한 데이터에서 연속된 목표 50개(1초 분량)를 한 번에 예측합니다. 이 명령은 로봇 연결 없이 로컬 데이터로 학습하고 결과를 `lerobot/outputs/train/`에 저장합니다.

:::warning[새 실험에는 새 이름을 사용하세요]
`RUN_DIR`이 이미 존재하면 새 학습은 중단됩니다. 처음부터 다시 학습할 때는 `RUN_NAME`을 바꾸고, 저장한 스텝에서 이어갈 때는 3절의 재개 명령을 사용하세요.
:::

```bash
set -o pipefail
RUN_NAME=act_ur5e_pick_wrist_01
export RUN_DIR="$PWD/lerobot/outputs/train/$RUN_NAME"
mkdir -p "$(dirname "$RUN_DIR")"

lerobot-train \
  --dataset.repo_id=local/ur5e --dataset.root="$DATA_ROOT" --dataset.video_backend=pyav \
  --policy.type=act --policy.device=cuda --policy.push_to_hub=false \
  --policy.chunk_size=50 --policy.n_action_steps=50 \
  --batch_size=8 --num_workers=4 --steps=10000 --save_freq=1000 --log_freq=50 \
  --job_name="$RUN_NAME" --output_dir="$RUN_DIR" --wandb.enable=false \
  2>&1 | tee -a "${RUN_DIR}.log"
```

| 인자 | 설정 기준 |
| --- | --- |
| `dataset.repo_id`, `dataset.root`, `dataset.video_backend` | UR5e 녹화기는 각 데이터셋에 같은 ID `local/ur5e`를 씁니다. 어떤 시연을 읽을지는 `DATA_ROOT`로 선택하고, 녹화한 영상을 `pyav`로 읽습니다. |
| `policy.type`, `policy.device` | 정책은 `act`, 학습 장치는 `cuda`입니다. 기본 영상 backbone의 사전학습 가중치는 첫 실행 시 다운로드될 수 있습니다. |
| `policy.chunk_size`, `policy.n_action_steps` | 한 번에 예측할 목표 수와 표준 ACT 추론에서 다음 예측까지 사용할 목표 수입니다. `n_action_steps`는 `chunk_size` 이하여야 합니다. |
| `batch_size`, `num_workers` | 한 업데이트에 쓸 샘플 수와 데이터를 읽는 프로세스 수입니다. GPU 메모리가 부족하면 먼저 `batch_size`를 줄이세요. |
| `steps`, `save_freq`, `log_freq` | 총 업데이트 수, 체크포인트 저장 간격, 터미널에 loss를 출력하는 간격입니다. 모두 학습 스텝 단위입니다. |
| `job_name`, `output_dir` | 실험 이름과 결과 폴더입니다. 같은 이름의 `.log` 파일에는 터미널 출력이 쌓입니다. |
| `policy.push_to_hub`, `wandb.enable` | 이 예제는 Hub 업로드와 W&B 기록을 모두 끕니다. |

다른 UR5e 녹화로 바꾸려면 **`DATA_ROOT`를 해당 데이터셋의 `meta/`가 있는 폴더로 변경**하고 새 `RUN_NAME`을 지정하세요. 예를 들어 같은 녹화 루트의 SIM RUN / Joint Delta / Position 데이터는 `$PWD/datasets/ur5e/pick_wrist/sim/joint-delta-position`입니다. SIM 시연으로 영상 정책을 학습하려면 입력 영상에도 시연 중인 가상 팔과 작업 장면이 보여야 합니다. `RECORD_CAMERAS`는 지정한 Publisher의 영상만 저장합니다.

## 3. 체크포인트 확인과 학습 재개

예제 설정에서는 1,000스텝마다 체크포인트가 생기고, 10,000스텝을 마치면 모델과 전처리·후처리 설정이 `$RUN_DIR/checkpoints/010000/pretrained_model/`에 저장됩니다. `last`는 가장 최근에 저장한 스텝을 가리킵니다.

```bash
ls "$RUN_DIR/checkpoints/last/pretrained_model"
```

첫 체크포인트를 저장한 이후에 학습이 중단되면 같은 환경에서 아래 명령을 실행합니다. 새 터미널에서는 먼저 `RUN_DIR`을 기존 실험 폴더의 절대 경로로 설정하세요. 저장된 학습 설정과 `training_state/`를 불러와 원래 목표 스텝까지 이어갑니다.

```bash
lerobot-train \
  --config_path="$RUN_DIR/checkpoints/last/pretrained_model/train_config.json" \
  --resume=true --wandb.enable=false \
  2>&1 | tee -a "${RUN_DIR}.log"
```

학습을 마치면 [체크포인트로 한 프레임 추론하기](../policy-inference/offline.md)에서 예측한 목표를 녹화한 목표와 비교하세요.
