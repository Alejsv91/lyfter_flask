from typing import Any
from sqlalchemy import Select, select

def apply_filters(
    allowed_filters: dict[str, tuple[Any, type]], 
    filters_from_request: dict[str, Any], 
    model: Any
) -> Select:
    stmt = select(model)
    
    for key, value in filters_from_request.items():
        if key not in allowed_filters or value in (None, ""):
            raise ValueError(f"the filter: {key} is not valid")
            
        column, expected_type = allowed_filters[key]

        try:
            if expected_type is int:
                stmt = stmt.where(column == int(value))
            elif expected_type is float:
                stmt = stmt.where(column == float(value))
            elif expected_type is bool:
                val_str = str(value).lower()
                if val_str in ("true", "1", "yes"):
                    stmt = stmt.where(column.is_(True))
                elif val_str in ("false", "0", "no"):
                    stmt = stmt.where(column.is_(False))
                else:
                    raise ValueError()
            elif expected_type is str:
                stmt = stmt.where(column.ilike(f"%{value}%"))
            else:
                stmt = stmt.where(column == expected_type(value))
        except ValueError:
            raise ValueError(f"Filter '{key}' should be {expected_type.__name__} type.")
            
    return stmt

def apply_update_fields(
    allowed_fields: dict[str, type],
    json_body: dict[str, Any],
    model: Any
) -> Any:
    updated = False

    for field, value in json_body.items():
        if field not in allowed_fields:
            raise ValueError(f"Field '{field}' is not allowed to update")

        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValueError(f"Field value '{field}' should not be empty")

        expected_type = allowed_fields[field]
        if not isinstance(value, expected_type):
            raise ValueError(f"Field '{field}' should be type {expected_type.__name__}")

        setattr(model, field, value)
        print(f"Updating {model} on field: {field} with value :{value}")
        updated = True

    if not updated:
        raise ValueError("No valid values to update")

    return model
