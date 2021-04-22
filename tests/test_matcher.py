from pathlib import Path

from cloudsyncer.matcher import filter_included


def test_filter_included_respects_include_and_exclude() -> None:
    files = [
        Path("notes.md"),
        Path("image.png"),
        Path("backup.notes.md"),
        Path(".DS_Store"),
    ]

    result = filter_included(files, include=["*.md"], exclude=["backup.*", ".DS_Store"])
    names = {p.name for p in result}

    assert "notes.md" in names
    assert "backup.notes.md" not in names
    assert ".DS_Store" not in names
    assert "image.png" not in names

