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
            continue
            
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
