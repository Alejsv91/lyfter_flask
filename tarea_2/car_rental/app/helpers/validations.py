from datetime import date, datetime
import re

def is_valid_string( value: object) -> bool:
        if not isinstance(value, str):
            return False
        
        return bool(value.strip())
        
def is_valid_date(value: object):
    return isinstance(value, date) and not isinstance(value, datetime)

def is_valid_bool(value: object):
    return isinstance(value, bool)

def is_valid_email(email: str) -> bool:
  pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
  return bool(re.match(pattern, email))

def is_valid_int(value: object):
    return isinstance(value, int)

def parse_valid_datetime(date_str: str, date_format: str = "%Y-%m-%d %H:%M:%S") -> datetime:
    if not isinstance(date_str, str) or not date_str.strip():
        raise ValueError("La fecha y hora deben ser un texto no vacío")
    
    try:
        return datetime.strptime(date_str.strip(), date_format)
    except ValueError:
        raise ValueError(f"Formato inválido. Se esperaba {date_format} (ej. 2026-12-03 14:30:00)")


def validate_a_list_of_parameters(parameter_list: dict, object_type: type):
    match object_type:
        case _ if object_type is int:
            test_function = is_valid_int
        case _ if object_type is str:
            test_function = is_valid_string
        case _:
            raise TypeError(f"Unsupported type for validation: {object_type}")
            
    for field_name, value in parameter_list.items():
        if not test_function(value):
            raise ValueError(f"Current parameter '{field_name}' must be a valid {object_type.__name__}")
