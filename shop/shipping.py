"""Work out delivery charges."""

import logging

logger = logging.getLogger(__name__)

HOME_COUNTRY = "IN"
HOME_RATE = 500
ABROAD_RATE = 1500


def shipping_cost(subtotal: int, country: str) -> int:
    """Return the delivery charge in cents."""
    return HOME_RATE if country == HOME_COUNTRY else ABROAD_RATE
