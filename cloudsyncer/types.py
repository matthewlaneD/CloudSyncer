from dataclasses import dataclass
from pathlib import Path
from typing import List


@dataclass
class ProfileSummary:
    name: str
    source: Path
    target: Path
    patterns: List[str]

