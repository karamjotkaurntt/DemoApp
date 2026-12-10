"""Tests for the HTTP routes."""

import pytest

from shop.app import create_app


@pytest.fixture
def client(store):
    return create_app(store).test_client()


def test_products_are_paged(client):
    body = client.get("/products?page=1&per_page=5").get_json()
    assert body["pages"] == 3
    assert body["items"][0]["name"] == "Coffee mug"


def test_order_can_be_placed_and_read_back(client):
    response = client.post(
        "/orders",
        json={"customer_id": 2, "items": [{"product_id": 3, "quantity": 1}]},
    )
    assert response.status_code == 201

    order = response.get_json()
    assert order["total"] == 5400
    assert client.get(f"/orders/{order['id']}").get_json() == order


def test_bad_input_gets_a_clear_error(client):
    response = client.get("/products?page=abc")
    assert response.status_code == 400
    assert response.get_json() == {"error": "page must be a whole number"}


@pytest.mark.parametrize(
    "path",
    ["/", "/quote?product_id=1", "/orders/1001/invoice", "/reports/daily"],
)
def test_pages_respond(client, path):
    assert client.get(path).status_code == 200
