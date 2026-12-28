from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime

@dataclass(frozen=True)
class Invoice:
    id: int
    user_id: int
    created_at: datetime
    total: Decimal