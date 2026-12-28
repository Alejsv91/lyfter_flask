from models.invoices import Invoice
from models.product_invoice import ProductInvoice
from dataclasses import dataclass

@dataclass(frozen=True)
class InvoiceWithProducts:
    invoice: Invoice
    products_in_invoice: list[ProductInvoice]
