from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

from .config import SyncProfile
from .matcher import filter_included


@dataclass
class PlannedAction:
    profile: str
    kind: str
    source: Path
    target: Path
    reason: str


def build_plan(profiles: Iterable[SyncProfile]) -> List[PlannedAction]:
    actions: List[PlannedAction] = []
    for profile in profiles:
        fake_files = [
            Path("example.txt"),
            Path("backup.txt"),
            Path(".DS_Store"),
        ]
        selected = filter_included(fake_files, profile.include, profile.exclude)

        actions.append(
            PlannedAction(
                profile=profile.name,
                kind="summary",
                source=profile.source,
                target=profile.target,
                reason=f"{len(selected)} files would be considered based on current patterns",
            )
        )
    return actions
