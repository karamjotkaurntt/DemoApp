"""Browse and search products."""

import logging

from shop.models import Product
from shop.pagination import get_page
from shop.store import Store

logger = logging.getLogger(__name__)


def list_products(store: Store, query: str, page: int, per_page: int) -> dict:
    """Return one page of products whose name contains ``query``."""
    matches = [
        product
        for product in store.products.values()
        if query.strip().lower() in product.name.lower()
    ]
    logger.info("found %s products for query %r", len(matches), query)

    result = get_page(matches, page, per_page)
    result["items"] = [product_summary(product) for product in result["items"]]
    return result


def product_summary(product: Product) -> dict:
    """Return the product fields shown to shoppers."""
    return {
        "id": product.id,
        "name": product.name,
        "price": product.price,
        "in_stock": product.stock > 0,
        "weight_kg": product.weight_kg,
    }
