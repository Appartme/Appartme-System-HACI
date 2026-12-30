"""Shared helpers for Appartme entities."""

from __future__ import annotations

_TRUE_STRINGS = ("true", "1", "on")


def parse_bool(value) -> bool:
    """Coerce a property value from the cloud or LAN API into a bool.

    The PaaS API passes Tuya status values through untouched, and Tuya
    reports booleans as the strings "true"/"false"; ``bool("false")`` is
    True, so every switch would read as on. Accept real booleans, 0/1 and
    the textual forms.
    """
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)):
        return value != 0
    if value is None:
        return False
    return str(value).strip().lower() in _TRUE_STRINGS
