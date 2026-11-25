"""Check and reserve stock."""

import logging

from shop.errors import ShopError
from shop.store import Store

logger = logging.getLogger(__name__)


def reserve(store: Store, lines: list[dict]) -> None:
    """Take stock for every line, or for none if any line is short."""
    wanted: dict[int, int] = {}
    for line in lines:
        product_id = line["product_id"]
        wanted[product_id] = wanted.get(product_id, 0) + line["quantity"]

    for product_id, quantity in wanted.items():
        product = store.product(product_id)
        if product.stock < quantity:
            raise ShopError(f"only {product.stock} of {product.name} left", 409)

    for product_id, quantity in wanted.items():
        store.product(product_id).stock -= quantity
    logger.info("reserved stock for %s products", len(wanted))
