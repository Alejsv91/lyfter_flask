# utils/validations.py
import math


def require_str(value: object, field_name: str) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{field_name} should be a valid text")

    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} should not be empty")

    return cleaned


def require_int(value: object, field_name: str) -> int:
    print(f"This is the value: {value}")
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field_name} should be a valid int")

    return value


def require_float(value: object, field_name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field_name} should be a valid decimal")

    parsed = float(value)
    if not math.isfinite(parsed):
        raise ValueError(f"{field_name} should be finite value")

    return parsed
