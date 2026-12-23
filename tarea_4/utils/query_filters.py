from typing import Any
from sqlalchemy import Select, String
from sqlalchemy.sql.elements import ColumnElement
from decimal import Decimal, InvalidOperation
from typing import Any, Callable
from utils.validations import require_int
from collections.abc import Mapping

def parse_decimal(value: str, field: str) -> Decimal:
    try:
        parsed = Decimal(value)
        
    except InvalidOperation as error:
        raise ValueError(f"Current filter {field} are not valid decimal")
    
    if not parsed.is_finite():
        raise ValueError(f"filter '{field}' should be finite")
    
    return parsed

def parse_non_empty_str(value: str, field: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"Filter '{field}' should not be empty")
    return cleaned

def parse_int(value: str, field_name: str) -> int:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} should be a valid int")
    try:
        parsed = int(cleaned)
    except ValueError as error:
        raise ValueError(f"{field_name} should be a valid int") from error

    return require_int(parsed, field_name)

PRODUCT_FILTER_PARSERS: dict[str, Callable[[str, str], Any]] = {
    "id": parse_int,
    "name": parse_non_empty_str,
    "price": parse_decimal,
    "quantity": lambda v, f: require_int(v, f),
}

INVOICE_FILTER_PARSERS: dict[str, Callable[[str, str], Any]] = {
    "id": parse_int,
    "user_id": parse_int
}

def parse_query_filters(
    args: Mapping[str, str],
    parsers: dict[str, Callable[[str, str], Any]]
) -> dict[str, Any]:
    filters: dict[str, Any] = {}
    for field, raw_value in args.items():
        if field not in parsers:
            raise ValueError(f"Non allowed Filter: {field}")
        filters[field] = parsers[field](raw_value, field)
    return filters


def add_filters(
    stmt: Select,
    allowed_filters: dict[str, ColumnElement[Any]],
    filters: dict[str, Any] | None = None,
) -> Select:
    if not filters:
        return stmt

    for field, value in filters.items():
        if field not in allowed_filters:
            raise ValueError(f"Non allowed filter: {field}")
        if value is None:
            continue

        column = allowed_filters[field]
        if isinstance(column.type, String):
            stmt = stmt.where(column.ilike(f"%{value}%"))
        else:
            stmt = stmt.where(column == value)

    return stmt
