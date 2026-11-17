"""In-memory data store with sample records."""

from datetime import date

from shop.errors import ShopError
from shop.models import Coupon, Customer, Order, Product


class Store:
    """Holds every record the shop knows about."""

    def __init__(self) -> None:
        self.products: dict[int, Product] = {}
        self.customers: dict[int, Customer] = {}
        self.coupons: dict[str, Coupon] = {}
        self.orders: dict[int, Order] = {}
        self._next_order_id = 1001

    def product(self, product_id: int) -> Product:
        """Return a product or report that it does not exist."""
        if product_id not in self.products:
            raise ShopError(f"product {product_id} not found", 404)
        return self.products[product_id]

    def customer(self, customer_id: int) -> Customer:
        """Return a customer or report that they do not exist."""
        if customer_id not in self.customers:
            raise ShopError(f"customer {customer_id} not found", 404)
        return self.customers[customer_id]

    def order(self, order_id: int) -> Order:
        """Return an order or report that it does not exist."""
        if order_id not in self.orders:
            raise ShopError(f"order {order_id} not found", 404)
        return self.orders[order_id]

    def next_order_id(self) -> int:
        """Reserve and return the next order number."""
        order_id = self._next_order_id
        self._next_order_id += 1
        return order_id


def sample_store() -> Store:
    """Return a store filled with products, customers, coupons and orders."""
    store = Store()
    rows = [
        ("Coffee mug", 1200, 0.4, 40),
        ("Travel mug", 2400, 0.5, 25),
        ("Teapot", 3900, 1.2, 10),
        ("Notebook", 650, 0.3, 100),
        ("Gel pen", 180, 0.02, 300),
        ("Desk lamp", 4500, 1.8, 12),
        ("Laptop stand", 5200, 1.5, 18),
        ("Mouse pad", 900, 0.2, 60),
        ("Water bottle", 1900, 0.6, 35),
        ("Backpack", 7800, 1.1, 8),
        ("Umbrella", 1500, 0.5, 22),
        ("Wall clock", 2700, 0.9, 14),
    ]
    for number, (name, price, weight, stock) in enumerate(rows, start=1):
        store.products[number] = Product(number, name, price, weight, stock)

    store.customers = {
        1: Customer(1, "Meera", "IN"),
        2: Customer(2, "Tom", "GB"),
        3: Customer(3, "Yuki", "JP"),
    }
    store.coupons = {
        "WELCOME10": Coupon("WELCOME10", 10, date(2099, 12, 31)),
        "BIG20": Coupon("BIG20", 20, date(2099, 12, 31), min_subtotal=10000),
        "SUMMER15": Coupon("SUMMER15", 15, date(2026, 8, 31)),
    }
    _add_order(store, 1, date(2026, 12, 20), [(1, 2), (4, 3)], shipping=500)
    _add_order(store, 2, date(2026, 12, 20), [(6, 1)], shipping=1500)
    _add_order(store, 3, date(2026, 12, 21), [(10, 1), (5, 10)], shipping=1500)
    return store


def _add_order(
    store: Store,
    customer_id: int,
    placed_on: date,
    items: list[tuple[int, int]],
    shipping: int,
) -> None:
    """Add a past order without touching stock."""
    lines = []
    for product_id, quantity in items:
        product = store.products[product_id]
        lines.append(
            {
                "product_id": product.id,
                "name": product.name,
                "unit_price": product.price,
                "quantity": quantity,
            }
        )
    subtotal = sum(line["unit_price"] * line["quantity"] for line in lines)
    order_id = store.next_order_id()
    store.orders[order_id] = Order(
        id=order_id,
        customer_id=customer_id,
        placed_on=placed_on,
        lines=lines,
        subtotal=subtotal,
        shipping=shipping,
    )
