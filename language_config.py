import json
from pathlib import Path


CONFIG_PATH = (
    Path(__file__).resolve().parent
    / "config"
    / "languages.json"
)


def load_language_config() -> dict:
    """Load the centralized language configuration."""
    with CONFIG_PATH.open("r", encoding="utf-8") as file:
        return json.load(file)


def get_languages() -> list:
    """Return all configured target languages."""
    return load_language_config()["languages"]


def get_default_target_language() -> str:
    """Return the configured default target language code."""
    return load_language_config()["default_target_language"]


def get_language_by_code(code: str) -> dict:
    """Retrieve language metadata by language code."""
    for language in get_languages():
        if language["code"] == code:
            return language

    raise ValueError(f"Unknown language code: {code}")

def get_reference_languages() -> list:
    """Return reference languages for comparative evaluation."""
    return load_language_config().get("reference_languages", [])

def get_speech_languages() -> list:
    """Return underrepresented and reference languages."""
    config = load_language_config()

    return (
        config["languages"]
        + config.get("reference_languages", [])
    )