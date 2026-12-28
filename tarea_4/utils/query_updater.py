from collections.abc import Callable
from typing import Any
from sqlalchemy import Table, Update, update
from sqlalchemy.sql.elements import ColumnElement

FieldSpec = tuple[ColumnElement, Callable[[object, str], Any]]


def build_update_stmt(
    table: Table,
    allowed_fields: dict[str, FieldSpec],
    data: dict[str, Any],
    where_clause: ColumnElement[bool],
) -> Update:
    if not isinstance(data, dict) or not data:
        raise ValueError("Update payload must be a non-empty dictionary")

    values_to_update: dict[str, Any] = {}

    for key, raw_value in data.items():
        if key not in allowed_fields:
            raise ValueError(f"Field '{key}' is not allowed for update")

        column, validator = allowed_fields[key]
        values_to_update[column.key] = validator(raw_value, key)

    return (
        update(table)
        .where(where_clause)
        .values(**values_to_update)
        .returning(table)
    )
