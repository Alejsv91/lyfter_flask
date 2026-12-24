from decimal import Decimal
from typing import Any
from models.product import Product
from models.sell_item import SellItem
from .validations import require_int


def parse_sell_items(payload: Any) -> list[SellItem]:
    if not isinstance(payload, dict):
        raise ValueError("Request body must be a JSON object")

    raw_products = payload.get("products")
    if not isinstance(raw_products, list) or not raw_products:
        raise ValueError("'products' must be a non-empty list")

    merged_quantities: dict[int, int] = {}

    for index, item in enumerate(raw_products):
        if not isinstance(item, dict):
            raise ValueError(f"products[{index}] must be an object")

        product_id = require_int(item.get("id"), f"products[{index}].id")
        quantity = require_int(item.get("quantity"), f"products[{index}].quantity")

        if product_id <= 0:
            raise ValueError(f"products[{index}].id must be greater than 0")
        if quantity <= 0:
            raise ValueError(f"products[{index}].quantity must be greater than 0")

        merged_quantities[product_id] = merged_quantities.get(product_id, 0) + quantity

    return [SellItem(id=pid, quantity=qty) for pid, qty in merged_quantities.items()]


def validate_stock_and_calculate_total(
    products: dict[int, Product],
    sell_items: list[SellItem],
) -> tuple[dict[int, Decimal], Decimal]:
    total = Decimal("0.00")
    subtotal_by_id: dict[int, Decimal] = {}

    for item in sell_items:
        product = products.get(item.id)
        if product is None:
            raise LookupError(f"Product with id '{item.id}' does not exist")
        if product.quantity < item.quantity:
            raise ValueError(
                f"Product '{product.name}' does not have enough stock. "
                f"Current stock '{product.quantity}', required '{item.quantity}'"
            )

        subtotal = Decimal(str(product.price)) * item.quantity
        subtotal_by_id[product.id] = subtotal
        total += subtotal

    print(f"total: {total}")
    return subtotal_by_id, total
