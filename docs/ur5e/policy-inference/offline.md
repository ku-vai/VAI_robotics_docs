---
sidebar_position: 1
title: 체크포인트로 한 프레임 추론하기
---

import Link from '@docusaurus/Link';

UR5e의 ACT 체크포인트에 시연 데이터 한 프레임을 입력해 예측한 TCP 목표와 RG2 개도를 녹화값과 비교합니다. 저장한 전처리·후처리 설정을 사용하며, 실물 로봇과 연결할 필요가 없습니다.

## 데이터와 체크포인트 선택

[ACT 학습](../policy-training/act.md)에 사용한 Python 환경을 활성화합니다. 같은 카메라 이름, 관절 순서, Action 구성을 가진 데이터셋과 `pretrained_model` 폴더를 준비하세요. 이 예제는 `VAI_AIWORKER` 루트에서 실행합니다.

아래 파일을 저장소 루트에 다운로드합니다.

<Link to="pathname:///examples/ur5e/predict_frame.py" download="predict_frame.py">predict_frame.py 다운로드</Link>

```python title="predict_frame.py"
"""Compare one UR5e ACT prediction with its recorded action, offline."""

import argparse
from pathlib import Path

import torch
from lerobot.datasets.lerobot_dataset import LeRobotDataset
from lerobot.policies.act.modeling_act import ACTPolicy
from lerobot.policies.factory import make_pre_post_processors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path, help="Dataset directory containing meta/info.json")
    parser.add_argument("checkpoint", type=Path, help="Checkpoint's pretrained_model directory")
    args = parser.parse_args()
    if not (args.dataset / "meta/info.json").is_file() or not args.checkpoint.is_dir():
        parser.error("Check the dataset and checkpoint paths.")

    ds = LeRobotDataset("local/ur5e", root=args.dataset, video_backend="pyav")
    frame = ds[0]
    policy = ACTPolicy.from_pretrained(args.checkpoint, local_files_only=True).eval()
    pre, post = make_pre_post_processors(policy.config, pretrained_path=args.checkpoint)
    observation = {key: frame[key].unsqueeze(0) for key in policy.config.input_features}
    with torch.inference_mode():
        action = post(policy.select_action(pre(observation)))[0].cpu()

    if action.shape != frame["action"].shape or not torch.isfinite(action).all():
        raise ValueError("Check the predicted action's shape and values.")
    print("Fields:", ds.meta.features["action"]["names"])
    print("Predicted:", action.tolist())
    print("Recorded:", frame["action"].tolist())


if __name__ == "__main__":
    main()
```

```bash
DATA_ROOT="$PWD/datasets/ur5e/pick_wrist/real/eef-delta-position"
RUN_DIR="$PWD/lerobot/outputs/train/act_ur5e_pick_wrist_01"
python predict_frame.py "$DATA_ROOT" "$RUN_DIR/checkpoints/last/pretrained_model"
```

## 출력 해석

`Fields`는 데이터셋에 기록된 필드 순서입니다. TCP + RG2 예제에서 `Predicted`와 `Recorded`는 각각 **위치 xyz(m), quaternion wxyz, RG2 개도(mm)** 순서로 8개 값을 표시합니다. 이 비교로 입력과 출력 형식을 확인할 수 있습니다. 현재 UR5e 패키지에서 제공하는 정책 추론 예제의 범위는 녹화 데이터에 대한 오프라인 예측입니다.
