import argparse

from .config import load_config
from .planner import build_plan
from .render import render_plan
from .settings import current_settings


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="cloudsyncer", description="Describe and preview simple folder syncs."
    )
    parser.add_argument(
        "-c",
        "--config",
        dest="config_path",
        default="cloudsyncer.yml",
        help="Path to config file (default: cloudsyncer.yml).",
    )
    parser.add_argument(
        "command",
        choices=["plan"],
        help="Sub-command to run. Only 'plan' is implemented for now.",
    )

    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Print a little extra detail while planning.",
    )

    args = parser.parse_args(argv)

    _settings = current_settings()

    config = load_config(args.config_path)
    plan = build_plan(config)
    render_plan(plan)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
