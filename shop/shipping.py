"""Work out delivery charges."""

import logging

logger = logging.getLogger(__name__)

HOME_COUNTRY = "IN"
HOME_RATE = 500
ABROAD_RATE = 1500
FREE_SHIPPING_FROM = 10000
HEAVY_FROM_KG = 5
HEAVY_SURCHARGE = 700


def shipping_cost(subtotal: int, country: str, weight_kg: float) -> int:
    """Return the delivery charge in cents."""
    if country == HOME_COUNTRY and subtotal >= FREE_SHIPPING_FROM:
        logger.info("order qualifies for free shipping")
        return 0
    rate = HOME_RATE if country == HOME_COUNTRY else ABROAD_RATE
    return rate + HEAVY_SURCHARGE if weight_kg >= HEAVY_FROM_KG else rate
