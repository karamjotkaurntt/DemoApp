"""Tests for the data store."""

import pytest

from shop.errors import ShopError


def test_missing_records_are_reported(store):
    for lookup in (store.product, store.customer, store.order):
        with pytest.raises(ShopError) as error:
            lookup(999)
        assert error.value.status == 404


def test_order_numbers_continue_after_sample_orders(store):
    assert store.next_order_id() == 1004
