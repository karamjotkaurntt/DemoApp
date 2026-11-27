"""Price an item before it is ordered."""

import logging
from datetime import date

from shop.discounts import discount_for
from shop.orders import build_lines, calculate_subtotal
from shop.shipping import shipping_cost
from shop.store import Store

logger = logging.getLogger(__name__)


def build_quote(
    store: Store,
    product_id: int,
    quantity: int,
    country: str,
    coupon_code: str,
    today: date,
) -> dict:
    """Return what an order would cost, without placing it."""
    lines = build_lines(
        store, [{"product_id": product_id, "quantity": quantity}]
    )
    subtotal = calculate_subtotal(lines)
    discount = discount_for(store, coupon_code, subtotal, today)
    shipping = shipping_cost(subtotal, country)
    logger.info("quoted product %s x %s to %s", product_id, quantity, country)
    return {
        "subtotal": subtotal,
        "discount": discount,
        "shipping": shipping,
        "total": subtotal - discount + shipping,
    }
