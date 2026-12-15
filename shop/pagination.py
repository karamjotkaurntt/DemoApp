"""Split long lists into numbered pages."""

import logging

from shop.errors import ShopError

logger = logging.getLogger(__name__)

MAX_PER_PAGE = 50


def split_pages(items: list, per_page: int) -> list[list]:
    """Return ``items`` cut into consecutive pages of ``per_page``."""
    return [
        items[start : start + per_page]
        for start in range(0, len(items), per_page)
    ]


def get_page(items: list, page: int, per_page: int) -> dict:
    """Return one page of ``items``. Page numbers start at 1."""
    if page < 1 or per_page < 1:
        raise ShopError("page and per_page must be 1 or more")

    per_page = min(per_page, MAX_PER_PAGE)
    pages = split_pages(items, per_page)
    if not pages:
        return {"items": [], "page": 1, "pages": 0, "total": 0}
    if page > len(pages):
        raise ShopError(f"page {page} does not exist", 404)

    page_count = len(pages)
    logger.info("serving page %s of %s", page, page_count)
    return {
        "items": pages[page],
        "page": page,
        "pages": page_count,
        "total": len(items),
    }
