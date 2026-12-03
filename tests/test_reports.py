"""Tests for sales summaries."""

from datetime import date

from shop.reports import daily_report


def test_report_summarises_one_day(store):
    assert daily_report(store, date(2026, 12, 20)) == {
        "date": "2026-12-20",
        "orders": 2,
        "revenue": 10850,
        "average_order_value": 5425,
        "best_seller": "Notebook",
    }


def test_report_for_a_day_without_orders(store):
    report = daily_report(store, date(2026, 12, 25))
    assert report["orders"] == 0
    assert report["average_order_value"] == 0
    assert report["best_seller"] is None
