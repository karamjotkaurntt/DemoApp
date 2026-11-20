"""Tests for coupons."""

from shop.discounts import discount_for


def test_valid_coupon_takes_a_percentage(store, today):
    assert discount_for(store, "welcome10", 5000, today) == 500


def test_no_coupon_gives_no_discount(store, today):
    assert discount_for(store, "", 5000, today) == 0


def test_unknown_coupon_gives_no_discount(store, today):
    assert discount_for(store, "WELCOM10", 5000, today) == 0


def test_expired_coupon_gives_no_discount(store, today):
    assert discount_for(store, "SUMMER15", 5000, today) == 0


def test_coupon_needs_its_minimum_spend(store, today):
    assert discount_for(store, "BIG20", 9999, today) == 0
    assert discount_for(store, "BIG20", 10000, today) == 2000
