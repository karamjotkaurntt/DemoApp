"""Sales summaries."""

import logging
from collections import Counter
from datetime import date

from shop.models import Order
from shop.store import Store

logger = logging.getLogger(__name__)


def average_order_value(orders: list[Order]) -> int:
    """Return the mean order total in cents."""
    if not orders:
        return 0
    revenue = sum(order.total for order in orders)
    return round(revenue / len(orders))


def best_seller(orders: list[Order]) -> str | None:
    """Return the name of the product with the most units sold."""
    units: Counter[str] = Counter()
    for order in orders:
        for line in order.lines:
            units[line["name"]] += line["quantity"]
    return units.most_common(1)[0][0] if units else None


def daily_report(store: Store, day: date) -> dict:
    """Return the sales summary for one day."""
    orders = [order for order in store.orders.values() if order.placed_on == day]
    logger.info("reporting on %s orders for %s", len(orders), day)
    return {
        "date": day.isoformat(),
        "orders": len(orders),
        "revenue": sum(order.total for order in orders),
        "average_order_value": average_order_value(orders),
        "best_seller": best_seller(orders),
    }
