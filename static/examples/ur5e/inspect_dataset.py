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
