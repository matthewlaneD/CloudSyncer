from typing import Iterable

from .planner import PlannedAction


def render_plan(actions: Iterable[PlannedAction]) -> None:
    for action in actions:
        if action.kind == "summary":
            print(f"[{action.profile}] {action.source} -> {action.target}")
            if action.reason:
                print(f"  note: {action.reason}")
