"""Place and show orders."""

import logging
from datetime import date

from shop.discounts import discount_for
from shop.errors import ShopError
from shop.inventory import reserve
from shop.models import Order
from shop.shipping import shipping_cost
from shop.store import Store

logger = logging.getLogger(__name__)


def build_lines(store: Store, items: list[dict]) -> list[dict]:
    """Turn requested items into priced order lines."""
    if not items:
        raise ShopError("an order needs at least one item")

    lines = []
    for item in items:
        quantity = item.get("quantity", 1)
        if not isinstance(quantity, int) or quantity < 1:
            raise ShopError("quantity must be a whole number of 1 or more")
        product = store.product(item.get("product_id"))
        lines.append(
            {
                "product_id": product.id,
                "name": product.name,
                "unit_price": product.price,
                "quantity": quantity,
            }
        )
    return lines


def calculate_subtotal(lines: list[dict]) -> int:
    """Return the price of all lines before discount and shipping."""
    return sum(line["unit_price"] * line["quantity"] for line in lines)


def create_order(
    store: Store,
    customer_id: int,
    items: list[dict],
    coupon_code: str,
    today: date,
) -> Order:
    """Price the items, reserve stock and save the order."""
    customer = store.customer(customer_id)
    lines = build_lines(store, items)
    subtotal = calculate_subtotal(lines)
    discount = discount_for(store, coupon_code, subtotal, today)
    weight = sum(
        store.product(line["product_id"]).weight_kg * line["quantity"]
        for line in lines
    )
    shipping = shipping_cost(subtotal, customer.country, weight)
    reserve(store, lines)

    order = Order(
        id=store.next_order_id(),
        customer_id=customer.id,
        placed_on=today,
        lines=lines,
        subtotal=subtotal,
        discount=discount,
        shipping=shipping,
    )
    store.orders[order.id] = order
    logger.info("order %s placed for customer %s", order.id, customer.id)
    return order


def order_summary(order: Order) -> dict:
    """Return the order fields shown to customers."""
    return {
        "id": order.id,
        "customer_id": order.customer_id,
        "placed_on": order.placed_on.isoformat(),
        "items": sum(line["quantity"] for line in order.lines),
        "subtotal": order.subtotal,
        "discount": order.discount,
        "shipping": order.shipping,
        "total": order.total,
    }
