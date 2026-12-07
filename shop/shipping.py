"""Work out delivery charges."""

import logging

logger = logging.getLogger(__name__)

HOME_COUNTRY = "IN"
HOME_RATE = 500
ABROAD_RATE = 1500
FREE_SHIPPING_FROM = 10000


def shipping_cost(subtotal: int, country: str) -> int:
    """Return the delivery charge in cents."""
    if country == HOME_COUNTRY and subtotal >= FREE_SHIPPING_FROM:
        logger.info("order qualifies for free shipping")
        return 0
    return HOME_RATE if country == HOME_COUNTRY else ABROAD_RATE
