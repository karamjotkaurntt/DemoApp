"""Tests for product listing and pagination."""

import pytest

from shop.catalog import list_products
from shop.errors import ShopError
from shop.pagination import get_page


def test_first_page_starts_with_first_item():
    result = get_page(list("abcde"), page=1, per_page=2)
    assert result == {"items": ["a", "b"], "page": 1, "pages": 3, "total": 5}


def test_last_page_holds_the_remainder():
    assert get_page(list("abcde"), page=3, per_page=2)["items"] == ["e"]


def test_page_past_the_end_is_rejected():
    with pytest.raises(ShopError):
        get_page(list("abcde"), page=4, per_page=2)


def test_empty_list_has_no_pages():
    assert get_page([], page=1, per_page=5)["pages"] == 0


def test_search_ignores_case(store):
    result = list_products(store, query="MUG", page=1, per_page=5)
    assert [item["name"] for item in result["items"]] == ["Coffee mug", "Travel mug"]
