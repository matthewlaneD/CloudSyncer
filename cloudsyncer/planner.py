from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, List

from .config import SyncProfile


@dataclass
class PlannedAction:
    profile: str
    kind: str
    source: Path
    target: Path


def build_plan(profiles: Iterable[SyncProfile]) -> List[PlannedAction]:
    actions: List[PlannedAction] = []
    for profile in profiles:
        actions.append(
            PlannedAction(
                profile=profile.name,
                kind="summary",
                source=profile.source,
                target=profile.target,
            )
        )
    return actions

