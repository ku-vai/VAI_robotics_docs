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
