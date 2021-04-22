from fnmatch import fnmatch
from pathlib import Path
from typing import Iterable, List


def filter_included(
    files: Iterable[Path], include: List[str], exclude: List[str]
) -> List[Path]:
    selected: List[Path] = []
    for path in files:
        name = path.name
        if include and not any(fnmatch(name, pattern) for pattern in include):
            continue
        if any(fnmatch(name, pattern) for pattern in exclude):
            continue
        selected.append(path)
    return selected

