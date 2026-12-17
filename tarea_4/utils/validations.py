# utils/validations.py
import math


def require_str(value: object, field_name: str) -> str:
    if not isinstance(value, str):
        raise ValueError(f"{field_name} debe ser un texto válido")

    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} no puede estar vacío")

    return cleaned


def require_int(value: object, field_name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{field_name} debe ser un número entero válido")

    return value


def require_float(value: object, field_name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{field_name} debe ser un número decimal válido")

    parsed = float(value)
    if not math.isfinite(parsed):
        raise ValueError(f"{field_name} debe ser un número finito")

    return parsed
