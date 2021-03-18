from pathlib import Path

from cloudsyncer.config import load_config, SyncProfile


def test_load_config_basic(tmp_path: Path) -> None:
    cfg = tmp_path / "cloudsyncer.yml"
    cfg.write_text(
        """
profiles:
  - name: sample
    source: /tmp/source
    target: /tmp/target
    include:
      - "*.txt"
    exclude:
      - "*.bak"
""",
        encoding="utf8",
    )

    profiles = load_config(str(cfg))
    assert len(profiles) == 1

    profile: SyncProfile = profiles[0]
    assert profile.name == "sample"
    assert str(profile.source) == "/tmp/source"
    assert str(profile.target) == "/tmp/target"
    assert profile.include == ["*.txt"]
    assert profile.exclude == ["*.bak"]

