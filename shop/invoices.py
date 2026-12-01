"""Build invoices for placed orders."""

import logging

from shop.models import Order
from shop.store import Store

logger = logging.getLogger(__name__)


def format_money(cents: int) -> str:
    """Return an amount in cents as text, such as ``12.50``."""
    return f"{cents // 100}.{cents % 100:02d}"


def invoice_row(line: dict) -> dict:
    """Return one invoice row with its formatted amounts."""
    amount = line["unit_price"] * line["quantity"]
    return {
        "description": f"{line['name']} x {line['quantity']}",
        "amount": format_money(amount),
    }


def build_invoice(store: Store, order: Order) -> dict:
    """Return the invoice for ``order``."""
    logger.info("building invoice for order %s", order.id)
    customer = store.customer(order.customer_id)
    return {
        "number": f"INV-{order.id}",
        "customer": customer.name,
        "rows": [invoice_row(line) for line in order.lines],
        "discount": format_money(order.discount),
        "shipping": format_money(order.shipping),
        "total": format_money(order.total),
    }
