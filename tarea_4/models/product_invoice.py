from dataclasses import dataclass
from decimal import Decimal
from datetime import datetime

@dataclass(frozen=True)
class ProductInvoice:
    id: int
    product_id: int
    invoice_id: int
    quantity: int
    price: Decimal
    subtotal: Decimal