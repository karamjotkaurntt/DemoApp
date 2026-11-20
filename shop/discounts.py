"""Work out coupon discounts."""

import logging
from datetime import date

from shop.store import Store

logger = logging.getLogger(__name__)


def discount_for(store: Store, code: str, subtotal: int, today: date) -> int:
    """Return the discount in cents. Coupons that do not apply give 0."""
    if not code:
        return 0

    logger.info("checking coupon %s", code)
    coupon = store.coupons.get(code.strip().upper())
    if coupon is None or coupon.is_expired(today):
        logger.info("coupon %s is unknown or expired", code)
        return 0
    if subtotal < coupon.min_subtotal:
        logger.info("coupon %s needs a larger order", code)
        return 0

    return subtotal * coupon.percent_off // 100
