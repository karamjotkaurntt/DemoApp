"""Tests for price quotes."""

from shop.quotes import build_quote


def test_quote_adds_discount_and_shipping(store, today):
    quote = build_quote(store, 1, 2, "IN", "WELCOME10", today)
    assert quote == {
        "subtotal": 2400,
        "discount": 240,
        "shipping": 500,
        "total": 2660,
    }


def test_quote_does_not_take_stock(store, today):
    build_quote(store, 1, 2, "GB", "", today)
    assert store.product(1).stock == 40
