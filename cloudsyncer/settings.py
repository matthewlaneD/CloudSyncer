from dataclasses import dataclass


@dataclass
class Settings:
    verbose: bool = False


def current_settings() -> Settings:
    return Settings()

