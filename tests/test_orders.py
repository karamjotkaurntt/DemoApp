"""Tests for stock and placing orders."""

import pytest

from shop.errors import ShopError
from shop.orders import create_order


def test_order_is_priced_and_saved(store, today):
    items = [{"product_id": 1, "quantity": 2}, {"product_id": 4, "quantity": 1}]
    order = create_order(store, 1, items, "WELCOME10", today)

    assert order.subtotal == 3050
    assert order.discount == 305
    assert order.shipping == 500
    assert order.total == 3245
    assert store.order(order.id) is order


def test_order_reduces_stock(store, today):
    create_order(store, 1, [{"product_id": 10, "quantity": 3}], "", today)
    assert store.product(10).stock == 5


def test_short_stock_leaves_everything_untouched(store, today):
    items = [{"product_id": 1, "quantity": 1}, {"product_id": 10, "quantity": 9}]
    with pytest.raises(ShopError) as error:
        create_order(store, 1, items, "", today)

    assert error.value.status == 409
    assert store.product(1).stock == 40


@pytest.mark.parametrize("items", [[], [{"product_id": 1, "quantity": 0}]])
def test_bad_items_are_rejected(store, today, items):
    with pytest.raises(ShopError):
        create_order(store, 1, items, "", today)
