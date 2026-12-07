"""Tests for delivery charges."""

from shop.shipping import shipping_cost


def test_home_orders_pay_the_home_rate():
    assert shipping_cost(5000, "IN") == 500


def test_orders_abroad_pay_more():
    assert shipping_cost(20000, "GB") == 1500


def test_large_home_orders_ship_free():
    assert shipping_cost(10000, "IN") == 0
