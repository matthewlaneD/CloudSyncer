from dataclasses import dataclass
from pathlib import Path
from typing import List

import yaml


@dataclass
class SyncProfile:
    name: str
    source: Path
    target: Path
    include: List[str]
    exclude: List[str]


def load_config(path: str) -> List[SyncProfile]:
    config_path = Path(path)
    raw = yaml.safe_load(config_path.read_text(encoding="utf8")) or {}

    profiles: List[SyncProfile] = []
    for item in raw.get("profiles", []):
        profiles.append(
            SyncProfile(
                name=item["name"],
                source=Path(item["source"]),
                target=Path(item["target"]),
                include=list(item.get("include", [])),
                exclude=list(item.get("exclude", [])),
            )
        )
    return profiles

