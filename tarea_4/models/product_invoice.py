from dataclasses import dataclass
from decimal import Decimal

@dataclass(frozen=True)
class ProductInvoice:
    id: int
    product_id: int
    invoice_id: int
    quantity: int
    price: Decimal
    subtotal: Decimal