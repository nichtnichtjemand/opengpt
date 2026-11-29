import os
from pathlib import Path

from dotenv import load_dotenv, set_key
from platformdirs import user_config_dir


def get_config_dir() -> Path:
    return Path(user_config_dir("opengpt", appauthor=False))


def get_env_path() -> Path:
    return get_config_dir() / ".env"


def load_keys() -> None:
    env_path = get_env_path()
    if env_path.is_file():
        load_dotenv(env_path, override=True)


def get_key(name: str) -> str:
    load_keys()
    return (os.getenv(name) or "").strip()


def save_key(name: str, value: str) -> None:
    value = value.strip()
    config_dir = get_config_dir()
    config_dir.mkdir(parents=True, exist_ok=True)
    env_path = get_env_path()

    env_path.touch(mode=0o600, exist_ok=True)
    set_key(str(env_path), name, value)
    os.chmod(env_path, 0o600)
    os.environ[name] = value
