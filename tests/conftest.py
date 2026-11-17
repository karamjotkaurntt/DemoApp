"""Shared test fixtures."""

from datetime import date

import pytest

from shop.store import Store, sample_store


@pytest.fixture
def store() -> Store:
    """Return a fresh store with sample records."""
    return sample_store()


@pytest.fixture
def today() -> date:
    """Return a fixed date so that coupon tests never go stale."""
    return date(2026, 12, 21)
