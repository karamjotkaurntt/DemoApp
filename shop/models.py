"""Records used across the shop."""

from dataclasses import dataclass, field
from datetime import date


@dataclass
class Product:
    """An item for sale. ``price`` is in cents."""

    id: int
    name: str
    price: int
    weight_kg: float
    stock: int


@dataclass
class Customer:
    """Someone who can place orders."""

    id: int
    name: str
    country: str


@dataclass
class Coupon:
    """A percentage discount with an expiry date and a minimum spend."""

    code: str
    percent_off: int
    expires_on: date
    min_subtotal: int = 0

    def is_expired(self, today: date) -> bool:
        """Return whether the coupon can no longer be used on ``today``."""
        return today > self.expires_on


@dataclass
class Order:
    """A placed order. All amounts are in cents."""

    id: int
    customer_id: int
    placed_on: date
    lines: list[dict] = field(default_factory=list)
    subtotal: int = 0
    discount: int = 0
    shipping: int = 0

    @property
    def total(self) -> int:
        """Return the amount the customer pays."""
        return self.subtotal - self.discount + self.shipping
