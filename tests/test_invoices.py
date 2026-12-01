"""Tests for invoices."""

from shop.invoices import build_invoice, format_money


def test_money_is_shown_with_two_decimals():
    assert format_money(1205) == "12.05"


def test_invoice_lists_every_line(store):
    invoice = build_invoice(store, store.order(1001))

    assert invoice["number"] == "INV-1001"
    assert invoice["customer"] == "Meera"
    assert invoice["rows"] == [
        {"description": "Coffee mug x 2", "amount": "24.00"},
        {"description": "Notebook x 3", "amount": "19.50"},
    ]
    assert invoice["total"] == "48.50"
