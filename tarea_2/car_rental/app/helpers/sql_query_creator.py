# helpers/sql_query_creator.py

def build_filtered_query(
    base_query: str,
    filters: dict[str, str] | None,
    allowed_filters: dict[str, str],
    placeholder: str = "%s",
    order_by: str = ""
) -> tuple[str, tuple]:
    
    query = base_query.strip().rstrip(";")
    params = []

    if filters:
        conditions = []
        for key, value in filters.items():
            # Validar que el filtro exista en la lista blanca
            if key not in allowed_filters:
                raise ValueError(f"Filtro no permitido: '{key}'")
            
            # Ignorar parámetros vacíos (ej. ?car_id=)
            if value is None or str(value).strip() == "":
                continue

            column_name = allowed_filters[key]
            conditions.append(f"{column_name} = {placeholder}")
            params.append(value)

        if conditions:
            connector = " AND " if "WHERE" in query.upper() else " WHERE "
            query += connector + " AND ".join(conditions)

    if order_by:
        query += f" {order_by.strip()}"

    return query, tuple(params) if params else None
