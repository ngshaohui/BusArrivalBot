import tomllib
from enum import Enum


def _get_app_version():
    "get app version defined in pyproject.toml"
    with open("pyproject.toml", "rb") as f:
        return tomllib.load(f)["project"]["version"]


APP_VERSION = _get_app_version()


class SETTINGS_ACTIONS(Enum):
    """
    Enum for settings callback states
    """

    SHOW = "SETTINGS_SHOW"
    REMOVE_FLOW = "SETTINGS_REMOVE_FLOW"
    REMOVE = "SETTINGS_REMOVE"
    REORDER_FLOW = "SETTINGS_REORDER_FLOW"
    REORDER_SELECT = "SETTINGS_REORDER_SELECT"
    REORDER = "SETTINGS_REORDER"
    CONSENT = "SETTINGS_CONSENT"
    DECLINE_FLOW = "SETTINGS_DECLINE_FLOW"
    DECLINE = "SETTINGS_DECLINE"
    SYMBOL_SHOW = "SETTINGS_SYMBOL_SHOW"


SYMBOLS_LEGEND = """Legend
🟢 - Seats, 🟡 - Standing, 🔴 - Limited Standing
DD - Double Decker, BD - Bendy Bus
"""
